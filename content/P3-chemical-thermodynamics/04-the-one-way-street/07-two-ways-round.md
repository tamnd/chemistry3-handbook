---
title: Two Ways Round
---

**A lab on paper.** In @ex:one-steam-two-paths you had to believe our sums. Here you do them, with the steam table of NIST and a calculator. A spreadsheet saves half an hour.

## Guess first

One mole of steam goes from 140 °C and 1 bar to 200 °C and 2 bar. On path A it gets warm first and is pressed then. On path B it is pressed first. On which path does it give away more heat? Write down a guess and a reason.

::: lab lab:one-two-ways-round (Two ways round the steam table) {kind=data data=steam-paths}

**The numbers.** $H$ is the enthalpy and $U$ the energy of one mole of steam, $V$ its volume [@nistfluid2026].

| $t$, °C | $H$ at 1 bar, kJ | $H$ at 2 bar, kJ |
| -----: | ------: | ------: |
| 140 | 49.663 | 49.512 |
| 160 | 50.378 | 50.256 |
| 180 | 51.090 | 50.990 |
| 200 | 51.802 | 51.717 |

| $p$, bar | $V$ at 140 °C, L | $V$ at 200 °C, L |
| -----: | ------: | ------: |
| 1.0 | 34.032 | 39.137 |
| 1.2 | 28.305 | 32.580 |
| 1.4 | 24.214 | 27.896 |
| 1.6 | 21.146 | 24.383 |
| 1.8 | 18.759 | 21.651 |
| 2.0 | 16.849 | 19.465 |

At 140 °C the energy $U$ falls from 46.260 to 46.142 kJ while the pressure goes from 1 to 2 bar. At 200 °C it falls from 47.888 to 47.824 kJ.

**Your work.**

1. **The warm legs.** At constant pressure the heat is the change of $H$. Take three steps of 20 K at 1 bar. Divide the heat of each by its middle temperature in kelvin, and add. Do the same at 2 bar.
2. **The pressed legs.** Add up the strips under the curve of $p$ against $V$: the mean of two pressures times the change of the volume. 1 bar times 1 L is 100 J. This is the work, and it goes into the steam.
3. **Their heat.** $q = \Delta U - w$. Divide it by the temperature of the leg.
4. **The two paths.** Add up the heat of path A and of path B. Then add up the entropies.
5. **One leg in one step.** Do the warm leg at 1 bar in one step of 60 K, divided by 443.15 K. How much does the entropy change?
6. **Coarser strips.** Do the pressed leg at 200 °C in one strip, from 1 to 2 bar. What happens to the two sums of path A?

:::

Stop here until your page is full. @fig:one-lab-steam-table has places for all numbers.

::: figure fig:one-lab-steam-table {fig=p3-04-lab-steam-table width=1}
A page for your numbers. The two entries in the lower right corner should be the same.
:::

## Compare

**The warm legs.** At 1 bar 715, 712 and 712 J give 4.834 J/K. At 2 bar 744, 734 and 727 J give 4.984 J/K.

**The pressed legs.** With the five strips the work is 2391 J at 140 °C and 2737 J at 200 °C. The heats are −2509 J and −2801 J, and the entropies −6.07 and −5.92 J/K.

**The paths.** Path A has $2139 - 2801 = \qty{-662}{J}$ and path B $2205 - 2509 = \qty{-304}{J}$. Path A gives away more than twice as much heat. The entropies are $4.83 - 5.92 = \qty{-1.09}{J/K}$ and $4.98 - 6.07 = \qty{-1.09}{J/K}$.

The table itself prints an entropy, 136.33 J/(mol K) at the start and 135.26 at the end. The difference is −1.07. Your two sums agree with each other better than with the table. Why? The curve of $p$ against $V$ bends like a bowl, so the straight top of each strip lies above it, and the work comes out too large, by about 7 J on each path. The ten strips of @ex:one-steam-two-paths repair most of it. When two results agree, they can still have the same error.

**The large steps.** The warm leg in one step gives 4.827 in place of 4.834, so the steps in $T$ hardly matter. The pressed leg in one strip gives a work of 2951 J in place of 2737, and path A ends at −1.54 J/K. Here the width of the strips decides.

## What this table cannot tell you {#sec:one-lab-limits}

The table is not a list of readings. It comes from one equation, and the people who fitted it built the second law into it. So you did not test the law with fresh measurements. You tested something else: that heats and volumes, two things that look unrelated, are tied together, and that $q/T$ is the tie. For the real test look at where the equation comes from. Volumes were measured with a pressure gauge and heats with a heater, in many laboratories, and *one* function fits them all.
