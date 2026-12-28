# Citation

Seventeen records of the Crystallography Open Database, <https://www.crystallography.net/cod/>, entries 9005017 to 9005033, taken on 2026-12-28. The address of a record is `https://www.crystallography.net/cod/NUMBER.cif`. Book reference: `codkihara2026`.

All seventeen records name one paper: K. Kihara, "An X-ray study of the temperature dependence of the quartz structure", European Journal of Mineralogy 2 (1990) 63 to 77. The paper was not opened for this folder. We read the records.

## What the file holds

`extract/cells.csv` has one row for each record, from cold to hot:

- `record`: the number of the entry.
- `kelvin`: the temperature of the measurement.
- `group`: the symbol of the space group as the record writes it.
- `a`, `c`: the two edges of the cell in ångström (1 Å is 100 pm). The angles are 90, 90 and 120 degrees, and the cell holds three units SiO2.
- `si_x`: the place of silicon, which is (x, 0, 0).
- `o_x`, `o_y`, `o_z`: the place of oxygen. All places are parts of the edges.

`fetch.py --check` computes from each row the volume, the density, the four distances from silicon to oxygen, and the turn of the tetrahedron about its twofold axis. The turn is our own way to say in one number how far a tetrahedron stands from its place in the hot form.

## Uncertainty

- The records give the edges to four digits after the point and the places to four or five. The edges scatter by about 0.0005 Å from one hot record to the next. The errors that the paper gives were not looked up.
- The records at 838 and 848 K stand on two sides of the change. Between them there is no record, so this folder cannot say at which temperature the change comes.
- In the hot form the place of an atom is the middle of a wide swing. So the distances from silicon to oxygen that we compute for the hot form, 1.59 Å, look shorter than those of the cold form, 1.61 Å. The bonds need not be shorter.
