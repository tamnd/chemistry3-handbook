# Citation

D. D. Wagman, W. H. Evans, V. B. Parker, I. Halow, S. M. Bailey and R. H. Schumm, *Selected Values of Chemical Thermodynamic Properties*, National Bureau of Standards Technical Note 270-3, Washington, D.C., January 1968. doi:[10.6028/NBS.TN.270-3](https://doi.org/10.6028/NBS.TN.270-3). The book reference is `wagman1968`.

## Files

| File | What it holds |
| --- | --- |
| `extract/heats.csv` | The heat of formation at 298.15 K of 16 species in kcal/mol, as printed, with the printed page |
| `extract/bonds.csv` | Twelve bond energies in kJ/mol, computed from these heats and rounded to whole numbers, with the compound that each comes from |

## How a bond energy comes out

1 cal is 4.184 J. A molecule in the gas is taken apart into its atoms, and the heat for this is shared among its bonds. C-H comes from methane, Si-H from silane, N-H from ammonia and O-H from water. The bond between two equal atoms is what is left of ethane, disilane, hydrazine and hydrogen peroxide after their bonds to hydrogen are counted. C=O is half of carbon dioxide. Si-O is a quarter of quartz, a solid: each silicon atom there has four bonds to oxygen.

`fetch.py --check` computes all twelve again.

## One typing

The numbers were typed once, by a program that read the page images. Nobody typed them a second time, and no person has compared them with the pages. Two other checks stand in for that. Nine of the heats agree with the CODATA key values of 1989 (`cox1989`) within 0.5 kJ/mol or within the uncertainty that CODATA gives. And nine of them are also in `data/P2/nbs-270`, which was typed two times, with the same numbers.

## Uncertainty

- The source gives no uncertainty for a single value. It says that in general the uncertainty is between 2 and 20 units of the last figure.
- The weakest number is Si(g). CODATA gives it with an uncertainty of 8 kJ/mol. It enters Si-H, Si-Si and Si-O.
- A bond energy is a mean, and it depends on the compound. From Si3H8 the same way of counting gives 202 for Si-Si and not 199.
- The heats of the four chains with oxygen, from the whole numbers of the table, differ from the ones of the heats of formation by at most 4 kJ/mol.
