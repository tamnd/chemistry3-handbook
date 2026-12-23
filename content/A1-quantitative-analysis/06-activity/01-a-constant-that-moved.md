---
title: A Constant That Moved
---

A constant that moves is a strange thing. In this section we look at how far it moves, in numbers from other people's laboratories. We do not explain it yet.

## Three rows for one acid {#sec:act-three-rows}

Citric acid gives three protons, one after the other. A large collection of constants, now kept by IUPAC, has many entries for it, and each entry says in which solution somebody measured [@iupac2026]. Here are three of them.

| Salt in the solution | $\mathrm{p}K_1$ | $\mathrm{p}K_2$ | $\mathrm{p}K_3$ |
| --- | --- | --- | --- |
| none (computed for a solution with no ions at all) | 3.13 | 4.76 | 6.40 |
| 0.1 mol/L | 2.87 | 4.35 | 5.68 |
| 1.0 mol/L | 2.63 | 4.11 | 5.34 |

The acid is the same in each row. The third constant falls by one whole unit from the first row to the last, so the last proton leaves ten times more easily when much salt is there. Look at the columns, too. The first constant moves by 0.26 at 0.1 mol/L, the second by 0.41 and the third by 0.72. The more charge is on the ion that stays behind, the farther the constant moves (@fig:act-three-salts).

::: figure fig:act-three-salts {fig=a1-06-three-salts-three-constants width=0.98}
The three constants of citric acid in three solutions. The lines only join points that belong together. Data: [@iupac2026].
:::

These numbers come from different people, with different salts, and one of the rows is for 20 °C. So do not trust the last digit of the differences. But no difference between laboratories makes a constant ten times larger.

## The points of 1955 {#sec:act-half-way}

The second trace is the curve from Chapter 5. Vincent Bower and Roger Bates at the National Bureau of Standards mixed 50 mL of potassium hydrogen phthalate, 0.1 mol/L, with sodium hydroxide of the same strength. They filled up to 100 mL and measured the pH with a hydrogen electrode [@bower1955]. At 25.0 mL half of the acid form is used up. You expect the $\mathrm{p}K_\mathrm{a}$ of the table, 5.41, and they found 5.08 (@fig:act-half-way).

::: figure fig:act-half-way {fig=a1-06-half-way-points width=0.98}
Dots: the measured pH of phthalate with sodium hydroxide, from the table of 1955. Line: the curve that you get with the constants of the table. The whole curve lies too low, and not only one point. Data: [@bower1955].
:::

The authors say that their pH values are good to 0.02. The gap at half way is 0.33. And it is there along the whole curve, always to the same side. When a mistake always has the same sign, look for a cause and not for a bad day.

The flask had no table salt in it. But it had potassium ions, sodium ions and phthalate ions, some with two charges. A buffer brings its own crowd.

## What moves and what does not {#sec:act-what-moves}

Must we now give up the law of the equilibrium constant? No. We must look at what we put into it. In the volumes before this one we wrote
$$ K' = \frac{[\ce{H3O+}]\,[\ce{A-}]}{[\ce{HA}]} $$
with concentrations: we counted the ions in a litre. This quotient moves with the salt. We mark it with a dash, $K'$, and call it the constant *in this solution*. It is a useful number, and Chapter 7 will have a table full of such numbers for 0.1 mol/L of salt. But it is a constant only as long as nobody changes the salt.

Now suppose that an ion in a crowd counts for less than one. Perhaps 100 crowded ions do in a reaction what 78 lonely ones would do. The number of lonely ions that would do the same is called the *activity*, and a proper definition of it comes in P3, Chapter 10. If we put these smaller numbers into the quotient in the place of the concentrations, one number $K$ stays the same in each salt (@fig:act-what-moves). This is what experiments have shown again and again, and it is the reason why a table can have a row "no ions at all". Nobody has measured in water without ions. The first row of the table is what you get when you correct for the crowd.

::: figure fig:act-what-moves {fig=a1-06-what-moves width=1}
The last proton of citric acid at three salt contents. The constant of the concentrations moves, and the ion with its three charges counts for less and less. The constant of the activities stays.
:::

So there are two ways to work with an equilibrium in a salty solution. You can look for a table that was made for your salt. Or you take the table for no ions, and correct it yourself. For the second way you need a number for "how crowded" and a rule for "how much less". These are the next two sections.

::: check chk:act-which-way
1. The constant $\mathrm{p}K_3$ of citric acid falls when salt is added. At pH 5.7, does the share of the last form, $\mathrm{Cit^{3-}}$, grow or fall? @fig:act-check-which-way has two possible pictures. Which one is right?
2. In @fig:act-half-way the gap is 0.19 at the first dot and 0.35 at the last one. What comes into the flask from the first dot to the last? List the ions.
3. A pH meter reads the activity of the hydronium ion. A friend computes $[\ce{H3O+}] = 10^{-5.08}$ mol/L from it. Is the true concentration larger or smaller?
:::

::: figure fig:act-check-which-way {fig=a1-06-check-which-way width=1}
For question 1. The share of the last form of citric acid against the pH. Solid: without salt. Dashed: with much salt. In one of the two pictures the dashed curve is on the wrong side.
:::
