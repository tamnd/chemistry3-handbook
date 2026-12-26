# Citation

Seven records of the Crystallography Open Database (COD), <https://www.crystallography.net/cod/>. Each record takes its structure from a paper. We read the records, and not the papers.

| Record | Crystal | Paper | Book reference |
| --- | --- | --- | --- |
| 2310445 | (NH₄)₂Mn(SO₄)₂·6H₂O, no temperature given | H. Montgomery, R. V. Chastain and E. C. Lingafelter, Acta Crystallographica 20, 1966, pages 731 to 733 | `cod2310445` |
| 2310448 | (NH₄)₂Fe(SO₄)₂·6H₂O, no temperature given | H. Montgomery, R. V. Chastain, J. J. Natt, A. M. Witkowska and E. C. Lingafelter, Acta Crystallographica 22, 1967, pages 775 to 780 | `cod2310448` |
| 2204139 | (NH₄)₂Co(SO₄)₂·6H₂O, 298 K | X.-H. Li and Z.-G. Li, Acta Crystallographica E 60, 2004, pages i114 and i115, doi:10.1107/S1600536804018872 | `cod2204139` |
| 2009678 | (NH₄)₂Ni(SO₄)₂·6H₂O, 298 K | T. H. Tahirov, T.-H. Lu, C.-C. Huang and C.-S. Chung, Acta Crystallographica C 50, 1994, pages 668 and 669, doi:10.1107/S0108270193010492 | `cod2009678` |
| 2019135 | (NH₄)₂Cu(SO₄)₂·6H₂O, 273 K | M. Weil, Acta Crystallographica C 69, 2013, pages 990 to 994, doi:10.1107/S0108270113020027 | `cod2019135` |
| 7231661 | (NH₄)₂Zn(SO₄)₂·6H₂O, 295 K | A. Pérez-Benítez and S. Bernès, RSC Advances 8, 2018, page 34921, doi:10.1039/C8RA05162C | `cod7231661` |
| 7061270 | CuSO₄·5H₂O, 100 K | M. A. Ibrahim and R. T. Boeré, New Journal of Chemistry 46, 2022, pages 5479 to 5488, doi:10.1039/D2NJ00169A | `cod7061270` |

## Files

`fetch.py` computes all numbers from the cell, the symmetry and the places of the atoms, so nobody typed them.

| File | What it holds |
| --- | --- |
| `extract/distances.csv` | `record`, `crystal` (double salt or sulfate), `metal`, `d`: the number of d electrons of the ion with two charges, `place`: the sulfate has two kinds of place for copper, `atom`: the oxygen in the record, `times`: how many of the six neighbors have this distance, `pm`: the distance in picometres |

In all seven crystals the metal stands on a center of symmetry. So the six neighbors come in three pairs.

## Uncertainty

- The records of 1966 and 1967 give no uncertainty for the places. The places have four digits, so the last digit moves a distance by about 0.1 pm; the error of the measurement is larger and not in the file.
- The five newer records are good to 0.3 pm or better.
- The crystals were measured at different temperatures, and two records name none.
- A distance in a crystal is the distance between mean places. It does not show how far the atoms move about them.
