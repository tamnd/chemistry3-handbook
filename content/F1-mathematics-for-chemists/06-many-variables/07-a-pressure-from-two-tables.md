---
title: A pressure from two tables
---

**A lab on paper.** You need this page, a calculator and forty minutes. No bottle is filled and nothing is warmed. In @sec:var-bottle-test we said that ten small steps bring you from 25 to 35 °C and give 68 bar. Now you go on to 65 °C by yourself, and you will find out where the method loses its way and why.

## Guess first {#sec:var-lab-guess}

The full bottle has 1 bar at 25 °C and 70 bar at 35 °C. What does it have at 65 °C? Write down a number. Then write down whether you expect your later computation to come out too high or too low.

::: lab lab:var-water (Predict the pressure in a closed volume of water) {kind=data data=nist-water}

**The numbers.** The first table has the density of water at 1 bar, warmed in the open. The second has the density at 25 °C under pressure. In no line is the volume held.

| $t$ (°C) | density (kg/m³) | $t$ (°C) | density (kg/m³) | $t$ (°C) | density (kg/m³) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 25 | 997.047 | 40 | 992.216 | 55 | 985.693 |
| 30 | 995.649 | 45 | 990.212 | 60 | 983.195 |
| 35 | 994.033 | 50 | 988.035 | 65 | 980.550 |

| $p$ (bar) | density (kg/m³) | $p$ (bar) | density (kg/m³) |
| ---: | ---: | ---: | ---: |
| 1 | 997.0470 | 91 | 1001.069 |
| 11 | 997.4977 | 101 | 1001.511 |

These are not readings. The page of NIST computes them from an equation that was fitted to the measurements of many laboratories [@nistfluid2026].

**Your work.**

1. **The compressibility.** Take the first two lines of the second table. By which share does the density grow for each bar? Divide by the mean of the two densities. This is $\kappa_T$.
2. **The shares.** Go down the first table. For each step of 5 K, divide the fall of the density by the mean of the two densities. You get eight shares. Each one is $\alpha_V\,\Delta T$ for its step.
3. **The pressures.** Divide each share by $\kappa_T$. This is the rise of the pressure in the step. Add them up from 1 bar, and write down the pressure at 30, 35, and so on up to 65 °C.
4. **A test inside.** At 35 °C you should have 68 bar. If not, look for the slip before you go on.
5. **The second compressibility.** Work out $\kappa_T$ from the last two lines of the second table too. It belongs to 96 bar, the middle of its step, and the first one belongs to 6 bar. How much does it fall for each bar?
6. **Once more.** Your pressures run from 1 bar to about 370, so the mean is near 190 bar. Go on with the straight line of step 5 to 190 bar. Divide the sum of your eight shares by this new $\kappa_T$, and add 1 bar.
7. **The map.** Draw a map with the temperature across and the pressure upwards. Mark the places of all the numbers that you used. Then draw the way of the bottle. How far is its end from your nearest number?

:::

Stop here until your page is full.

## Compare {#sec:var-lab-compare}

**Step by step.** The first two lines give $\kappa_T = \qty{4.52e-5}{bar^{-1}}$. The table has your shares and your sums beside the pressures that NIST gives for a closed volume. They are for water that is held at 997.048 kg/m³.

| $t$ (°C) | share of the step ($10^{-3}$) | your sum (bar) | closed volume (bar) |
| ---: | ---: | ---: | ---: |
| 30 | 1.40 | 32 | 32 |
| 35 | 1.62 | 68 | 70 |
| 40 | 1.83 | 108 | 112 |
| 45 | 2.02 | 153 | 160 |
| 50 | 2.20 | 202 | 212 |
| 55 | 2.37 | 254 | 269 |
| 60 | 2.54 | 311 | 330 |
| 65 | 2.69 | 370 | 394 |

This is not bad for two tables that know nothing of a closed bottle. At 65 °C you miss 24 bar of 394, or 6 percent. The straight line of @fig:var-isochore missed 165. But the error has a system. It is always on the same side, and it grows. Such an error is not scatter. It tells you that something in the sum is not as you took it.

**The suspect.** You took one $\kappa_T$ for the whole way, that of water at 6 bar. The second table says that it does not stay the same. At 96 bar it is $\qty{4.41e-5}{bar^{-1}}$. Water that is already pressed gives way less, as a mattress does. @fig:var-kappa-from-table has all ten steps of the full table. They fall on a straight line, by \qty{0.012e-5}{bar^{-1}} for each 10 bar.

::: figure fig:var-kappa-from-table {fig=f1-06-kappa-from-table width=0.8}
The compressibility of water at 25 °C. Beyond 101 bar we have no reading here, and the dashed line is a guess that the fall goes on evenly.
:::

At 190 bar the line gives $\qty{4.30e-5}{bar^{-1}}$. The eight shares add up to 0.01668, so the pressure at 65 °C is
$$ \qty{1}{bar} + \frac{\qty{0.01668}{}}{\qty{4.30e-5}{bar^{-1}}} = \qty{389}{bar}. $$
Now 5 bar are missing and not 24. If you make the correction in each step, you get the upper curve in @fig:var-prediction.

::: figure fig:var-prediction {fig=f1-06-prediction width=0.8}
How far the two predictions lie below the table. With one compressibility the gap grows to 24 bar. With one that falls with the pressure it stays at about 6 bar or less.
:::

**What is still missing.** Look at your map, and compare it with @fig:var-lab-map. All your numbers lie on two edges. The first table knows warm water, but only at 1 bar. The second knows pressed water, but only at 25 °C. The bottle leaves both edges at once and goes across the middle, where the water is warm *and* pressed. There $\kappa_T$ has a value for its own temperature and $\alpha_V$ one for its own pressure. You have neither, so the last few bar cannot come from these two tables.

::: figure fig:var-lab-map {fig=f1-06-lab-map width=0.8}
The places of the readings and the way of the bottle. Violet: the pressure is held. Green: the temperature is held. Red-brown: the volume is held.
:::

This is the whole chapter on one map. The two edges are two slopes, each with something held. The total change joins them, and it gives a third slope that nobody measured. It is exact for a small step from the corner. For a long way you have to take the slopes along with you.

## If you want more {#sec:var-lab-more}

Suppose that the bottle is filled to the last drop at 1 °C and closed. The density of water at 1 atm is 999.9018 kg/m³ at 1 °C and 999.9749 at 4 °C, and 999.9018 comes back a little above 7 °C [@nistfluid2026]. What happens inside while the water warms from 1 to 4 °C? And when does the pressure begin to rise? (First ask whether the water needs more room or less.)
