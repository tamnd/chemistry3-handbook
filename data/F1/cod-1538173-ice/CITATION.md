# Citation

Crystallography Open Database, entry [1538173](https://www.crystallography.net/cod/1538173.html), ordinary ice (ice Ih) at 243 K. A. Goto, T. Hondoh and S. Mae, "The electron density distribution in ice Ih determined by single-crystal x-ray diffractometry", *Journal of Chemical Physics* **93**, 1412-1417 (1990). doi:[10.1063/1.459150](https://doi.org/10.1063/1.459150).

The book reference is `goto1990` in `refs/goto1990.yaml`. We read the file of the entry and the abstract of the paper. The address of the database did not answer on 2026-12-22, and the file came from its mirror at `qiserver.ugr.es`.

## What was measured

X-rays went through a single crystal of ice, and the places of the atoms were computed from the pattern of the spots. The space group is P 63/m m c, and the cell holds four molecules. The file does not name the temperature. The abstract gives it: 243 K.

## Files

All three are lines of the file, taken by `fetch.py`.

- `extract/cell.csv`: the edges in angstrom, the angles in degrees, the volume in cubic angstrom, and the number of molecules in the cell.
- `extract/atoms.csv`: the label, the fractional coordinates and the occupancy of the three atoms of the list.
- `extract/moves.csv`: the 24 moves of the space group. They make all atoms of the cell from the three atoms of the list.

## Uncertainty

- The file gives no uncertainty for the edges and the coordinates. We take the last digit as uncertain.
- 0.3333 and 0.6667 stand for one third and two thirds, because the atom lies on an axis of the crystal. The check uses the thirds.
- Each hydrogen place has the occupancy 0.5: it is filled in half of the cases. The abstract of the paper gives the O-H distances 0.85(2) Å in the slanting directions and 0.82(3) Å along c, both shorter than the true bonds, because X-rays see the electrons and not the nucleus. The file gives 0.846 Å for H2, which agrees, and 1.001 Å for H1, which does not agree with the abstract. The reason for the difference is not known to us. The data lab of the chapter shows it.
