# Citation

Tianchi Cao, Gregor Trefalt and Michal Borkovec, *Dataset from: Aggregation of colloidal particles in the presence of hydrophobic anions: Importance of attractive non-DLVO forces*, Zenodo, published on 27 November 2018, <https://zenodo.org/records/1574615>, read on 2026-12-28. The book reference is `cao2018data`. The paper to the data has the number 10.1021/acs.langmuir.8b03191. It is not open, and we did not read it.

The numbers come from two files of the record: `Fig2_a_0mM_points.dat` and `Fig3_a_0mM.dat`.

## What it holds

An experiment. Round grains of polystyrene with a plus charge are in water with a salt whose minus ion, tetraphenylborate, is large and oily and likes to sit on the grain. No other salt was added. All points are in `extract/sticking-ion.csv`.

| Column | Meaning |
| --- | --- |
| `quantity` | `stability ratio`, the rate of the fastest clumping divided by the rate in this water, no unit; or `electrokinetic potential`, the zeta potential in V |
| `salt` | `NaPh4B`, sodium tetraphenylborate |
| `concentration` | the salt in mol/L. The source has mmol/L |
| `value` | the value of the quantity |

## Uncertainty

- The files give no uncertainty. Two points at 0.001 mmol/L differ by 6 mV, and this is the best sign of it.
- Some neighbours in the stability ratio jump. At 0.76 mol/L the source has 75 and at 0.75 mol/L it has 1.0. We left all points as they are.
- The name of the folder comes from the title of the record. In spite of its title the record holds no curve of force against distance that we could find.
- That the grains carry amidine groups is our reading of the letter "a" and the sign of the potential. The record does not say it.
