# Provenance

Raw files as downloaded from the Central Statistics Office (CSO), Ireland, on 22 December 2026, through its PxStat API: `https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/<table>/CSV/1.0/en`. All are in git.

| File | Table | Table last updated | SHA-256 |
|---|---|---|---|
| FY001.csv | FY001, Population at Each Census (1841 to 2022, county and sex) | 2023-05-30 | f5d22fc5ef771c4adde80587652219a67fcf1ef7433fe1e30d8bf6a6a11b8a8b |
| CNA13.csv | CNA13, population by province and county (1841 to 2016) | 2020-05-11 | 57112ac0b4ca65f8b19f8c012f95ff1e5e67401f95590d8a9a09241866a931dc |
| PEA01.csv | PEA01, Population Estimates (Persons in April) | 2026-08-24 | 87bdf8128864c00834f11ce56ec1aa41d917c1df8c39a3c6d0a15e379cd6fcc9 |
| PEA08.csv | PEA08, Estimated Population (Persons in April) by county | 2026-08-24 | 5bbf3ba763293cd2e4f144ec6751ad65c6d23c182556af622b8ba93772f4c0f1 |
| cso-copyright-policy.html | https://www.cso.ie/en/aboutus/whoweare/copyrightpolicy/ | | aeed4c749d1236d6d7927e6cf73e6462e1595ae41cc4f3ee72334cd348f3c59d |

## Notes

- FY001 carries the 2022 census and all earlier ones, so it is the main census source. Every value from 1841 to 2016 equals CNA13, and all values equal F1001 (Census 2022 Profile 1).
- CNA13 lists North and South Tipperary as well as Tipperary. The build leaves the two halves out.
- PEA01 gives 133,800 girls aged 0-4 in 1991, but its under-1 and 1-4 groups add to 133,200, which is what fits the total. `population-by-age.csv` adds the two groups for every year.
- Borders: the general report of the 1926 census, volume 1 (https://www.cso.ie/en/media/csoie/census/census1926results/volume1/C_1926_V1_contents_gen_details_ocr.pdf), says earlier censuses are shown for "the boundaries as existing at the date of that Census". Table 4 (https://www.cso.ie/en/media/csoie/census/census1926results/volume1/C_1926_V1_T4_ocr.pdf) says the military and navy are not included for 1821 to 1851. Its county percentage changes from 1841 to 1926 match FY001 to within rounding in the nine counties checked, apart from two digits the scan garbles.
- April estimates: background notes at https://www.cso.ie/en/releasesandpublications/ep/p-pme/populationandmigrationestimatesapril2026/backgroundnotes/ (usual residence; de facto up to and including 2005).
- The all-island total for 1841, 8,175,124, is the published 1841 census figure. It is quoted in the README and is not in the data.
- The next census is on 9 May 2027. The CSO will publish it in new tables, so `CENSUS` in `scripts/build.py` will need the new code.

## Terms

The CSO copyright policy says: "Statistical information on this website is accessible free of charge and licensed under Creative Commons Attribution (CC BY 4.0)."
