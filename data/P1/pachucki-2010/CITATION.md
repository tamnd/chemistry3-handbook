# Citation

Krzysztof Pachucki, "Born-Oppenheimer potential for H2", *Physical Review A* **82**, 032509 (2010). doi:[10.1103/PhysRevA.82.032509](https://doi.org/10.1103/PhysRevA.82.032509). The numbers were read in the preprint, arXiv:1007.0322v2.

The book reference is `pachucki2010` in `refs/pachucki2010.yaml`.

## What the numbers are

The energy of two hydrogen atoms whose nuclei are held still at a distance r. Nobody measures this curve point by point. The author solved the equation of the two electrons for each distance.

## Files

`extract/h2-curve.csv` is Table IV up to 13 bohr, with nine digits of the energy. `fetch.py` reads it from the text of the preprint, so nobody typed it.

| Column | What it holds |
| --- | --- |
| `r_bohr`, `E_hartree` | The distance of the nuclei and the energy, as in the paper. Two atoms far apart have -1 hartree |
| `d_pm` | The same distance in picometres |
| `E_kJ_per_mol` | The energy of one mole of pairs, counted from zero for atoms far apart |

## Uncertainty

- The author gives more than twelve digits for each energy. The extract keeps nine, so its error is 0.001 kJ/mol or less.
- The nuclei stand still in this calculation. A real molecule trembles, so the energy that parts it is about 26 kJ/mol less than the depth of the curve.
- `fetch.py --check` compares the curve with measured numbers that are not in it. The lowest point is at 74.15 pm, and spectra give 74.144 pm. The bend at the lowest point gives a vibration of 4418 per cm, and spectra give 4401 per cm.
