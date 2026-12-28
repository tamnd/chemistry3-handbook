# Citation

- H. Hall and others, "Glucotypes reveal new patterns of glucose dysregulation", *PLOS Biology* 16, e2005143 (2018), <https://doi.org/10.1371/journal.pbio.2005143>, table "S1 Data": the values of the instruments of the 57 volunteers. The reference of the book is `hall2018`. The table was downloaded on 2026-12-28.

## Files

| File | What it holds |
| --- | --- |
| `extract/days.csv` | two whole days of two volunteers, 287 values each: `curve` (A or B, letters of ours), `minute` after midnight on the display of the instrument, `glucose_mg_per_dl` |

The book divides by 18.016 to get mmol/L. The extract has no mark of a person, no age and no date. `fetch.py` has the marks of the table, because the days cannot be found without them.

## Uncertainty

The instrument sits under the skin and measures the fluid between the cells, and not the blood. It follows the blood with a delay of some minutes. The table gives whole numbers of mg/dL (0.06 mmol/L) and no error. At 7:01 curve A jumps from 78 to 95 mg/dL in one step. The table does not say if this is the body or the instrument.

**The two days are a choice of ours.** We looked for whole days with a flat night and hills that can be read. They are not typical for all volunteers or for all days, and no share of anything follows from them. The table does not say when a person ate, slept or walked.
