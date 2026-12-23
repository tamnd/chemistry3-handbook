# Citation

US Environmental Protection Agency, *America's Children and the Environment*, Biomonitoring: Lead, Indicator B1, "Lead in children ages 1 to 5 years: Median and 95th percentile concentrations in blood, 1976-2020". Sheet <https://www.epa.gov/system/files/documents/2025-12/b1.xlsx>, page <https://www.epa.gov/americaschildrenenvironment/biomonitoring-lead>, both read on 2026-12-23. The source names the National Health and Nutrition Examination Survey (NHANES) as the origin of the numbers.

The book reference is `epaace2026` in `refs/`.

## What it is

Thirteen surveys of the blood of children of one to five years in the United States. `extract/children.csv` has the first and the last year of each survey, the median and the 95th percentile, in micrograms of lead in one decilitre of blood.

## What to know before you use it

- There is no survey between 1981 and 1987 and between 1995 and 1998. A line across these years is a guess.
- The last survey ends in March 2020.
- The surveys are samples. The source gives the errors in the report and not in this sheet. It asks for caution with some values and marks them there.
- The numbers are for one country. They do not say what happened elsewhere.

## Uncertainty

- Each number is an estimate from a sample of children, and not a count of all children. The sheet gives no error for a value, so this file gives none.
- The 95th percentile rests on few children of each survey and is less sure than the median.
- The numbers are printed with one or two figures after the point. A small step from one survey to the next says little. The fall from the first survey to the last is far larger than any rounding.

## Who has read the numbers

`fetch.py` compares each number with the cell of the sheet. No person has done it yet.
