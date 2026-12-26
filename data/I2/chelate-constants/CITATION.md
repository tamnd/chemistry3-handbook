# Citation

Three data files of the program PHREEQC, by D. L. Parkhurst and C. A. J. Appelo, U.S. Geological Survey, https://github.com/usgs-coupled/phreeqc3 , folder `database`, as they stood on 2026-12-24 (`sit.dat`: 2026-12-25):

- `minteq.v4.dat` [`phreeqcminteq2024`]: en, methylamine, acetate, glycine, NTA and EDTA.
- `llnl.dat` [`phreeqcllnl2026`]: ammonia on nickel, copper, zinc and cadmium, with its heats.
- `sit.dat` [`phreeqcsit2026`]: oxalate, malonate, succinate and adipate, and a second set for ammonia, NTA and EDTA.

`minteq.v4.dat` is the table of the program MINTEQA2 of the U.S. Environmental Protection Agency. Its manual [`epaminteqa2supplement1999`] says where the numbers come from: most of them from versions of the NIST Standard Reference Database 46 of 1995 to 1997 (`NIST46.2`, `NIST46.4`), a few from an older table (`SCD2.62`). Nobody has opened the first papers for this book.

## Files

`extract/constants.csv`: one row for a metal, a ligand, a number of ligands and a file.

| Column | What it holds |
| --- | --- |
| `number` | how many ligands the complex has |
| `donors` | how many atoms of one ligand can hold the metal |
| `ring` | how many atoms the smallest chelate ring has, the metal counted; 0 for a ligand with one donor |
| `log_beta` | the logarithm of the overall constant at 25 °C and at an ionic strength of 0, for 1 mol/L |
| `heat_kj_per_mol` | the heat of the whole reaction; empty when the file has none |
| `measured_at_strength`, `measured_at_celsius` | the ionic strength and the temperature of the measurement before the makers of the file carried it to 0 and 25 °C; empty when the file does not say it |
| `first_source` | the mark of the file |

## What we changed

- A heat of exactly 0 in `minteq.v4.dat` stands for "no heat known". We leave the field empty.
- Ammonia is not taken from `minteq.v4.dat`: the file starts from the ammonium ion, has nickel only up to two ammonia, and the sign of one of its heats does not fit the others.

## Uncertainty

- The files give no errors. For nickel with two ammonia the three files have 4.89 (after adding the line of ammonium), 5.06 and 4.76.
- The heats of ammonia and the heats of en come from two different files. For six ammonia on nickel `llnl.dat` has −88.0 kJ/mol. The table of the U.S. National Bureau of Standards [`wagman1982`] gives −94.4 kJ/mol by our sum. So a difference of two heats is good to about 6 kJ/mol.
- The constants of the four dicarboxylates say what is bound, and not how. Whether the long ones close a ring is not in the number.
- `fetch.py --check` compares the csv file with its checksum, and `fetch.py DIR` makes it again from the three files. A program did this on 2026-12-25 with no fault. No person has compared the rows.
