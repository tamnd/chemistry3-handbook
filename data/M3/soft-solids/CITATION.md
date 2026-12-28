# Citation

**Rubber.** H. Holthusen, M. Flaschel, D. Martonová and E. Kuhl, "Benchmarking data-driven material models on the classic Treloar dataset (source code and results)", Zenodo, dataset (2026). doi:[10.5281/zenodo.21915635](https://doi.org/10.5281/zenodo.21915635). The numbers were measured by L. R. G. Treloar and printed in *Transactions of the Faraday Society* 40, 59 (1944); we did not read that paper.

**Polyethylene.** Q. Su, L. Wu, Q. Yue, X. Gao, X. Cao and H. Shi, "Design and optimization of a butterfly-shaped grafting clip and cutting mechanism based on finite element simulation", *PLoS One* 21(1), e0339854 (2026), S2 Table. doi:[10.1371/journal.pone.0339854](https://doi.org/10.1371/journal.pone.0339854).

The book references are `holthusen2026` and `su2026`.

## What was measured

- Rubber: a strip of vulcanized natural rubber at 20 °C, pulled in one direction. Fourteen pairs of stretch and stress, up to 7.25 times the length at the start. The archive holds the numbers inside a program.
- Polyethylene: five pieces of a plastic wire from which clips for young plants are made, pulled in a testing machine. The paper gives a modulus of 207 MPa. It does not say which kind of polyethylene it is.

## Files

| File | Column | What it holds |
| --- | --- | --- |
| `rubber.csv` | `stretch`, `stress_mpa` | the length over the first length; the pull over the first area |
| `polyethylene.csv` | `pull` | the number of the pull, 1 to 5 ("Group One" to "Group Five" in the sheet) |
| | `strain_percent`, `stress_mpa` | as in the sheet, rounded to three decimals |

## Uncertainty

- **The start of the polyethylene.** The first reading stands at a strain of 4.5 percent with only 0.6 MPa, and the next two rise steeply. We read this as slack: the wire was not yet tight. For the chapter we move each curve so that its steepest line at the start goes through zero. The shift is ours.
- **The end of the polyethylene.** The last reading is not marked as a break. The paper names 10 to 11 MPa as the limit of strength, which fits the first top of the curves, while the stress at the end is 17 MPa.
- **The rubber** is one sample of 1944. The last reading is not the break either.
- The slope of the polyethylene at the start comes from two readings, 257 MPa for the first pull, and differs from the 207 MPa of the paper.
