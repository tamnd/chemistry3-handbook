---
title: Ten jobs and what to compare
---

You have a part, and you ask which solid is the best one for it. Look for the job in the table. If it is there, somebody has already taken out the free size, and one number is left to compare. If it is not there, do it yourself. @sec:idx-write shows how.

| | Job | What is fixed | Aim | What is free | Compare |
| ---: | :------------------ | :------------------- | :-------------- | :---------------- | :---------------------------- |
| 1 | a rod is pulled and must not get much longer | length, stiffness | small mass | the solid, the cross-section | $E/\rho$, @eq:idx-m1 |
| 2 | a pole bends and must not bend much | length, stiffness, round | small mass | the solid, the thickness | $E^{1/2}/\rho$, @eq:idx-m2 |
| 3 | a plate or a shelf bends and must not bend much | length, width, stiffness | small mass | the solid, the thickness | $E^{1/3}/\rho$, @eq:idx-m3 |
| 4 | a pole carries a load and must not stay bent | length, load, round | small mass | the solid, the thickness | $\sigma_\mathrm{y}^{2/3}/\rho$, @eq:idx-m4 |
| 5 | the pole of job 2 | the same | small energy bill | the solid, the thickness | $E^{1/2}/(\rho H_\mathrm{m})$, @eq:las-energy-index |
| 6 | a handle keeps the heat of a pan from a hand | all sizes | a cool end | the solid | the *smallest* $\lambda_\mathrm{th}$, @eq:xpn-decay |
| 7 | a glass bears cold water after hot | nothing about the size | a large jump | the solid | $\sigma_\mathrm{m}(1-\nu)/(E\alpha_\mathrm{L})$, @eq:xpn-shock |
| 8 | a capacitor holds energy | the energy | a small volume | the solid, the layer | $\varepsilon_\mathrm{r}\mathcal{E}^2$ at the field that breaks, @eq:fie-energy |
| 9 | a magnet makes a field in an opening | the field and the opening | a small volume | the solid, length and cross-section | $(BH)_\mathrm{max}$, at most $B_\mathrm{r}^2/4\mu_0$, @eq:dom-limit |
| 10 | a leg turns a flow of heat into a voltage | the two temperatures | a large share | the solid, the shape | $zT = \alpha_\mathrm{S}^2\kappa T/\lambda_\mathrm{th}$, @eq:xpn-zt |

*Table: Ten jobs. The largest number wins, but for job 6, where the smallest does.*

See how the exponent changes with what is free. In job 1 a rod of twice the section is twice as stiff. In job 2 a pole of twice the section is four times as stiff, and in job 3 a plate of twice the thickness is eight times as stiff. The more the shape helps, the less the modulus counts, and the more it pays to be light (@fig:idx-guide).

## The first five jobs in numbers {#sec:m3-indices-numbers}

The units are those of the tables: GPa for the modulus, MPa for the strength, g/cm³ and MJ/kg. One number of this table by itself means nothing. Only the ratio of two numbers in one column tells you something: twice the number, half the mass, or half the bill.

| Solid | 1, $E/\rho$ | 2, $E^{1/2}/\rho$ | 3, $E^{1/3}/\rho$ | 4, $\sigma_\mathrm{y}^{2/3}/\rho$ | 5, $E^{1/2}/(\rho H_\mathrm{m})$ |
| :---------------- | -----: | -----: | -----: | -----: | -----: |
| steel 1025 | 25.4 | 1.80 | 0.74 | 5.0 | 0.090 |
| titanium alloy Ti-6Al-4V | 24.8 | 2.37 | 1.08 | 19.9 | 0.0034 |
| aluminium alloy 6061-T6 | 25.2 | 3.05 | 1.51 | 14.6 | 0.020 |
| magnesium alloy AZ31B-H24 | 25.3 | 3.78 | 2.01 | 19.3 | 0.014 |
| lodgepole pine, along the grain | 20.0 | 6.59 | 4.56 | 35.1 | 0.78 |
| carbon fibre in resin, along the fibre | 113 | 8.41 | 3.54 | 72.1 | 0.055 |

*Table: Computed from Tables B and I of @sec:m3-tables. For pine and carbon fibre the fourth column takes the stress at which they break, for they do not yield.*

The first column is a surprise that you may have met in Chapter 5: four metals, and one number. In the third column the pine beats even the carbon fibre. In the last one it wins by a factor of nine over steel, which comes second.

## When the number is not enough {#sec:m3-indices-warnings}

- **The solid must first pass the limits.** An index orders those that are allowed. A pole of pine wins job 5, and in a wet cellar it is still out.
- **A formula knows one way to fail.** A pole that is stiff enough can still stay bent, so check job 4 after job 2 (@sec:idx-tube). The pole of steel in Table B is such a case. A tube with a thin wall folds before either of them speaks.
- **A crack changes the question.** With a crack of known length the stress that a part bears goes with $K_\mathrm{Ic}$ and no longer with the strength @eq:tou-k.
- **Differences below about ten percent are no differences.** In the class of Chapter 4 two bars of one copper gave 88 and 78 GPa (Table A).
- **Two aims need a price.** How many coins may one gram cost? @sec:idx-price shows how to go on when nobody can tell.
