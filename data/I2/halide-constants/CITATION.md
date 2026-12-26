# Citation

Three data files of the program PHREEQC, by D. L. Parkhurst and C. A. J. Appelo, U.S. Geological Survey, https://github.com/usgs-coupled/phreeqc3 , folder `database`, as they stood on 2026-12-24:

- `minteq.v4.dat` [`phreeqcminteq2024`]: the numbers that the chapter uses.
- `wateq4f.dat` [`usgswateq4f2026`] and `llnl.dat` [`phreeqcllnl2026`]: only to show how far one table lies from another.

`minteq.v4.dat` is the table of the program MINTEQA2 of the U.S. Environmental Protection Agency. Its manual [`epaminteqa2supplement1999`] says where the numbers come from. The mark behind each constant is in the column `first_source`: `NIST46.2`, `NIST46.3` and `NIST46.4` are versions of the NIST Standard Reference Database 46 from 1995 to 1997, and `MTQ3.11` is an older version of the program itself. Nobody has opened the first papers for this book.

## Files

`extract/halides.csv`: one row for a metal, a halide and a file. `log_k1` is the logarithm of the constant of the first step, M + X = MX, at 25 °C and at an ionic strength of 0. `heat_kj_per_mol` is the heat of this step.

`extract/donors.csv`: the same for one acetate (oxygen) and one ammonia (nitrogen).

`extract/solids.csv`: an oxide or hydroxide and a sulfide of eleven metals. `oxide_log_k` belongs to solid + acid = metal ion + water, `sulfide_log_k` to solid + H⁺ = metal ion + HS⁻. `oxide_metal_atoms` counts the metal atoms in the line of the file.

| Column | What it holds |
| --- | --- |
| `measured_at_strength`, `measured_at_celsius` | the ionic strength and the temperature of the measurement before the makers of the file carried it to 0 and 25 °C; empty when the file does not say it |
| `first_source` | the mark of the file |
| `how` | `as printed`, or which line of the same file was taken away |

## What we changed

- For chromium(III), tin(II) and mercury(II) the file starts from an ion or a molecule with OH. We took the line of this species away, so that each row starts from the ion with water only.
- For ammonia the file starts from the ammonium ion. We added 9.244, the line of ammonium.
- `wateq4f.dat` gives heats in kcal. We multiplied them by 4.184.

## Uncertainty

- The file gives no errors. Two tables can differ by some tenths, and in a few rows by one or two. The three files stand side by side for this reason.
- The manual says that the way to an ionic strength of 0 becomes less reliable above 0.5. Rows that were measured at more than 0.5 are drawn hollow in the figures of the chapter, and so are rows for which the file does not say it. Three rows of mercury(II), measured at 0.5, are drawn full.
- The heats of chromium(III) do not agree with each other, and the chapter does not use them. The heat of silver with fluoride has the opposite sign in the two other files.
- `fetch.py --check` compares the csv files with their checksums, and `fetch.py DIR` makes them again from the three files. A program did this on 2026-12-24 with no fault. No person has compared the rows.
