---
title: What ice keeps at zero kelvin
---

**A lab on paper.** In @sec:why-ice-keeps a sum was short by \qty{3.37}{J/(mol K)}, and you had to believe our sum. Here you make it yourself, from 29 numbers. A calculator is enough for the wide strips. For the narrow ones a spreadsheet saves you half an hour.

## Guess first {#sec:why-guess-the-heat}

You warm one mole of ice from 0 K to its melting point. The way has three legs: 0 to 100 K, 100 to 200 K, and 200 to 273 K. Which leg takes the most heat? And on which leg does the entropy grow the most? Write down two answers.

::: lab lab:why-ice-entropy (The entropy of ice as a sum) {kind=data data=iapws-ice-water}

**The numbers.** This is the molar heat capacity of ice at normal pressure, with $T$ in K and $C_{p,\mathrm{m}}$ in J/(mol K).

| $T$ | $C_{p,\mathrm{m}}$ | $T$ | $C_{p,\mathrm{m}}$ | $T$ | $C_{p,\mathrm{m}}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0.00 | 100 | 15.75 | 200 | 28.25 |
| 10 | 0.27 | 110 | 17.10 | 210 | 29.52 |
| 20 | 2.01 | 120 | 18.40 | 220 | 30.81 |
| 30 | 4.16 | 130 | 19.65 | 230 | 32.10 |
| 40 | 6.09 | 140 | 20.88 | 240 | 33.40 |
| 50 | 7.88 | 150 | 22.09 | 250 | 34.71 |
| 60 | 9.59 | 160 | 23.30 | 260 | 36.03 |
| 70 | 11.24 | 170 | 24.52 | 270 | 37.35 |
| 80 | 12.82 | 180 | 25.75 | 273.15 | 37.77 |
| 90 | 14.32 | 190 | 27.00 |   |   |

They come from a formula [@iapws2009] that was fitted to the measurements of several laboratories. A program computed them, and the same program gives the test values that the release prints. You will find no scatter in them, because a formula has none. That does not make them exact: each value can be wrong by about 2 percent.

**Your work.**

1. **The heights.** Divide each $C_{p,\mathrm{m}}$ by its $T$. At 200 K that is $28.25/200 = 0.1413$. For 0 K write 0: near zero $C_{p,\mathrm{m}}$ falls as $T^3$, so the quotient falls as $T^2$.
2. **Wide strips.** Use only the rows 0, 50, 100, 150, 200, 250 and 273.15 K. The area of a strip with a sloping top is its width times the mean of its two heights. From 200 to 250 K it is $50 \times (0.1413 + 0.1388)/2 = 7.00$. Add up the six strips.
3. **Narrow strips.** Do it again with all 29 rows. The last strip is only 3.15 K wide.
4. **The three legs.** Split your narrow sum at 100 K and at 200 K. Then add up the heat in the same way, with $C_{p,\mathrm{m}}$ in place of $C_{p,\mathrm{m}}/T$. Look at your two guesses.
5. **Up to water at 25 °C.** Add \qty{21.99}{J/(mol K)} for the melting and \qty{6.59}{J/(mol K)} for the warming of the water (@ex:why-water-from-below). How much is missing from \qty{69.90}{J/(mol K)}, the value from above?
6. **Blame the instruments.** Suppose that one measured number is wrong and that this closes the gap. By how many percent must all the heat capacities of ice be wrong? Or the heat of melting? Or the pressure of the vapour in @ex:why-water-from-above?
7. **Blame the ice.** Suppose that each molecule has $w$ ways at 0 K, so that a mole keeps $R \ln w$. Which $w$ closes the gap?

:::

Stop here until your page is full.

## Compare {#sec:why-lab-compare}

**The strips.** Six wide strips give \qty{36.86}{J/(mol K)}, and the 28 narrow ones give \qty{37.95}{J/(mol K)}. @fig:why-wide-strips shows where the wide ones lose. Nearly all of the loss is in the first strip, where the curve bends and a straight top runs below it. Did you get about 38.9? Then your last strip was 10 K wide. A sum near 5380 is the heat in J/mol: the division by $T$ is missing.

::: figure fig:why-wide-strips {fig=p2-04-wide-strips width=1}
The area under $C_{p,\mathrm{m}}/T$ of ice, cut into six strips and into 28. The straight top of the first wide strip misses the dark piece. The narrow strips miss almost nothing.
:::

How narrow must a strip be? Steps of 20 K give about 38.0, so from there to 10 K the sum moves by less than 0.1. That is small beside 3.37. The first ten kelvin are the weakest place of the table. A straight top gives 0.135 there, and the law $T^3$ gives 0.09. This cannot close the gap either.

**The three legs.** @fig:why-shares-of-heat has the answer to your guesses. The coldest leg takes 14 percent of the heat and brings 34 percent of the entropy. @sec:why-cold-counts-more said that heat counts more in the cold, and here you see how much: a joule at 50 K adds five times the entropy of a joule at 250 K.

::: figure fig:why-shares-of-heat {fig=p2-04-shares-of-heat width=1}
One mole of ice on its way from 0 K to 273.15 K. Upper bar: the heat of each leg, 5.38 kJ in all. Lower bar: the entropy of each leg, 37.95 J/K in all.
:::

**The instruments.** From below you have 66.53, and 3.37 is missing. All the heat capacities would have to be 9 percent higher, and their uncertainty is 2 percent. Or the heat of melting would have to be 15 percent higher. Or the vapour would need a pressure of 4.75 kPa in place of 3.17, half as much again. Each of these errors is far too large for a careful laboratory.

**The ice.** From $R \ln w = \qty{3.37}{J/(mol K)}$ you get $w = 1.50$. @fig:why-ways-in-ice puts it beside other counts.

::: figure fig:why-ways-in-ice {fig=p2-04-ways-in-ice width=1}
What a mole of ice would keep if each molecule had $w$ ways at 0 K. The band is the gap that you found, with an uncertainty of 0.2 J/(mol K) to each side. Only $w = 3/2$ lies in it.
:::

If each molecule could choose between two positions, $w$ would be 2, and the band excludes that. All six patterns of @fig:why-residual-entropy would give 14.9, far outside the picture. The neighbours share their lines, and only 3/2 is left for each molecule. One and a half ways sounds odd. But the count belongs to the crystal and not to one molecule. A crystal of 100 molecules has $(3/2)^{100}$ ways, which is about $4\times10^{17}$ patterns.

## What this sum cannot tell you {#sec:why-lab-limits}

A smooth column of numbers hides its history. The release says that the measured values between 60 K and 100 K scatter more than the laboratories had expected. The tallest strips of your table are in this range, so a new experiment should begin there. The formula also knew a table value for the entropy of water when it was fitted, as @sec:why-ice-keeps says. For a clean test you want the readings of one laboratory. The table of 1936 is in a paper that is not open, and we have not seen it.

And the band is wide. The simple count gives 3.37 and the better one 3.41, and both are inside. This experiment can tell 3/2 from 2. It cannot tell 1.500 from 1.507.
