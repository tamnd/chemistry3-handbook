# Citation

- U.S. Department of Defense, *Metallic Materials and Elements for Aerospace Vehicle Structures*, MIL-HDBK-5G, 1 November 1994, volumes 1 and 2. https://archive.org/details/DTIC_ADA295150 and https://archive.org/details/DTIC_ADA322636. References `milhdbk1994a` and `milhdbk1994b`.
- Forest Products Laboratory, *Wood Handbook: Wood as an Engineering Material*, FPL-GTR-282, Forest Products Laboratory, 2021. https://archive.org/details/wood-handbook-fpl-gtr-282-2021_202612. Reference `woodhandbook2021`.
- R. G. Munro, "Evaluated Material Properties for a Sintered alpha-Alumina", *Journal of the American Ceramic Society* 80, 1919 (1997), as the property summary of NIST. https://srdata.nist.gov/CeramicDataPortal/Pds/Scdaos. Reference `munro1997`. We read the summary and not the paper.
- Pages of Wikipedia, read in December 2026. References `wikipediayoungsmodulus2026`, `wikipediaspecificmodulus2026`, `wikipediatensilestrength2026`, `wikipediaspecificstrength2026`, `wikipediahdpe2026` and `wikipediapolycarbonate2026`.

## Files

| File | Column | What it holds |
| --- | --- | --- |
| `handbook.csv` | `solid`, `quantity`, `value`, `unit` | eight solids as the handbooks print them, in pounds and inches where they do so |
| | `source`, `place` | the reference, and the table with its page |
| `solids.csv` | `solid`, `letters`, `family`, `state` | 22 solids, two letters for the map, and the state that the numbers belong to |
| | `density_low` to `strength_high` | g/cm3, GPa and MPa; a range has two different ends |
| | `strength_is` | what kind of stress: yield, break in a pull, break when bent |
| | `source` | the references |

`handbook.csv` was typed two times from the pictures of the pages on 2026-12-28, by the same writer.

## Uncertainty

- **Metals.** The strengths are design values: nearly every piece on sale is stronger. The value of the aluminium alloy is the one that 99 of 100 pieces reach. The titanium alloy is a plate, and a thin sheet has 869 MPa instead of 827.
- **Wood** has the mean of small, clear pieces without knots. A real pole has knots and slanting grain and is weaker. The density has 12 percent of water in it. The specific gravity of balsa belongs to fresh wood, and we changed it to 12 percent with equation 4-13 of the handbook. Across the grain all three woods are far softer and weaker.
- **Alumina** is a mean of many papers, with 416 (30) GPa and 267 (30) MPa.
- **Encyclopedia.** The other values are orders of size. We did not open the sources behind them. The carbon fibre has its modulus from one page and its strength from another, so they do not belong to one plate.
- A strength in a pull, one in bending and a yield strength are three things. A map that has all of them shows orders of size only.
