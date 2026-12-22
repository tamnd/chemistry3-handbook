# Citation

D. Norman Craig, James I. Hoffman, Catherine A. Law and Walter J. Hamer, "Determination of the value of the faraday with a silver-perchloric acid coulometer", *Journal of Research of the National Bureau of Standards* **64A**, 381-402 (1960). doi:[10.6028/jres.064a.040](https://doi.org/10.6028/jres.064a.040).

The book reference is `craig1960` in `refs/craig1960.yaml`.

## What was measured

A steady current goes through a cell for some hours. The anode is a piece of silver in dilute perchloric acid, and it dissolves: each silver atom that leaves gives one electron to the wire. The authors weigh the silver before and after, and they know the current and the time. The mass of silver for each coulomb is the electrochemical equivalent of silver. With the molar mass of silver it gives the charge of one mole of electrons, the Faraday constant.

This is a data set to analyse. Do not repeat the experiment at home: perchloric acid is a strong acid and a strong oxidizer.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/runs.csv` | 394 | Table 10: one row for each of the 31 runs |

The columns of `runs.csv`:

| Column | What it is |
| --- | --- |
| `run`, `date` | The number of the run and its date, written as year-month-day |
| `silver` | Our short name for the sample: silver of the United States Mint, lot 1 or 2, or silver that the authors purified and melted themselves; then the gas or the vacuum in which it was last heated |
| `time_s` | The time in s |
| `cell_V` | The voltage of the standard cell, in V. The voltage over the resistor was held equal to it |
| `resistance_ohm` | The resistor in the circuit, in ohm |
| `current_A` | The current, in A |
| `charge_C` | The charge, in C, with small corrections for the start of the run and for side measurements |
| `silver_dissolved_g` | The mass that the anode lost to the current, in g |
| `sediment_g` | Small grains of silver that fell off the anode, in g. The authors collected and weighed them, and they are not in the mass before |
| `equivalent_uncorrected_mg_per_C` | The mass over the charge, in mg/C |
| `equivalent_mg_per_C` | The same after a correction for the impurities of the silver |

The table of the paper has also the voltage of a reference electrode and the uncertainty of the purity. They are not here.

## Two typings

The table was typed two times from the page image. The second typing was made without a look at the first one, and `typed-again/` has it. The two are the same in each number that both have. The columns `cell_V` and `resistance_ohm` were typed only once; their quotient gives the current of each row. Both typings were made by a program that reads images. No person has compared the table with the paper yet.

## Uncertainty

- The authors give 1.117972 mg/C with an uncertainty of 0.000019 mg/C as their final value (page 396). It is the mean of all 31 runs after a correction. Silver that was heated in hydrogen gave slightly lower values, and they put this down to hydrogen left in the metal. So they corrected these 15 runs back to zero hours in hydrogen. The numbers in `runs.csv` are those before this correction, and their mean is 1.117965 mg/C. Runs 18 to 26, the silver that they purified and melted in vacuum, needed no correction. Their mean is 1.117972 mg/C as well.
- One run differs from the mean by about 0.00002 mg/C, 2 parts in 100,000. The largest differences are those of run 17 (0.000055 lower) and run 18 (0.000049 higher).
- The paper turns the equivalent into the Faraday constant with the atomic weight of silver of 1960, on scales that are no longer in use. Take 107.8682 g/mol, the value of today: 1.117972 mg/C is then 96,485.6 C/mol with an uncertainty of 1.6 C/mol.

## Misfits

The current times the time gives the printed charge within 0.006 C, but for runs 18 (0.029 C) and 27 (0.050 C). The small corrections of the authors, which the table does not list, can be the reason. The extract has the numbers as they are printed.
