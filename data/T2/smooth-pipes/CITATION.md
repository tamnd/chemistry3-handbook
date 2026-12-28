# Citation

T. E. Stanton and J. R. Pannell, "Similarity of Motion in Relation to the Surface Friction of Fluids", *Philosophical Transactions of the Royal Society of London A* **214**, 199-224 (1914), read on 2026-12-26 in the scan <https://archive.org/details/philtrans06099318>. The book reference is `stantonpannell1914` in `refs/`.

## Files

| File | What it holds |
| --- | --- |
| `extract/friction.csv` | 74 rows of Tables II, III and IV. `fluid`: water, air or a thick oil. `diameter_cm`: the inner diameter of the pipe. `mean_speed_cm_s`: the mean speed. `wall_friction_dyn_cm2`: the friction on the wall for each area, in dyn/cm² (0.1 Pa). `ratio_times_100`: the friction divided by density and square of the speed, times 100, as printed. `reynolds`: speed times diameter divided by the kinematic viscosity, as printed. `temperature_c`: the temperature. `density_g_cm3`: printed for the oil, computed by us for water and for air at 1 atm |

The paper has several hundred rows. We chose rows by eye so that each pipe has some at low and some at high speed. Two rows of the paper are not in the file, because a number in them does not fit the other numbers of the row: water in the pipe of 0.7125 cm at 1670 cm/s, and oil at 10.25 cm/s.

## How it was made

The numbers were typed from pictures of pages 218 to 224. The program computes the ratio again from the speed, the friction and the density. Each row agrees with the printed ratio to 3 percent.

`SHA256SUMS` has the checksum of `paper.txt`, the text that a machine made of the scan, as archive.org gave it on 2026-12-28. The pictures of the pages have none.

## Uncertainty

The authors say that the points of the four brass pipes lie within 2 percent of the mean curve, but for a few. The kinematic viscosity is theirs, and we did not change it.
