# Citation

33 single values, each with the page that it was read from:

- LibreTexts, "22.5: Crystal Field Theory", Table 22.5 [`libretextscrystalfield2022`], https://chem.libretexts.org/Bookshelves/General_Chemistry/Book%3A_General_Chemistry%3A_Principles_Patterns_and_Applications_(Averill)/22%3A_The_d-Block_Elements/22.05%3A_Crystal_Field_Theory . The page takes them from Shriver, Atkins and Langford, *Inorganic Chemistry*, second edition, 1994, which nobody has opened for this book.
- R. J. Lancashire, "20.7F: Interpretation of Electronic Absorption Spectra", LibreTexts [`libretextslancashire2023`], https://chem.libretexts.org/Bookshelves/Inorganic_Chemistry/Map%3A_Inorganic_Chemistry_(Housecroft)/20%3A_d-Block_Metal_Chemistry_-_Coordination_Complexes/20.07%3A_Electronic_Spectra_-_Absorption/20.7F%3A_Interpretation_of_Electronic_Absorption_Spectra_-_Tanabe-Sugano_Diagrams : the first band of complexes of chromium(III) and nickel(II).
- S. Raiguel, K. Binnemans, *Reaction Chemistry & Engineering* 11, 2042 to 2052, 2026, https://doi.org/10.1039/d6re00168h [`raiguel2026`]: copper(II) in water, 809 nm.

## File

`extract/gaps.csv` has one row for each complex.

| Column | What it holds |
| --- | --- |
| `complex` | the formula; `emerald` is chromium(III) in that stone |
| `gap_per_cm` | the gap in cm⁻¹ |
| `how` | `table of gaps`: the page prints it as a gap; `first band`: the page prints the lowest band, and for d³, d⁸ and d⁹ with six neighbours this band is the gap |
| `source` | the key of the book reference |

## Uncertainty

- No page gives an error. Two sources for one complex can differ by some hundred cm⁻¹: chromium(III) with six water has 17,400 in one table and a first band at 17,000 in the other.
- The first papers behind the numbers were not opened.
- `fetch.py DIR` looks whether each number still stands in a table cell of its page. A program did this on 2026-12-24 with no fault. No person has compared the rows. The value for copper is not in this check.
- `SHA256SUMS` has the checksums of the two pages as they came on 2026-12-24. A page on the web can change a word of its frame, so another checksum is no fault as long as `fetch.py DIR` finds each number.
