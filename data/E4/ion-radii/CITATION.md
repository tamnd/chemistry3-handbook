# Citation

The radii are from R. D. Shannon, Acta Crystallographica A32, 1976, pages 751 to 767, <https://doi.org/10.1107/S0567739476001551>. We did not read the paper. We read a copy of its table, the file `periodic_table.json` of pymatgen, version 2023.9.10, <https://github.com/materialsproject/pymatgen>, on 2026-12-28. The book references are `shannon1976` and `shannonpymatgen2023`.

`data/M2/distances-and-radii` has compared this copy with a second one and found no difference in 484 values. The radii that stand in both folders are equal, and `fetch.py` checks it.

## What was measured

Distances between atoms in many crystals were measured. A radius was not. Shannon divided the distances into two parts, with an agreed size for oxide or fluoride.

## Files

| File | What it holds |
| --- | --- |
| `extract/radii.csv` | 93 effective ionic radii in pm, with the charge and the number of neighbours |

For iron, cobalt and manganese with the charge 2, and for iron with the charge 3, the table has more than one radius. We took the one for the high spin.

## Uncertainty

The source gives a radius to 1 pm or to 0.1 pm and no error. Distances computed from two radii are mostly within 2 or 3 pm of the measured ones in oxides. In a seat of a certain mineral the difference can be larger, because a seat is often not regular.
