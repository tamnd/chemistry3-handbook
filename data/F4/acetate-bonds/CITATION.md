# Citation

Four entries of the Crystallography Open Database (COD), <https://www.crystallography.net/cod/>. Each entry takes its structure from a paper. We read the entries and not the papers.

| Entry | Crystal | Paper | Book reference |
| --- | --- | --- | --- |
| 2008187 | acetic acid, 40 K | R. Boese, D. Bläser, R. Latz and A. Bäumen, *Acta Crystallographica C* **55** (1999), doi:[10.1107/S0108270199099862](https://doi.org/10.1107/S0108270199099862) | `cod2008187` |
| 7229207 | ethylammonium acetate, 100 K | J. F. B. Pereira, P. S. Barber, S. P. Kelley, P. Berton and R. D. Rogers, *Phys. Chem. Chem. Phys.* (2017), doi:[10.1039/C7CP05710E](https://doi.org/10.1039/C7CP05710E) | `cod7229207` |
| 7229205 | hydroxylammonium acetate, 296 K | the same paper | `cod7229205` |
| 4500141 | lithium acetate dihydrate, 100 K | F. J. Martínez Casado and others, *Crystal Growth & Design* **11** (2011), 1021 | `cod4500141` |

## Files

`fetch.py` reads all files from the entries, so nobody typed them.

| File | What it holds |
| --- | --- |
| `extract/cells.csv` | the temperature in kelvin, the edges of the unit cell in angstroms and its angles in degrees |
| `extract/atoms.csv` | the places of the atoms of the acid or the acetate ion, as fractions of the edges, and one hydrogen atom of hydroxylammonium |
| `extract/bonds.csv` | the lengths of the two bonds from carbon to oxygen as the authors give them, with the standard uncertainty, both in picometres |

## Uncertainty

- The standard uncertainty of one length is between 0.10 and 0.19 pm. `fetch.py --check` computes each length again from the places of the atoms, and the largest difference is below 0.05 pm.
- X-rays see the electrons. A hydrogen atom has one, and it is drawn toward its neighbour. So the 156 pm from the hydrogen atom to the oxygen atom is less certain than the other lengths, and it is a little too long in most structures of this kind.
- In the lithium salt a mirror of the crystal carries one oxygen atom to the other. Its two bonds are equal by this symmetry, and not by a measurement of two numbers.
- The atoms tremble, and at a higher temperature a bond seems a little shorter than it is. The lengths are not corrected for this.
