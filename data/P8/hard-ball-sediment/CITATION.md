# Citation

Luis G. MacDowell and Eva G. Noya, *Data files for "Sedimentation equilibrium and gravity dependent stiffness coefficients of colloidal hard-spheres"*, Zenodo, published on 20 October 2026, <https://zenodo.org/records/23502013>, read on 2026-12-28. The book reference is `macdowellnoya2026`. The paper to the data is <https://arxiv.org/abs/2607.06510>, `macdowellnoya2026a`.

The numbers come from the three files `rho_g_0.5.agr`, `rho_g_1.0.agr` and `rho_g_2.0.agr` of the archive `data_hs_in_gravity.tar.gz`.

## What it holds

A simulation, and no experiment. Equal hard balls lie in a tall box under their own weight and shake with the warmth of the room. `extract/profiles.csv` says how many balls there are at each height.

| Column | Meaning |
| --- | --- |
| `gravity` | the weight of one ball times its diameter, divided by $k_\mathrm{B}T$: 0.5, 1.0 or 2.0. One divided by it is the gravitational length in ball diameters |
| `method` | `MC` for the Monte Carlo runs with truly hard balls, `MD` for molecular dynamics with balls that are nearly hard |
| `height` | the height over the floor in ball diameters, in steps of 0.1 |
| `number_density` | balls in a cube with the side of one ball diameter, averaged over the slice |

In the source, set 0 of each file is the Monte Carlo run and set 1 the other one.

## Uncertainty

- The files give no uncertainty. The difference between the two methods is the best sign of it. The paper calls the two alike on the scale of its plot.
- The two lowest layers of balls are held fast in the simulation, and a plate closes the box at the top. With the gravity 0.5 the plate lies near the thin end of the crowd, so that this end is a little too steep or too full. Use 1.0 and 2.0 for a length from the thin top.
- At the top the counts are small. Below a density of about 0.002 they jump.
- The slope of the thin top depends on the part that one takes. Between the densities 0.002 and 0.05 the length is 0.92 (MC) and 1.01 (MD) for the gravity 1.0, and 0.54 and 0.57 for the gravity 2.0. The simple law says 1 and 0.5.
