# Citation

| File | Source | Book reference |
| --- | --- | --- |
| `extract/signs.csv` | K. Mansouri, T. Ringsted, D. Ballabio, R. Todeschini and V. Consonni, "Quantitative Structure-Activity Relationship Models for Ready Biodegradability of Chemicals", *Journal of Chemical Information and Modeling* 53 (2013) 867, <https://doi.org/10.1021/ci4000213>; the set "QSAR biodegradation", UCI Machine Learning Repository, <https://doi.org/10.24432/C5TG7J> | `mansouri2013`, `ucibiodeg2013` |

## What the columns hold

The source file `biodeg.csv` has 41 numbers for each of 1055 substances and the class. The extract keeps the row number, the part of
the set, seven of the numbers and the class. It keeps nothing that names the substance.

| Column | What it holds |
| --- | --- |
| `row` | the place of the substance in `biodeg.csv`, from 1 to 1055 |
| `part` | `train` for the first 837 rows and `test` for the last 218, the split of the paper |
| `nX` | how many halogen atoms the molecule has |
| `NssssC` | how many carbon atoms have four carbon neighbours |
| `nArNO2` | how many nitro groups sit on an aromatic ring |
| `nArCOOR` | how many ester groups sit on an aromatic ring |
| `nCIR` | how many rings the molecule has |
| `nO` | how many oxygen atoms the molecule has |
| `nN` | how many nitrogen atoms the molecule has |
| `class` | `RB` if a test in a flask found the substance ready in 28 days, `NRB` if not |

## Uncertainty

- The class is the result of one kind of test, the OECD ready-biodegradability test. "Not ready" does not mean "never": a substance
  can break down slowly, or in a river and not in the flask. The test asks about degradation, not about harm.
- The seven numbers are counts in a drawing of the molecule, made by the authors with their software. Another drawing of the same
  molecule, for example with the nitro group written another way, could give another count.
- The authors kept 1055 substances from a larger collection and split them into 837 and 218 at random. Another split would give
  other shares.
- The counts are exact small integers. The shares that the book prints are rounded to one place after the point.
