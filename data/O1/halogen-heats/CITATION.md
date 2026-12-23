# Citation

Heats of formation: P. J. Linstrom and W. G. Mallard (editors), *NIST Chemistry WebBook, NIST Standard Reference Database Number 69*, National Institute of Standards and Technology, https://webbook.nist.gov/chemistry/, doi:[10.18434/T4D303](https://doi.org/10.18434/T4D303), read on 2026-12-23. The book reference is `nisthalomethanes2026`.

Bond energies: S. J. Blanksby and G. B. Ellison, *Acc. Chem. Res.* **2003**, *36*, 255-263, Table 1, doi:[10.1021/ar020230d](https://doi.org/10.1021/ar020230d). The book reference is `blanksby2003`.

## Files

| File | What it holds |
| --- | --- |
| `extract/heats.csv` | Heats of formation of 17 gases at 298 K, the value that we took, its uncertainty, and the other values on the same page |
| `extract/bonds.csv` | Eight bond energies at 298 K, as printed in kcal/mol, and in kJ/mol with one digit after the point |
| `extract/atoms.csv` | The heat of formation of the hydrogen atom, as printed in kcal/mol |
| `extract/steps.csv` | For methane and each halogen: the heats of the two turning steps and of the whole, and the bonds X-X and C-X, in whole kJ/mol |
| `extract/additions.csv` | For ethene and three hydrogen halides: the heats of the two turning steps and of the whole, in whole kJ/mol |

## How the steps come out

With 1 cal = 4.184 J. The whole of CH4 + X2 is the heats of CH3X and HX without those of CH4 and X2. The first step, X + CH4, costs the bond CH3-H and pays the bond H-X. The second step is what is left of the whole. The C-H bonds enter as whole numbers of kJ/mol, as the book prints them. The heat of a halogen atom comes from the bond H-X, the heat of HX and the heat of the hydrogen atom. It gives the bond X-X, and with the second step the bond C-X. For ethene the second step is the one that has two bonds in the table: it costs H-X and pays the C-H bond of ethane. The first step is what is left.

`fetch.py --check` computes all steps again.

## The checksums

We saved the text of each page on 2026-12-23. `SHA256SUMS` has the checksum of these texts, so that we can see in our copy which text we read. The pages can change, and the copies are not in this folder.

## Uncertainty

- Where NIST has more than one value we took the one of a review, or else the one with an uncertainty of about 1 kJ/mol. The others lie within 4 kJ/mol, but the one for fluoromethane from ion chemistry is 13 kJ/mol lower.
- Chloroethane is the mean of six values with an uncertainty of 8 kJ/mol. So the first step of hydrogen chloride and ethene is known to about 8 kJ/mol.
- The bond energies have uncertainties of 0.1 to 1.7 kJ/mol.
- The paper also prints heats for the atoms of bromine (28.62 kcal/mol) and iodine (26.04 kcal/mol). They do not fit the bonds H-Br and H-I of the same table by 7 and 2 kJ/mol, so we do not use them.
