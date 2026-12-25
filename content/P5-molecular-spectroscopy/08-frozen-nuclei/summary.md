---
title: Summary
---

Look at @fig:fcp-summary-map and cover the words on the arrows. Which arrow needs a wall? Which one needs a sum?

::: figure fig:fcp-summary-map {fig=p5-08-summary-map width=1}
From slow nuclei to a row of bands, and from the row to a bond and to a hill.
:::

- *Straight up.* The electron jumps, and the nuclei keep their places and their speeds. The arrow goes straight up and lands on the wall of the new valley (@mod:fcp-straight-up).
- *The weights.* The area of a band goes with the square of the overlap of two clouds of the bond (@law:fcp-overlap).
- *The sum.* The weights of a row add up to one. A shift of the valley shares the strength out in another way and does not change it (@eq:fcp-sum).
- *The mean.* For two equal springs one number is enough, the mean number of steps. It is the square of the shift, measured in twice the width of the cloud (@eq:fcp-mean).
- *The electron's work.* One strong band says that the electron did little for the bond. A long row says that it did much (@fig:fcp-bonding-or-not).
- *Two rows.* Bands that start one step higher come from hot molecules. Two bands with the same end give the first step of the lower valley (@ex:fcp-hot-row).
- *The end.* The steps shrink to nothing, and the area under them is an energy. Take away what the excited atom keeps, and you have the bond (@law:fcp-end-of-the-ladder).
- *The hill.* In a liquid the comb melts. The area, the place and the width stay, and the width still tells the shift (@eq:fcp-wall).

## The formulas and their limits

| Formula | Number | It holds when |
| -------------------------------------- | ------------ | ------------------------------ |
| $\mu_{v'v''} \approx \mu\,\langle v'\vert v''\rangle$ | @eq:fcp-split | the strength of the jump changes little over one cloud |
| $\sum_{v'} \lvert\langle v'\vert v''\rangle\rvert^2 = 1$ | @eq:fcp-sum | always, with the states above the end |
| $\bar v = (\Delta R/2\sigma)^2$ | @eq:fcp-mean | two equal springs |
| $P_v = \mathrm{e}^{-\bar v}\,\bar v^{\,v}/v!$ | @eq:fcp-poisson | two equal springs, cold molecules |
| $\sigma_{\tilde\nu} = g\,\sigma$ | @eq:fcp-wall | the wall is straight over the width of the cloud |

Two numbers are worth knowing by heart. A wave of green light needs about 2 femtoseconds. The swing of a bond needs 8 at least, and for heavy atoms more than 100.

## What goes wrong

| What one says | What is right |
| ------------------------------ | ------------------------------------------ |
| "The arrow goes from floor to floor." | It goes straight up (@sec:fcp-floor-to-floor). |
| "The molecule waits until the bond is right." | The swing comes after the jump (@sec:fcp-no-waiting). |
| "Each band is another electron." | One electron makes the whole row (@sec:fcp-one-electron). |
| "The top of the hill is the length of the arrow." | It is near it, and it is a guess (@pit:fcp-arrow-is-a-guess). |
| "The end of the row is the energy of the bond." | One atom may keep a part (@sec:fcp-two-atoms). |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $v'$, $v''$ | shaking steps in the upper and in the lower state | @sec:fcp-lands |
| $\chi_v(R)$ | the function of the bond; its square is the cloud | @sec:fcp-two-clouds |
| $\langle v'\vert v''\rangle$ | overlap of two such functions | @eq:fcp-split |
| $\Delta R$, $\sigma$ | shift of the valley, width of the lowest cloud, pm | @eq:fcp-mean |
| $\bar v$ | mean number of steps; many books write $S$ | @eq:fcp-mean |
| $P_v$ | weight of the band to $v$ | @eq:fcp-poisson |
| $D_0$ | energy of the bond from the lowest level, cm⁻¹ | @ex:fcp-bond-of-iodine |
| $g$ | slope of the wall, cm⁻¹/pm | @eq:fcp-wall |

## Five questions for tomorrow

1. Why does the arrow go straight up?
2. A row has five bands of about the same strength. What happened to the bond?
3. One spectrum tells the steps of two valleys. How?
4. How do you find the energy of a bond without breaking one?
5. Why has a solution no comb, and what is still in the hill?
