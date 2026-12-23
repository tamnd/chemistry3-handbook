# Citation

Calculated for Chemistry 3.0 with PySCF 2.15.1. The program is described in Qiming Sun and others, "PySCF: the Python-based simulations of chemistry framework", *WIREs Computational Molecular Science* **8**, e1340 (2018). doi:[10.1002/wcms.1340](https://doi.org/10.1002/wcms.1340). Address of the program: <https://pyscf.org>.

The table is compared with the better calculation of Przybytek and others, 2017 (`przybytek2017` in `refs/przybytek2017.yaml`).

## What the numbers are

The energy of two helium atoms at 18 distances, less the energy of the same two atoms far apart. Method: coupled cluster with singles, doubles and an estimate of the triples, in the basis aug-cc-pVQZ. Each single atom is calculated with the functions of the second atom beside it, so that the pair has no advantage. The nuclei stand still.

## Files

The source is a calculation, so `SHA256SUMS` has the checksum of the program package that made it, as the Python Package Index gives it.

| Column | What it holds |
| --- | --- |
| `r_bohr` | The distance of the two nuclei in bohr. One bohr is 52.918 pm |
| `d_pm` | The same distance in picometres |
| `E_eV` | The energy of the pair in electronvolts. Zero is two atoms far apart |

## Uncertainty

The table compared with the seven printed values of Przybytek and others, in eV:

| bohr | pm | This table | Przybytek and others | Difference |
| --- | --- | --- | --- | --- |
| 3 | 159 | 0.32817 | 0.32468 | 0.00349 |
| 4 | 212 | 0.02620 | 0.02521 | 0.00099 |
| 5 | 265 | 0.00027 | −0.00004 | 0.00031 |
| 5.6 | 296 | −0.00080 | −0.00095 | 0.00015 |
| 6 | 318 | −0.00074 | −0.00083 | 0.00009 |
| 7 | 370 | −0.00037 | −0.00040 | 0.00003 |
| 9 | 476 | −0.00008 | −0.00009 | 0.00000 |

- The table is made for the wall, on a scale of several eV, and at 159 and 212 pm it is 1 and 4 percent too high. It is not good enough for the shallow hollow near 297 pm, where the basis misses about a sixth of the depth. For the hollow take the value of Przybytek and others, 11.0 K or 0.00095 eV.
- `fetch.py --check` allows 5 percent, or 0.0005 eV where the value is small. These limits were set after the comparison, so the check guards the file and does not prove the method.
- Nearer than 159 pm no second calculation has been compared.
