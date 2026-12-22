# Citation

Roger G. Bates and Gladys D. Pinching, "Acidic dissociation constant of ammonium ion at 0° to 50° C, and the base strength of ammonia", *Journal of Research of the National Bureau of Standards* **42**, 419-430 (1949). doi:[10.6028/jres.042.037](https://doi.org/10.6028/jres.042.037).

The book reference is `bates1949` in `refs/bates1949.yaml`.

## What was measured

The authors measured the voltage of cells with a hydrogen electrode and a silver-silver chloride electrode in 19 solutions. Each solution had as much ammonia as ammonium chloride. From the voltages, extended to infinite dilution, they found the acid constant Ka of the ammonium ion, NH4+ + H2O = NH3 + H3O+, at eleven temperatures. The base constant of ammonia comes from Ka and the ion product of water: Kb = Kw/Ka.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/table-3.csv` | 425 | Table 3: the temperature in °C, -log Ka and its uncertainty, Ka times 10^10, -log Kb, and Kb times 10^5 |

## Two typings

The table was typed two times from an image of the page. The second typist did not see the first typing. `typed-again/` has the second typing, and the two are the same. Both typists were programs that read images. No person has compared the table with the paper yet. `fetch.py --check` computes the last three columns again from the first ones, and the smooth line of the authors (Table 4) fits each -log Ka within 0.002.

## Uncertainty

- The number after ± in Table 3 is 0.0007 to 0.0012 in -log Ka. It holds the scatter of the 19 solutions.
- The line -log Ka = 2727.42/T + 0.0973 of the authors misses the values by 0.0011 on average (page 425). They used T = t + 273.16.
- The authors think that the enthalpy at 25 °C is right within 0.3 kJ/mol (page 426). The scatter of the points about the line gives only 0.04 kJ/mol. A second formula of the paper, with an enthalpy that changes with the temperature, fits as well as the line.
- Kb also holds the error of the ion product of water, which the paper takes from other work.
