# Citation

L. Michaelis and M. L. Menten, "Die Kinetik der Invertinwirkung", *Biochemische Zeitschrift* **49**, 333-369 (1913), as given in Table 1 of K. A. Johnson and R. S. Goody, "The original Michaelis constant: translation of the 1913 Michaelis-Menten paper", *Biochemistry* **50**, 8264-8269 (2011). doi:[10.1021/bi201284u](https://doi.org/10.1021/bi201284u), [PMC3381512](https://pmc.ncbi.nlm.nih.gov/articles/PMC3381512/).

The book reference is `johnson2011` in `refs/johnson2011.yaml`. We read the paper of 2011 and not the paper of 1913.

## What was measured

Invertase, an enzyme from yeast, splits cane sugar (sucrose) into glucose and fructose. The mixture turns the plane of polarised light less and less, and in the end the other way. From this turning the authors found the part of the sugar that had reacted. There are five runs with the same amount of enzyme and five concentrations of sugar.

## Files

`extract/time-courses.csv` is Table 1. `fetch.py` reads it from the page of the article, so nobody typed it.

| Column | What it holds |
| --- | --- |
| `sucrose_mmol_per_L` | The concentration of sugar at the start |
| `t_min` | The time in minutes |
| `part_reacted` | The part of the sugar that had reacted, [P]/[S0] |
| `const_per_min` | The constant that Michaelis and Menten computed from this row, r_max/K_M |
| `in_mean` | 1 if they used the constant for their mean, 0 if it stands in brackets |

## Uncertainty

- The table gives no errors. The scatter of the constant is a guide: 0.0454 ± 0.0032 per minute, 7 percent.
- We computed the constant of each row again from the time and the part, with the formula in the paper of 2011 and with 16.7, 58.8 and 91 mmol/L for sucrose, fructose and glucose. In 26 of 31 rows it agrees within 2.5 percent. In five it does not: 166.7 mmol/L at 8 min (0.0485 and not 0.0444), 83 at 90 min (0.0485, not 0.0447), 41.6 at 132.7 min (0.0515, not 0.0443) and at 154.7 min (0.0474, not 0.0405), and 20.8 at 1372 min (0.0058, not 0.058, a slip of a factor of ten). Such rows can have a slip in the arithmetic of 1913 or a wrong digit in one of the two papers.
- The times and the parts of these five rows lie on the smooth curves of their runs, so the book uses them. It does not use the constants.
- The paper of 2011 does not give the temperature.
