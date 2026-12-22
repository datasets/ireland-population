"""Build Ireland's population by county at every census since 1841, and annual estimates since 1950,
from four Central Statistics Office (CSO) tables read through its open PxStat API:

  FY001  Population at each census, by county and sex, 1841 to 2022
  CNA13  The older census table (1841 to 2016), used for provinces and to cross-check FY001
  PEA01  Annual April estimates since 1950, by age group and sex (thousands)
  PEA08  Annual April estimates since 2017, by county, age group and sex (thousands)

Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/{}/CSV/1.0/en"
CENSUS = "FY001"  # each census gets its own tables: change this after the May 2027 census is published
SEXES = {"Both sexes": "population", "Male": "male", "Female": "female"}
PROVINCES = ("Leinster", "Munster", "Connacht", "Ulster (part of)")
TIPPERARY_PARTS = ("North Tipperary", "South Tipperary")
AGES = ["0 - 4 years", "5 - 9 years", "10 - 14 years", "15 - 19 years", "20 - 24 years", "25 - 29 years",
        "30 - 34 years", "35 - 39 years", "40 - 44 years", "45 - 49 years", "50 - 54 years", "55 - 59 years",
        "60 - 64 years", "65 - 69 years", "70 - 74 years", "75 - 79 years", "80 - 84 years", "85 years and over"]


def table(code, need):
    req = urllib.request.Request(API.format(code), headers={"User-Agent": "DataHub (+https://datahub.io)"})
    rows = list(csv.DictReader(io.StringIO(urllib.request.urlopen(req, timeout=180).read().decode("utf-8-sig"))))
    assert rows and not set(need) - set(rows[0]), (code, "columns changed", rows[:1])
    return rows


def pivot(rows, unit, *dims):
    """{(dim values...): {population, male, female}} in persons"""
    out = {}
    for r in rows:
        assert r["UNIT"] == unit, r
        cell = out.setdefault(tuple(r[d] for d in dims), {})
        assert SEXES[r["Sex"]] not in cell, ("duplicate", r)
        v = r["VALUE"]
        cell[SEXES[r["Sex"]]] = None if v == "" else int(Decimal(v) * (1000 if unit == "Thousand" else 1))
    return out


def write(name, rows):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows, {rows[0]['year']}-{rows[-1]['year']}")


def main():
    # Censuses: 26 counties plus the State
    census = pivot(table(CENSUS, ["CensusYear", "County", "Sex", "UNIT", "VALUE"]), "Number", "CensusYear", "County")
    years = sorted({y for y, _ in census})
    counties = sorted({c for _, c in census} - {"State"})
    assert years[0] == "1841" and len(years) >= 26 and len(counties) == 26, (years, counties)
    assert not set(TIPPERARY_PARTS) & set(counties)
    for y in years:
        for k in SEXES.values():
            assert sum(census[y, c][k] for c in counties) == census[y, "State"][k], (y, k, "counties do not add to State")
    for key, c in census.items():
        assert c["male"] + c["female"] == c["population"], key

    # The older table must agree, and gives each county's province (listed under its province heading)
    old_rows = [r for r in table("CNA13", ["CensusYear", "Province or County", "Statistic Label", "Sex", "UNIT", "VALUE"])
                if r["Statistic Label"] == "Population"]
    old = pivot(old_rows, "Number", "CensusYear", "Province or County")
    province, current = {}, None
    for area in dict.fromkeys(r["Province or County"] for r in old_rows):
        if area in PROVINCES:
            current = area
        elif area != "State" and area not in TIPPERARY_PARTS:
            province[area] = current
    assert set(province) == set(counties) and set(province.values()) == set(PROVINCES), province
    for (y, area), c in old.items():
        if area in PROVINCES:
            assert sum(census[y, k]["population"] for k in counties if province[k] == area) == c["population"], (y, area)
        elif area not in TIPPERARY_PARTS:
            assert census[y, area] == c, (y, area, "FY001 and CNA13 differ")
    name = {p: p.replace(" (part of)", "") for p in PROVINCES}

    write("population-by-county", [
        {"year": y, "county": c, "province": name[province[c]], **census[y, c],
         "percent_of_1841": round(census[y, c]["population"] / census["1841", c]["population"] * 100, 1)}
        for y in years for c in counties])

    # Annual estimates for the State, by age
    est = pivot(table("PEA01", ["Year", "Age Group", "Sex", "UNIT", "VALUE"]), "Thousand", "Year", "Age Group")
    eyears = sorted({y for y, _ in est})
    assert eyears[0] == "1950" and len(eyears) >= 77 and int(eyears[-1]) - 1950 == len(eyears) - 1, eyears
    ages = []
    for y in eyears:
        # The 0-4 group is blank in some years, so add its two parts and check against it where it is given.
        # The widest gap is girls in 1991: 133,800 given, but the parts add to 133,200, which is what fits the total.
        under5 = {k: est[y, "Under 1 year"][k] + est[y, "1 - 4 years"][k] for k in SEXES.values()}
        given = est[y, "0 - 4 years"]
        assert all(given[k] is None or abs(given[k] - under5[k]) <= 600 for k in under5), (y, given, under5)
        groups = {**{a: est[y, a] for a in AGES}, "0 - 4 years": under5}
        for k in SEXES.values():
            assert abs(sum(g[k] for g in groups.values()) - est[y, "All ages"][k]) <= 500, (y, k)
        for a in AGES:
            ages.append({"year": y, "age_group": a.replace(" years and over", "+").replace(" years", "").replace(" - ", "-"),
                         **groups[a]})
    write("population-by-age", ages)

    # Annual estimates by county
    cest = pivot([r for r in table("PEA08", ["Year", "Age Group", "County", "Sex", "UNIT", "VALUE"])
                  if r["Age Group"] == "All ages"], "Thousand", "Year", "County")
    cyears = sorted({y for y, _ in cest})
    assert cyears[0] == "2017" and cyears[-1] == eyears[-1], cyears
    assert {c for _, c in cest} == {"Ireland"} | {"Co. " + c for c in counties}
    for y in cyears:
        assert cest[y, "Ireland"] == est[y, "All ages"], y
        assert abs(sum(cest[y, "Co. " + c]["population"] for c in counties) - cest[y, "Ireland"]["population"]) <= 1300, y
    write("county-estimates", [{"year": y, "county": c, "province": name[province[c]], **cest[y, "Co. " + c]}
                               for y in cyears for c in counties])

    write("population", sorted(
        [{"year": y, "series": "Census", **census[y, "State"]} for y in years]
        + [{"year": y, "series": "April estimate", **est[y, "All ages"]} for y in eyears],
        key=lambda r: (r["series"] != "Census", r["year"])))


if __name__ == "__main__":
    main()
