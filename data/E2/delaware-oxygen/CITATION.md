# Citation

Delaware River Basin Commission. *A Pathway for Continued Restoration: Improving Dissolved Oxygen in the Estuary*. Report 2024-6, September 2024, figure 1-2 on page 4. <https://www.nj.gov/drbc/library/documents/ALDU_RestorationPathway/Report_RestorationPathway_sept2024.pdf>. Read on 2026-12-24. Book reference `drbc2024`.

## What it holds

`extract/july-and-august.csv`: for each year from 1965 to 2022 the median of the daily means of oxygen in July and August, in mg/L, at the monitor 01467200 of the USGS in Philadelphia.

## How it was made

The report prints no table. The figure has a box for each year with a thick line at the median. A program found the height of each line in the picture of the report and compared it with the marks 0 and 8 of the axis. One row of pixels is 0.012 mg/L. The values were then rounded to 0.05 mg/L.

## Uncertainty

- These are numbers read from a drawing. They can be wrong by 0.05 mg/L.
- The monitor moved twice: in July 1988 by about 90 metres, and after 2019 by 760 metres down the river (footnote 10 of the report). The report says that oxygen was measured "consistently at this general location".
- A median says nothing about the worst day. The boxes of the figure show that single days of one summer differ by several mg/L.
- The place lies in the tide, so the water at the monitor goes up and down the river twice a day.
