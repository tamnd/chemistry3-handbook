---
title: One run, many rates
---

**A lab on paper.** All numbers here are from real runs of an enzyme, which other people did and gave away for free [@frere2023]. You need a calculator or a spreadsheet, and about an hour.

## The question

One batch passes through many concentrations. So one run should give many rates, without a trial of any law. Is this true? And if you have a hundred rates from eighteen runs, do you know the law a hundred times?

::: lab lab:rfd-eighteen-runs (One run, many rates) {kind=data data=frere-enzyme}

An enzyme of a bacterium opens a ring in a yellow dye, and the dye turns red. A spectrophotometer followed the colour for a minute, in 18 runs with five amounts of the dye. The amount of enzyme was the same in all of them.

The table has the dye that is left in five of the runs, in µmol/L.

| Run | 0 s | 12 s | 24 s | 36 s | 48 s | 60 s |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 201 | 10.91 | 9.19 | 7.68 | 6.36 | 5.23 | 4.24 |
| 203 | 11.23 | 9.67 | 8.21 | 6.93 | 5.79 | 4.79 |
| 802 | 50.76 | 46.69 | 42.92 | 39.12 | 35.50 | 32.09 |
| 1001 | 62.47 | 57.79 | 53.23 | 48.84 | 44.59 | 40.52 |
| 1003 | 63.48 | 59.11 | 54.79 | 50.90 | 46.97 | 43.07 |

Volume P4 has the law of this enzyme from all 18 runs, with rounded constants:
$$ r = \frac{33\,[\mathrm{S}]}{31 + [\mathrm{S}]}, $$ {#eq:rfd-enzyme-law}
with $[\mathrm{S}]$ in µmol/L and $r$ in µmol/(L min).

**Your work.**

1. **Chords.** Take run 1003. For each step of 12 s compute the rate and the mean concentration. You get five points $(\,[\mathrm{S}], r)$ from one run.
2. **The same for run 201 and run 203.** These two had the same amount of dye, by the label.
3. **Measured over computed.** Divide each of your 15 rates by the rate of @eq:rfd-enzyme-law. Write the 15 ratios in three rows.
4. **Look.** How much do the ratios scatter within a row? How far are the rows apart?
5. **A short chord and a long one.** For run 201 compute one rate from 0 to 12 s and one from 0 to 48 s. Give both to the concentration of the *start*, and compare with the law. Then give them to the mean concentration. Which mistake is worse?
6. **A vessel.** The dye shall fall from 64 to 6.4 µmol/L with the same amount of enzyme. Compute $\tau$ for a stirred tank from the law. Did any of the runs reach this rate?

:::

## Compare

Do your own work first. These are our numbers.

::: figure fig:rfd-enzyme-data {fig=t6-02-enzyme-data width=1}
Run 1003 of the open file. Left: the dye that is left, with five chords of 12 seconds. Right: the five rates against the mean concentration, together with those of run 201 and the law. Data: [@frere2023].
:::

- **Chords.** Run 1003 gives 21.9, 21.6, 19.5, 19.6 and 19.5 µmol/(L min), at 61, 57, 53, 49 and 45 µmol/L.
- **Ratios.**

| Run | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1003 | 1.00 | 1.01 | 0.94 | 0.97 | 1.00 |
| 201 | 1.06 | 1.07 | 1.08 | 1.09 | 1.13 |
| 203 | 0.94 | 0.99 | 0.99 | 1.02 | 1.04 |

- **Look.** Run 201 lies above the law with *all* its points. The scatter within a row is a few percent, and the rows stand apart by as much or more.

::: figure fig:rfd-parity {fig=t6-02-parity width=1}
All 91 chords of 12 seconds from the 18 runs, measured against computed. On the diagonal both are equal, and the dashed lines are 10 percent away. The points of one run lie on one side. Data: [@frere2023].
:::

This is the lesson of @fig:rfd-parity. We made 91 rates from 18 runs. Within one run a rate scatters by 2 percent round the mean of its run. But the 18 runs scatter by 5 percent among each other. Something was a little different in each cell: the enzyme, the dye or the first second. All the points of the run carry it.

So you do not know the law 91 times. For the error between the runs you know it 18 times. A program that is given all 91 points as if they had nothing to do with each other prints an error that is too small.

::: example ex:rfd-ninety-one (Ninety-one points or eighteen)
Each run has its own error of 4.7 percent, and each chord has 2.0 percent on top. How well do 18 runs with 5 chords each know the height of the law?

*As if all were free.* One chord has $\sqrt{4.7^2 + 2.0^2} = 5.1$ percent. Divide by $\sqrt{90}$, and you get 0.5 percent.

*As it is.* The mean of one run has $\sqrt{4.7^2 + 2.0^2/5} = 4.8$ percent. Divide by $\sqrt{18}$, and you get 1.1 percent.

*Look back.* The honest error is twice as large. More chords from each run would not change it. More runs would.
:::

- **A short chord and a long one.** The table of the rates of run 201 is this, in µmol/(L min).

| Step | Rate | Law at the start | Law at the mean |
| --- | ---: | ---: | ---: |
| 0 to 12 s | 8.6 | 8.6 | 8.1 |
| 0 to 48 s | 7.1 | 8.6 | 6.8 |

The long chord is 17 percent below the law when it is given to the start. Given to the mean it is 4 percent above, and so is every other point of this run. Do not call a mean rate a first rate.

- **A vessel.** At 6.4 µmol/L the law gives 5.6 µmol/(L min), so $\tau = 57.6/5.65 = \qty{10.2}{min}$. A tube needs 3.9 min. The thick runs never came near this concentration, because they ended at 40. But the *thin* runs passed through it. So the rate that the tank needs was measured, and in five runs. Without them the tank would stand on a guess.

**What it does not show.** The enzyme was new in each run, and a tank would use it for hours. The runs last one minute, and they say nothing about its age.
