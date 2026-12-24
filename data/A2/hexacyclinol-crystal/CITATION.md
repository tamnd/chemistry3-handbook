# Citation

The places of the 30 carbon and oxygen atoms of one molecule in a crystal of hexacyclinol. A2, Chapter 13, uses them. The reference of the book is `pinkerton2010`: D. M. Pinkerton, M. G. Banwell and A. C. Willis, "(+)-Hexacyclinol", Acta Crystallographica Section E, 2010, volume 66, pages o342-o343, <https://doi.org/10.1107/S1600536810000620>. We read the tables on the page of PubMed Central, PMC2979687, on 23 December 2026.

## Files

| File | What it holds |
| --- | --- |
| `extract/atoms.csv` | 30 atoms of the first of three molecules: the place in parts of the edges of the cell with its uncertainty, the size Ueq and the six numbers of the ellipse, both in Å² |
| `extract/places.csv` | computed by `fetch.py`: the places in Å, two decimals |
| `extract/oxygen-distances.csv` | computed by `fetch.py`: the 21 distances between the seven oxygen atoms in Å |

The cell has three right angles and the edges 10.8270, 20.0530 and 28.0247 Å.

## The checksums

`SHA256SUMS` has the checksum of the page of PubMed Central as we saved it (`hexpmc.html`), so that we can see which text we read. The page can change around the paper, and the copy is not in this folder.

## Uncertainty

The last digit of a place is uncertain by one to three steps, which is 0.001 to 0.003 Å. The crystal was made from a synthetic sample, not from the fungus. We left out the hydrogen atoms and the other two molecules.

## Two readings

`fetch.py DIR` compares each number of `atoms.csv` with the page. It found no difference on 23 December 2026. No person has compared the table with the page.
