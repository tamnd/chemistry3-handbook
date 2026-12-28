# Citation

Thirteen records of the Crystallography Open Database, <https://www.crystallography.net/cod/>, taken on 2026-12-28. The address of a record is `https://www.crystallography.net/cod/NUMBER.cif`. The papers were not opened. We read the records.

| Records | Crystals | Paper that the records name | Book reference |
| --- | --- | --- | --- |
| 9003308, 9003304, 9003264, 9003259, 9003221, 9003216, 9003183, 9003178, 9003144, 9003141, 9003112 | NaCl, nine mixed crystals, KCl | D. Walker, P. K. Verma, L. M. D. Cranswick, R. L. Jones, S. M. Clark and S. Buhre, "Halite-sylvite thermoelasticity", American Mineralogist 89 (2004) 204 to 210 | `walker2004` |
| 9009741, 9009736 | K0.3Rb0.7Cl, RbCl | M. Ahtee, "Lattice constants of some binary alkali halide solid solutions", Annales Academiae Scientiarum Fennicae A6 Physica 313 (1969) 1 to 11 | `cod9009741` |

The nine mixed crystals of the first line carry the note "Sample: b&w". We read this as Barrett and Wallace, who measured the row in 1954 (`barrett1954`). The records themselves do not say it in words.

## What the file holds

`extract/cells.csv` has one line for each record:

- `row`: the two ends of the row, NaCl-KCl or KCl-RbCl.
- `share`: the share of the second salt of the row, from 0 to 1.
- `edge_angstrom`: the edge of the cube in ångström. 1 Å is 100 pm.
- `kelvin`: the temperature of the record, empty where the record has none.

## Uncertainty

- The records give no uncertainty. The last printed digit of an edge is 0.01 pm.
- The record of 0.8 KCl was taken at 23 °C and the others at 25 °C. Two degrees change the edge by less than 0.1 pm, so this does not explain why the point lies higher than its two neighbours.
- The KCl end of the second row comes from the first paper. The two papers may have used different scales.
