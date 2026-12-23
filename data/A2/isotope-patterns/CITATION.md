# Citation

The shares and the masses of the stable isotopes of H, C, N, O, F, S, Cl, Br and I, and the patterns that chlorine and bromine make. A2, Chapter 3, uses them. The reference of the book is `nistisotopes2015`: J. S. Coursey, D. J. Schwab, J. J. Tsai and R. A. Dragoset, "Atomic Weights and Isotopic Compositions with Relative Atomic Masses", National Institute of Standards and Technology, <https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=&ascii=ascii2&isotype=some>, read on 23 December 2026.

## Files

| File | What it holds |
| --- | --- |
| `extract/isotopes.csv` | 19 isotopes: the mass in u, rounded to six decimals, the share of the atoms from 0 to 1, and the uncertainty of the share as the page prints it in brackets |
| `extract/patterns.csv` | computed by `fetch.py`: for up to four chlorine and four bromine atoms, and not more than six together, the share of the ions at 0, 2, 4 and more units above the lightest one, and the height in percent of the tallest peak |

## The checksums

`SHA256SUMS` has the checksum of the page of NIST as we saved it on 23 December 2026 (`nist.html`), so that we can see which text we read. The page can change, and the copy is not in this folder.

## Uncertainty

The shares are means for matter on Earth. The page gives 0.7576 with an uncertainty of 0.0010 for ³⁵Cl and 0.5069 with 0.0007 for ⁷⁹Br. For one chlorine atom the second peak is then 32.0 percent with an uncertainty of 0.2. The share of ¹³C is 0.0107 with 0.0008. This is more than seven percent of its value, and it limits what M+1 can tell about a large molecule. The patterns take the halogens only: they leave out ¹³C and all other isotopes.

## Two readings

`fetch.py DIR` gets the page again and compares each share and each mass. It found no difference on 23 December 2026. No person has compared the table with the page.
