# Citation

K. Bangert, E. Browncross and C. Omar, "Modular Open-Source Stirred Tank Reactor (MOSTR)", Mendeley Data, version 3 (2026). doi:[10.17632/z24ggxmg5f.3](https://doi.org/10.17632/z24ggxmg5f.3).

The book reference is `bangertdata2026` in `refs/bangertdata2026.yaml`. The article is `bangert2026`, in *HardwareX*, doi:[10.1016/j.ohx.2026.e00776](https://doi.org/10.1016/j.ohx.2026.e00776).

## What was measured

A clear vessel of a teaching laboratory at the University of Sheffield holds up to about a litre of water. Three stirrers sit on one shaft. Tap water flows in and out. The authors put in 20 mL of brine with 6.5 g of common salt at once. A probe at the outlet then read the conductivity of the water every two or five seconds. In the last test three such vessels stood in a row, each with its own probe.

## Files

`fetch.py` reads four of the workbooks and writes three files. Nobody typed a number of a test.

| File | Column | What it holds |
| --- | --- | --- |
| `readings.csv` | `test` | the workbook and the test in it, as 3.1; `row-1` to `row-3` are the three vessels in a row |
| | `seconds` | the time since the start of the record |
| | `mS_per_cm` | the reading of the probe, not changed |
| `tests.csv` | `water_mL` | the volume of water, from the height that the authors set |
| | `flow_L_per_min` | the flow that the authors printed |
| | `salt_g` | the salt in the pulse |
| | `stirrer`, `turns_per_min` | from the article |
| `calibration.csv` | `salt_g_in_50_mL`, `mS_per_cm` | seventeen solutions and what the probe read in them |

## Uncertainty

- **The zero.** The authors put a straight line through their first eight solutions, up to 28 mS/cm. This line calls 0.767 mS/cm clear water. But their own clear water read 0.44 in the calibration, and 0.36 to 0.74 in the tests. With the line, the end of each tail counts as nothing. This remark is ours.
- **The flow.** The article says that the meter has a constant error, which differs from unit to unit and has to be found for each. We do not know the error of these tests.
- **The salt that was found.** With the line and the printed flow the probe saw between 36 and 68 percent of the salt. The authors read this as a flow past the vessel. We do not know where the rest is.
- The volume leaves out what the stirrer and its frame take up.
- The time of the pulse is the start of the record. The authors do not give an uncertainty for it.
- Each test was done once.
