---
title: One after the other
---

Now B itself is not safe. A becomes B, and B becomes C. We want B. This is the bread and the coal, and it is the trouble of nearly every product that is worth making: the thing we make can react too.

The clock of these two steps is in Volume F1 (@def:req-consecutive). There it ran in a flask. We need one more thing, and it is a pleasant one: each slice of a tube is a small flask with its own clock. So all curves of F1 hold for a tube, if you write the space time $\tau$ where the flask has the time $t$.

::: figure fig:sel-hill-of-b {fig=t6-03-hill-of-b width=1 interactive=sel-ratio-of-rates}
The levels along a tube, or in a batch, when the second step has a tenth of the speed of the first one. B climbs, stands still for a moment and falls. In the moving version you change the speed of the second step.
:::

## The top of the hill {#sec:sel-top}

At the start there is much A and no B. The first step runs, and the second one has nothing to do. So B grows. Later A is nearly used up, and there is much B to spoil. So B shrinks. In between lies one moment at which B is made exactly as fast as it is used:
$$ k_1c_\mathrm{A} = k_2c_\mathrm{B}. $$ {#eq:sel-top}

This is the top of the hill, and it is the place to stop.

::: derivation der:sel-best-time (When to stop a tube) {lean="none: the time of the top is checked in Volume F1; here it is read for a tube"}
*The share of A* that is left is $\mathrm{e}^{-k_1t}$, and B follows @eq:req-chain. At the top @eq:sel-top holds. Volume F1 found the time from it, in @eq:req-tmax:
$$ t_\mathrm{top} = \frac{\ln(k_2/k_1)}{k_2 - k_1}. $$ {#eq:sel-best-time}

*How high is the top?* Put this time into the share of A, and use @eq:sel-top once more, $c_\mathrm{B} = (k_1/k_2)\,c_\mathrm{A}$. What comes out is
$$ \frac{c_\mathrm{B,top}}{c_0} = \left(\frac{k_1}{k_2}\right)^{k_2/(k_2 - k_1)}. $$ {#eq:sel-height}

*Look at what is in it.* The best time needs both constants. The best yield needs only their ratio. A warmer vessel that makes both steps twice as fast halves the time and does not give a gram more of B.
:::

::: pitfall pit:sel-equal-constants (Two constants that are equal)
For $k_1 = k_2$ the formulas say $0/0$, and a computer stops there. The hill itself has no trouble at this place. Its top is at $t = 1/k_1$, and its height is $1/\mathrm{e} = 0.368$. If your two constants are nearly equal, use these values, for the difference in the formula is then mostly the error of your constants.
:::

::: example ex:sel-stop-at-the-top (Where do you stop?)
*What we know.* $k_2/k_1 = 0.1$, a tube, all steps of first order. This is the question of the first page.

*The time.* $k_1t_\mathrm{top} = \ln(0.1)/(0.1 - 1) = 2.56$ chances of the first step.

*What is there at this moment?* A: $\mathrm{e}^{-2.56} = 0.077$. B: $10^{-0.111} = 0.774$. C is the rest, 0.148.

*The conversion* is $1 - 0.077 = 0.92$. So the third answer was right. Of the A that has reacted, the share $0.774/0.923 = 0.84$ is B.

*A check.* At the top $k_1c_\mathrm{A} = k_2c_\mathrm{B}$, so A must be a tenth of B. It is: 0.077 and 0.774.

*Look back.* Even at the best moment, 23 of 100 molecules of A have not become B. One third of them are not used yet, and two thirds are spoiled.
:::

::: figure fig:sel-best-is-not-highest {fig=t6-03-best-is-not-highest width=1}
The same tube, and what happens if you go on. From the top on, more A still reacts, and there is less B with each step. At 99 percent you have lost a tenth of the best B.
:::

Here is the point where the rule of Chapter 1 breaks. There, more conversion was always better. Look at @fig:sel-best-is-not-highest. After the top the conversion still climbs, and a plant manager who watches only this number is pleased. The product is going down.

The top is flat, and this is good news. If you stop at 80 percent of the best time, you get 0.762 in place of 0.774. At 125 percent it is 0.762 too. An error of a fifth in the clock costs less than two percent of the B. Only at twice the best time does it hurt, with 0.659.

## The same two steps in a tank {#sec:sel-tank-for-b}

In a stirred tank old and new stand side by side. Some molecules leave after a moment and are still A. Others stay for a long time and are C when they leave. A tank cannot stop in time, because it has no one time.

::: derivation der:sel-tank-top (The best tank for B) {lean="none: two balances and one square completed"}
*B in a tank.* What comes in is nothing, so what is made equals what is used and what leaves. The balance of B over the tank, divided by the flow, is $k_1\tau c_\mathrm{A} = k_2\tau c_\mathrm{B} + c_\mathrm{B}$. With $c_\mathrm{A} = c_0/(1 + k_1\tau)$ this is
$$ \frac{c_\mathrm{B}}{c_0} = \frac{k_1\tau}{(1 + k_1\tau)(1 + k_2\tau)}. $$ {#eq:sel-tank-b}

*The best $\tau$.* Turn the fraction over and divide by $k_1\tau$: we must make $\dfrac{1}{k_1\tau} + k_2\tau + 1 + \dfrac{k_2}{k_1}$ as small as possible. The first term falls and the second one grows, and their product is always $k_2/k_1$. Such a sum is smallest where both are equal. So
$$ \tau_\mathrm{top} = \frac{1}{\sqrt{k_1k_2}}, \qquad \frac{c_\mathrm{B,top}}{c_0} = \frac{1}{\bigl(1 + \sqrt{k_2/k_1}\bigr)^2}. $$ {#eq:sel-tank-top}
:::

For $k_2/k_1 = 0.1$ the root is 0.316, and the best tank gives $1/1.316^2 = 0.577$ of B, at a conversion of 0.76. The tube gave 0.774. For a product in the middle, the vessel in which all molecules have the same age is the better one.

::: figure fig:sel-selectivity-map {fig=t6-03-selectivity-map width=1}
B against the conversion of A, for three ratios of the two constants. Lines are tubes and broken lines are tanks. The squares mark the tops. The thin diagonal would be a reaction with no second step.
:::

@fig:sel-selectivity-map is the map to keep from this chapter. On its bottom axis is what you use up, on its side axis is what you get. Without a second step you would walk up the diagonal. The second step pulls you down from it, and the more of A you use up, the harder it pulls. For each ratio the tube lies above the tank.

| $k_2/k_1$ | top in a tube, at $X$ | top in a tank, at $X$ |
| ---: | ---: | ---: |
| 0.01 | 0.955 at 0.99 | 0.826 at 0.91 |
| 0.1 | 0.774 at 0.92 | 0.577 at 0.76 |
| 0.5 | 0.500 at 0.75 | 0.343 at 0.59 |
| 1 | 0.368 at 0.63 | 0.250 at 0.50 |

You see two rules in the table. *The faster the second step, the earlier you stop.* And no vessel repairs a bad ratio: with equal constants even the best tube gives 37 percent. Then you need a better catalyst, or the way of Section 3.6.

## One time for all {#sec:sel-one-time}

A real vessel lies between tank and tube. Its molecules have a mean time, and some are faster and some slower. Does it help to set the *mean* to the best time?

::: figure fig:sel-toaster-with-a-tail {fig=t6-03-toaster-with-a-tail width=1}
Three toasters with the same mean time, the best one for B. In the first all slices stay equally long. In the row of three tanks and in the single tank the times are spread. Below each spread stands the B that comes out.
:::

Think of a toaster that throws its slices out at random. On average they stay for the right time. But many of them come out too pale or too dark, and the early ones do not make up for the late ones. @fig:sel-toaster-with-a-tail has the numbers. With the same mean of 2.56 chances, the tube gives 0.774 of B, three equal tanks give 0.695, and one tank gives 0.573.

So a good mean is not enough. *To stop in time, all must stop at the same time.* How to measure the spread of a real vessel is the matter of Chapter 7.

::: figure fig:sel-check-at-the-top {fig=t6-03-check-at-the-top width=1}
Check question. Three moments on the hill of B. The bars show how fast B is made and how fast it is used. Which pair of bars belongs to which moment?
:::

::: check chk:sel-in-a-row
1. Answer the question of @fig:sel-check-at-the-top. At which of the three moments is C made fastest?
2. For a pair with $k_2/k_1 = 0.01$, at which conversion does the best tube stop, and at which the best tank?
3. Both constants double, because the vessel is warmer. What happens to the best time, and what to the best yield?
:::
