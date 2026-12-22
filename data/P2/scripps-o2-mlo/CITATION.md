# Citation

Scripps O2 Program, Scripps Institution of Oceanography at UC San Diego, *Flask O2/N2 and flask CO2, Mauna Loa Observatory, Hawaii, monthly*, files of the archive dated 12 May 2026. https://scrippso2.ucsd.edu/data/mauna-loa-observatory-hawaii/

The book reference is `scripps2026` in `refs/scripps2026.yaml`.

## What was measured

People fill glass flasks with air on Mauna Loa, 3397 m high, twice a month, and the laboratory in La Jolla measures the ratio of O2 to N2 and the CO2. The first flasks are from 1991.

The oxygen has the unit "per meg". It is the relative change of the ratio O2/N2 against a tank of air from the 1980s, in millionths: -400 per meg means that 400 of each million O2 molecules are gone. One ppm of CO2 is one molecule in a million molecules of dry air. A mole of air has 0.2095 mol of O2, so one per meg is 0.2095 micromole of O2 for each mole of air.

## Files

`extract/monthly.csv` has a row for each month from January 1991 to April 2026. `nan` means that no flask of that month counts.

| Column | What it holds |
| --- | --- |
| `year`, `month`, `date` | The month, and its middle as a part of the year |
| `o2_per_meg`, `co2_ppm` | The monthly value, columns 5 of the source |
| `o2_seasonal_removed_per_meg`, `co2_seasonal_removed_ppm` | The same without the cycle of the seasons, columns 6 |
| `o2_fit_per_meg`, `co2_fit_ppm` | The smooth curve of the programme with its seasons, columns 7 |

`extract/yearly.csv` has the means of the full years from 1991 to 2025, from column 9 of the source, in which a missing month has the value of the smooth curve. `o2_months` and `co2_months` are the months with a measurement. In 1991, 1992 and 2023 these are 7, 9 and 8, so these means lean on the curve.

## Uncertainty

- The files give no uncertainty. A guide is the scatter of the months about the smooth curve: 3 to 7 per meg for O2 in most years, which is about 1 ppm, and 0.2 to 0.6 ppm for CO2.
- Two months of O2 are far from the curve: December 2018 by 97 per meg and February 2022 by 34 per meg. The source keeps them without a flag, and so do we. December 2018 pulls the mean of that year down by about 8 per meg, or 1.7 ppm.
- `fetch.py` checks that no other month is more than 30 per meg from the curve.
- The programme can correct old months later. The numbers here are those of the files that name the archive of 12 May 2026.
