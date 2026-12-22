About 5.5 million people lived in Ireland in April 2026. In 1841, just before the Great Famine, the same 26 counties held 6.5 million. This dataset has the population of every county at each census since 1841, and national estimates for every year since 1950.

All figures cover the 26 counties that became the Republic of Ireland, even before partition. The whole island had about [8.2 million people in 1841](https://api.parliament.uk/historic-hansard/commons/1907/apr/09/population-of-ireland).

## What stands out

- **The country is still a million people short of 1841.** It lost people at every census but one for 120 years, down to 2.8 million in 1961. It has almost doubled since.
- **The Famine decade cost the 26 counties 1.4 million people**, more than one in five, through death and emigration. Between 1841 and 1851 Roscommon lost nearly a third of its people. Dublin was the only county to grow.
- **Leitrim has under a quarter of its 1841 population**: 155,000 then, 35,000 in 2022. Roscommon has 28%, and Monaghan and Cavan about a third.
- **Only five counties have passed their 1841 level**: Dublin, Kildare, Wicklow, Meath and Louth, all in the east. In 1841 Dublin had fewer people than Mayo. In 2022 it had ten times as many, and 28% of the whole country.

## Data

- `population-by-county.csv`: each county at the 26 censuses from 1841 to 2022, by sex, with its percentage of the 1841 figure.
- `population.csv`: the national total at each census, and the April estimate for every year since 1950, by sex.
- `county-estimates.csv`: April estimates for each county since 2017.
- `population-by-age.csv`: April estimates by five-year age group and sex since 1950.

The county files have no total or city rows, and at every census the counties add exactly to the national figure.

## Caveats

- **Censuses and estimates count slightly different people.** A census counts everyone present on the night, visitors included. Since 2006 the April estimates count usual residents instead. The 2027 census will switch to usual residents too, so it will not be quite like the earlier ones. In 2022 the census found 5.15 million and the estimate was 5.18 million.
- **Census years are uneven**: every ten years to 1911, then 1926, 1936 and 1946, and roughly every five since.
- **Counties are counted within the borders of each census year.** Borders moved slightly, mainly in 1898; the [1926 census report](https://www.cso.ie/en/media/csoie/census/census1926results/volume1/C_1926_V1_T4_ocr.pdf) calls the changes up to 1911 "comparatively unimportant". Tipperary is one county throughout, and Dublin includes the city and its suburbs.
- **The army and navy are left out in 1841 and 1851** and included from 1861.
- **Estimates are rounded to the nearest 100**, and recent ones may be revised after the next census.

## Source and licence

Central Statistics Office (CSO), Ireland: tables [FY001](https://data.cso.ie/table/FY001), [PEA01](https://data.cso.ie/table/PEA01), [PEA08](https://data.cso.ie/table/PEA08) and [CNA13](https://data.cso.ie/table/CNA13). The CSO licenses its statistics under [Creative Commons Attribution 4.0](https://www.cso.ie/en/aboutus/whoweare/copyrightpolicy/): credit the Central Statistics Office. DataHub calculated the percentages of 1841, and adds up the under-1 and 1-4 groups for ages 0-4, because the CSO's own 0-4 figure for girls in 1991 does not fit its total.

## Upkeep

Updated annually. The CSO publishes new April estimates in late August; a job checks every month and publishes if the data check passes. Figures above are from the August 2026 release and the 2022 census.
