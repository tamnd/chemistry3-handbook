---
title: Three Salts, One Acid
---

## The question {#sec:act-citric-question}

In @sec:act-three-rows you saw three rows for citric acid. Can you compute the second and the third row from the first? This lab needs a pencil and a calculator. It is a test of the rule of Davies on something that it has never seen: an acid with up to three charges.

Say first where you expect it to fail: at 0.1 mol/L or at 1.0 mol/L? For the first proton or for the third?

::: lab lab:act-three-salts-one-acid (Three salts, one acid) {kind=activity materials=none}

The rows at 0.1 and 1.0 mol/L count the hydronium ion as a concentration [@iupac2026]. So all three ions of each step need a $\gamma$.

1. Write the three steps: $\mathrm{H_3Cit} \to \mathrm{H_2Cit^-} \to \mathrm{HCit^{2-}} \to \mathrm{Cit^{3-}}$. Under each form write its charge squared: 0, 1, 4, 9.
2. For each step compute: the square of the new form, plus 1 for the hydronium ion, minus the square of the old form. You get three small whole numbers.
3. Compute one step $s$ of @eq:act-half-way for 0.1 and for 1.0 mol/L: $s = 0.509\,(\sqrt I/(1+\sqrt I) - 0.30\,I)$.
4. Subtract the number of steps times $s$ from 3.13, 4.76 and 6.40. Fill in the table.
5. Draw your six numbers as crosses beside the six numbers from the table. Join nothing.

| | $\mathrm{p}K_1'$ | $\mathrm{p}K_2'$ | $\mathrm{p}K_3'$ |
| --- | --- | --- | --- |
| number of steps | | | |
| 0.1 mol/L, your sum | | | |
| 0.1 mol/L, table | 2.87 | 4.35 | 5.68 |
| 1.0 mol/L, your sum | | | |
| 1.0 mol/L, table | 2.63 | 4.11 | 5.34 |

:::

## Compare {#sec:act-citric-compare}

The steps are 2, 4 and 6. At 0.1 mol/L one step is 0.107, and you get 2.92, 4.33 and 5.76. The table has 2.87, 4.35 and 5.68. The differences are 0.05, 0.02 and 0.08. For numbers from different laboratories, one row at 20 °C, this is a good result.

At 1.0 mol/L one step is 0.102, so nearly the same, because the rule has turned round in between. You get 2.93, 4.35 and 5.79, and the table has 2.63, 4.11 and 5.34. Now the differences are 0.3, 0.2 and 0.45, always to the same side (@fig:act-lab-citric).

::: figure fig:act-lab-citric {fig=a1-06-data-lab-citric width=0.98}
Dots: the constants of citric acid from the table. Lines: the rule of Davies from zero to 1.5 mol/L. Data: [@iupac2026].
:::

The rule of Davies says that the constants go back up beyond 0.4 mol/L. The measurements say that they go on falling, at least to 1.0 mol/L. The place of the turn came from the number 0.30, and this number was chosen for other salts. An error of 0.45 is a factor of 2.8 in a constant. If you compute the last form of citrate in a salty sauce with it, you are wrong by a factor of two or three, and no digit of your calculator says so.

What can you *not* learn from this lab? You cannot say which part of the 0.05 at the first proton is the fault of the rule. The table itself has a second set of constants at 0.1 mol/L, with 2.96, 4.38 and 5.68. The two sets differ from each other by as much as the rule from one of them.

## Change one thing {#sec:act-citric-change}

Phthalic acid has 2.95 and 5.41 without salt, at 25 °C [@iupac2026]. At 0.1 mol/L it has 2.76 and 4.92, and at 1.0 mol/L 2.63 and 4.73, again at 25 °C. Do the same with it. How many steps has each proton? For control: at 0.1 mol/L you should get 2.74 and 4.98, and at 1.0 mol/L 2.75 and 5.00.

Compare the 4.92 with the 5.08 of 1955. One is a constant with a concentration of hydronium, the other one a pH at half way. How much of the difference does one step explain? For control: 0.11 of the 0.16.

## Why there is no lab for your kitchen {#sec:act-no-home-lab}

You may ask why we do not let you put salt into cabbage juice and look at the colour. We computed it when we planned this volume. The pH moves by 0.2 to 0.3, and the colour of the juice moves by less than your eye can see. So you would see nothing, and you would learn from it that salt does nothing. P2 has a lab about the crowd in phosphate buffers that works with numbers of a laboratory (@lab:buf-phosphate).
