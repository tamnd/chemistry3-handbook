---
title: Summary
---

::: figure fig:sel-summary-when-to-stop {fig=t6-03-summary-when-to-stop width=1}
Three questions for two reactions, in the order in which you ask them.
:::

## The main ideas

- *A row of tanks* keeps the rich part rich. Each tank multiplies what is left by the same factor, and @eq:sel-row follows.
- *A long row is a tube.* For two chances 1, 2 and 10 tanks give 0.667, 0.750 and 0.8385, and the tube gives 0.865 (@ex:sel-one-two-many).
- *The first wall is worth the most,* and a wall is worth more if the product must be pure (@sec:sel-how-many).
- *A loop with the whole outlet* makes a tube more like a tank. It costs conversion, except where the reaction makes its own helper (@sec:sel-loop-pays).
- *Two roads side by side:* a high level favours the higher order, a low level the lower one (@prop:sel-high-or-low).
- *Two steps in a row:* B has a top, and there it is made as fast as it is used, as @eq:sel-top says. After the top more conversion means less B.
- *The time of the top* needs both constants, and its height needs only their ratio (@der:sel-best-time).
- *A spread of times costs B.* The tube beats the tank for a product in the middle (@sec:sel-one-time).
- *Slow feeding* keeps one partner scarce and spreads the heat, as long as what comes in is used up at once (@sec:sel-condition).
- *The price decides.* If A can go back, stop before the top (@sec:sel-where-to-stop).

## The signs and the formulas

| Sign or formula | Meaning | Where |
| --- | --- | --- |
| $N$ | number of equal tanks in a row | @def:sel-tanks-in-series |
| $1 - X = (1 + k\tau/N)^{-N}$ | row of $N$ tanks, first order | @eq:sel-row |
| $R_\mathrm{b}$ | litres that go back for each litre that leaves | @sec:sel-loop-does |
| $1 - X = \dfrac{1}{(1 + R_\mathrm{b})\,\mathrm{e}^{k\tau/(1 + R_\mathrm{b})} - R_\mathrm{b}}$ | tube with a loop, first order | @eq:sel-loop |
| $r_\mathrm{B}/r_\mathrm{C} = (k_\mathrm{B}/k_\mathrm{C})\,c^{\,n_\mathrm{B} - n_\mathrm{C}}$ | two roads side by side | @eq:sel-ratio |
| $t_\mathrm{top} = \ln(k_2/k_1)/(k_2 - k_1)$ | best time in a tube or a batch | @eq:sel-best-time |
| $(k_1/k_2)^{k_2/(k_2 - k_1)}$ | best yield in a tube | @eq:sel-height |
| $1/\bigl(1 + \sqrt{k_2/k_1}\bigr)^2$ | best yield in a tank | @eq:sel-tank-top |

## When the formulas fail

| Formula | It holds when | It fails when |
| -------------- | -------------------- | -------------------- |
| row of $N$ tanks | first order, equal tanks, one temperature | another order: go from tank to tank, or draw the stairs |
| tube with a loop | the whole outlet goes back, with nothing taken out | A or B is taken out of the loop |
| rule of the two orders | both reactions run at the same place and temperature | the orders are guessed and not measured |
| best time, best yield | two steps of first order, one time for all molecules | $k_1 = k_2$ (@pit:sel-equal-constants), or a spread of times |

## What goes wrong

- Taking the highest conversion for the most product (@mis:sel-more-is-better).
- Sending the outlet back "for a second chance" (@mis:sel-loop-always-helps).
- Setting only the mean time (@mis:sel-mean-is-enough).
- Using the flow at the outlet of the plant for the tube inside the loop (@pit:sel-two-flows).
- Believing that a slow feed is safe by itself (@sec:sel-condition).

## Words

Tanks in series are in @def:sel-tanks-in-series, and semi-batch operation is in @def:sel-semi-batch. Conversion, selectivity and yield are in Volume T1 (@def:rxb-conversion, @def:rxb-selectivity, @thm:rxb-yield).

## Check yourself

Close the book and say it to somebody, or to the wall.

1. Why does a wall in a tank raise the conversion? (@sec:sel-a-factor)
2. When does a loop cost, and when does it pay? (@sec:sel-loop-pays)
3. Two A join to B, and one A goes to C. Which vessel? (@sec:sel-rule-of-orders)
4. What is true at the top of the hill of B? (@sec:sel-top)
5. Why is a tank with the right mean time worse than a tube? (@sec:sel-one-time)
6. On which sentence does slow feeding rest? (@sec:sel-condition)
7. Why does a plant with a way back stop before the top? (@sec:sel-stop-early)
