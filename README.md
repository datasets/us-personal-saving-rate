Americans saved about 4% of their after-tax income in autumn 2026, about a third of the 12% they saved on average in the 1970s. In September 2026 the personal saving rate was at its lowest since 2022. This dataset gives the US personal saving rate every month since January 1959, with the income and spending it is worked out from, from the US Bureau of Economic Analysis.

## What stands out

- **Saving fell for three decades**: the rate averaged 12% in the 1970s, 10% in the 1980s, 7% in the 1990s and 4% in the 2000s, reaching a record low of 1.4% in July 2005. It recovered to an average of 6% in the 2010s.
- **The pandemic broke the record the other way**: the rate jumped from 7.5% in February 2020 to 31.8% in April 2020, as spending collapsed and stimulus payments arrived, and reached 26% in March 2021.
- **Real incomes have quadrupled since 1959**: disposable income per person was about $54,000 a year in November 2026 against $13,200 in January 1959, both in 2017 dollars.

## Data

- `data/us-personal-saving-rate.csv`: one row per month from January 1959: the saving rate (per cent of disposable income), and personal saving, personal income, disposable income, personal outlays and consumer spending in millions of dollars at seasonally adjusted annual rates, plus real disposable income per person in 2017 dollars.

Saving is what is left of disposable (after-tax) income once consumer spending, interest payments and transfers are paid. BEA revises recent months with each release and the whole series in its annual and comprehensive updates, so earlier copies of this data may differ.

## Source and licence

US Bureau of Economic Analysis, National Income and Product Accounts, [table 2.6: Personal Income and Its Disposition, Monthly](https://apps.bea.gov/iTable/?reqid=19&step=2&isuri=1&categories=survey), read from BEA's [flat file of monthly series](https://apps.bea.gov/national/Release/TXT/NipaDataM.txt) (series A072RC, A071RC, A065RC, A067RC, A068RC, DPCERC, A229RX). Data published December 2026. As a work of the US federal government the data are in the public domain (17 USC 105); BEA says citations are appreciated.

## Upkeep

Updated monthly. BEA publishes personal income and outlays near the end of each month; a GitHub Actions job runs on the 5th and 25th of each month, rebuilds the file with `python3 scripts/build.py` (standard library only), runs a data check (no empty, shrunken or reshaped file, no lost months) and commits to the main branch if it passes. The figures quoted above are from the December 2026 release, which runs to November 2026.
