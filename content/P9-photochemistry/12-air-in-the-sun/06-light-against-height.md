---
title: Light against Height
---

**Not yet tested by a person.** We planned this lab on paper and did its sums with a program. No class has done it.

::: lab lab:chp-light-against-height (Light against height) {kind=data data=E2/ozone-light materials=none}

*The question.* Rockets and balloons counted the ozone in the air floor by floor. Can you tell from their table where light of 280 nm stops, and where light of 300 nm does?

*Before you start.* Most of the ozone lies between 15 and 30 km. Write down two heights: my guess for 280 nm is ______ km, and for 300 nm it is ______ km.

*The table.* It has the ozone of a mean day [@noaa1976], added up in layers of 5 km. The three shadows are in the line below it [@wmo1985].

| Layer in km | Ozone molecules in the layer, for each cm² | All above its lower edge | $\sigma N$ for 280 nm | $\sigma N$ for 300 nm |
| :--- | ---: | ---: | ---: | ---: |
| above 45 | $0.09\times 10^{18}$ | $0.09\times 10^{18}$ | 0.36 | 0.04 |
| 40 to 45 | $0.19\times 10^{18}$ | $0.28\times 10^{18}$ | | |
| 35 to 40 | $0.49\times 10^{18}$ | | | |
| 30 to 35 | $0.97\times 10^{18}$ | | | |
| 25 to 30 | $1.72\times 10^{18}$ | | | |
| 20 to 25 | $2.34\times 10^{18}$ | | | |
| 15 to 20 | $1.86\times 10^{18}$ | | | |
| 10 to 15 | $1.00\times 10^{18}$ | | | |
| 5 to 10 | $0.36\times 10^{18}$ | | | |
| 0 to 5 | $0.32\times 10^{18}$ | | | |

: One ozone molecule has the shadow $3.92\times 10^{-18}$ cm² for 280 nm, $3.80\times 10^{-19}$ for 300 nm and $2.49\times 10^{-20}$ for 320 nm.

*What you do.*

1. Fill the third column from the top: add each layer to all that lies above it.
2. Multiply by the shadow for 280 nm. Go on until the number is above 10, and then stop.
3. Multiply by the shadow for 300 nm, down to the ground.
4. Mark in both columns where the number passes 1. This is the floor. Between two edges, guess the height by a straight line.
5. Take a sheet of squared paper. Height goes up, and the share $\mathrm{e}^{-\sigma N}$ goes to the right, from 0 to 1. Draw the two curves.

*Questions.*

- *(a)* Where are the two floors? How far were your guesses off?
- *(b)* In which layer is most of the light of 300 nm taken? Is it the layer with the most ozone?
- *(c)* Which share of 300 nm is left at the ground? And of 320 nm?
- *(d)* On another day there are 30 percent less ozone molecules in the layers from 10 to 20 km, and nothing changes above. Does the floor of 300 nm move? Does the light at the ground change?

*What we found with a program.* *(a)* The number passes 1 at 41 km for 280 nm and at 27 km for 300 nm. *(b)* From one edge to the next the share of 300 nm falls from 0.75 to 0.52 between 35 and 30 km, and from 0.52 to 0.27 between 30 and 25 km. So the layer from 25 to 30 km takes the most, 25 of 100 photons. The one from 20 to 25 km has more ozone and takes only 16, since fewer arrive there. *(c)* At the ground 2.9 percent of 300 nm and 79 percent of 320 nm are left. *(d)* The floor stays, because it is above the change. The light at the ground does change: there are $0.86\times 10^{18}$ molecules fewer, and $\mathrm{e}^{0.33} = 1.39$. So there are 39 percent more photons of 300 nm at the ground.

*Change one thing.* Take a shadow of your own, half as large as the one of 300 nm. Guess first how many kilometres the floor moves down.

*What it does not show.* The table is a mean of many days at middle latitudes. The ozone was measured, but the light was not: you compute it with the law. Light that air and dust throw aside is left out.
:::
