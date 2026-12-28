# Citation

Seven records of the Crystallography Open Database, <https://www.crystallography.net/cod/>, numbers 1011163 to 1011169, taken on 2026-12-28. The address of a record is `https://www.crystallography.net/cod/NUMBER.cif`. They name the paper: E. R. Jette and F. Foote, "An X-Ray Study of the Wüstite (FeO) Solid Solutions", *The Journal of Chemical Physics* 1, 1933, 29 to 36, doi 10.1063/1.1749215. The book reference is `jette1933`. The paper was not opened. We read the records and the summary of the paper.

## What the file holds

`extract/cells.csv` has one line for each record:

- `iron_per_oxygen`: atoms of iron for one atom of oxygen, as the record gives it.
- `edge_angstrom`: the edge of the cube in ångström. 1 Å is 100 pm.
- `density_measured`: in g/cm³, as the record gives it.
- `note`: the last record is an FeO with all places full. The record calls it a hypothetical end, so it is not a sample, and it does not say how its edge and its density were found. The straight line through the six samples gives 433.2 pm at this end, as the record does.

## Uncertainty

- The records give no uncertainty.
- All six densities of real samples are 0.1 to 1.2 percent lower than the density of a cell with empty places. Pores and small cracks make a measured density too low.
- In 1933 lengths from X-rays were given in a unit that was later found to be about 0.2 percent off the ångström. We do not know whether the database has corrected the edges. If it has not, each computed density is about 0.6 percent too high. This changes nothing in the choice between the two models, which lie 6 to 10 percent apart.
- The program computes both models with the atomic masses 55.845 and 15.999.
