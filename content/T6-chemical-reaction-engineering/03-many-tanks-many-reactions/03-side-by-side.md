---
title: Side by side
---

Now a second reaction comes in. A can become B, which we want, or C, which we do not want. Both roads start at the same A.

::: figure fig:sel-two-ways-from-a {fig=t6-03-two-ways-from-a width=1}
Two reactions side by side. For B one molecule of A changes by itself. For C two of them must meet. The letters stand for an invented reaction.
:::

Such reactions are called [parallel]{.idx} or competing. All of A may be gone at the end, and still the day was bad. The question is no longer how much A has reacted, but which road it took. The selectivity $S$ counts this (@def:rxb-selectivity). It is the share of the reacted A that has become B.

## The level of A decides {#sec:sel-level-decides}

Take the reaction of @fig:sel-two-ways-from-a. The road to B is of first order, and the road to C is of second order:
$$ r_\mathrm{B} = k_1c, \qquad r_\mathrm{C} = k_2c^2. $$
Both rates are counted in moles of A that go this way. How much of the A that reacts *at this moment* becomes B?
$$ \frac{r_\mathrm{B}}{r_\mathrm{B} + r_\mathrm{C}} = \frac{k_1c}{k_1c + k_2c^2} = \frac{1}{1 + (k_2/k_1)\,c}. $$ {#eq:sel-moment}

The lower the level $c$, the better. You can see why. With half of the molecules in the box, half as many change by themselves. But only a quarter as many meet, for each of them has half the partners, and there are half as many who look for one.

::: figure fig:sel-keep-it-low {fig=t6-03-keep-it-low width=1}
The same box, once with 24 molecules of A and once with 6. The lines join pairs that are close enough to react. In the full box there are many of them. In the empty box a molecule is mostly by itself.
:::

::: figure fig:sel-orders-cross {fig=t6-03-orders-cross width=1}
The two rates against the level of A, for $k_2c_0/k_1 = 4$. At a quarter of the feed they are equal. Above it C wins, below it B wins.
:::

So we have a new wish for the vessel. *Keep A low.* And which vessel keeps A low everywhere? The stirred tank. The thinning at the door, which cost us so much in Chapter 1, is now what we pay for.

::: example ex:sel-low-is-better (Which vessel wastes less?)
*What we know.* B of first order, C of second order, $k_2c_0/k_1 = 4$. The numbers are invented. We want a conversion of 90 percent. How much of the reacted A becomes B, in a tank and in a tube?

*The tank* works at one level, $c = 0.1\,c_0$. By @eq:sel-moment, $S = 1/(1 + 4 \times 0.1) = 0.71$.

*The tube* passes through all levels from $c_0$ to $0.1\,c_0$. At the inlet only $1/(1 + 4) = 0.20$ goes to B, at the outlet 0.71. The mean over the way of A is
$$ S = \frac{1}{0.9}\int_{0.1}^{1}\frac{\mathrm{d}s}{1 + 4s} = \frac{1}{0.9}\cdot\frac14\ln\frac{5}{1.4} = 0.35. $$

*Look back.* Both vessels use up 90 percent of A. The tank gives 64 mol of B for each 100 mol of A, and the tube 32. The better vessel gives twice as much. But look at the size: the tank needs 6.4 units of $1/k_1$ and the tube 1.03. So you pay with volume, and you save A.
:::

::: figure fig:sel-tank-or-tube-for-b {fig=t6-03-tank-or-tube-for-b width=1}
The selectivity against the conversion for the same pair of reactions. In the tank it is the value at the outlet. In the tube it is the mean over the whole way, and the bad start is always in it.
:::

@fig:sel-tank-or-tube-for-b shows a thing that looks odd at first. In both vessels the selectivity gets *better* with more conversion. More conversion means less A, and less A is what this pair of reactions needs.

## The rule of the two orders {#sec:sel-rule-of-orders}

Turn it round. Now the wanted reaction has the higher order: two A join to B, and C comes from one A. Then every meeting is welcome. Keep A high, take a tube or a batch, and stop before A gets too thin.

::: proposition prop:sel-high-or-low (High or low) {lean="none: the ratio of two powers of c is a power of c"}
Two reactions of A run side by side at one temperature, with the orders $n_\mathrm{B}$ and $n_\mathrm{C}$. The ratio of their rates is
$$ \frac{r_\mathrm{B}}{r_\mathrm{C}} = \frac{k_\mathrm{B}}{k_\mathrm{C}}\;c^{\,n_\mathrm{B} - n_\mathrm{C}}. $$ {#eq:sel-ratio}
A high level of A favours the reaction with the higher order. A low level favours the one with the lower order. If the orders are equal, the level has no say.
:::

::: figure fig:sel-table-of-choice {fig=t6-03-table-of-choice width=1}
What the two orders ask for. The third line is the one that people forget: with equal orders no vessel helps, and you must change something else.
:::

There are more ways to keep A low than a tank. You can thin the feed with a solvent. You can feed the tube at several places along its side. You can add A slowly to a batch, and this is Section 3.5. All of them do the same thing to the molecules, and they differ in what they cost.

There are more ways to keep A high, too. Take the pure feed, take a tube, press a gas together, and do not send anything back.

And for equal orders? The ratio is $k_\mathrm{B}/k_\mathrm{C}$ and nothing else. Then you need another catalyst or another temperature, because the two constants seldom change with the temperature in the same way (@sec:rfd-two-lines tells how badly one can be fooled about an order, so be sure of it first). The warmer vessel favours the reaction with the larger activation energy, whichever of the two this is.

::: check chk:sel-side-by-side
1. Two A join to the wanted B, and one A goes to C by itself. Which vessel do you take, and why does it need less volume as well?
2. At which level of A are the two rates in @fig:sel-orders-cross equal? Where does this point go if you halve the feed concentration $c_0$?
3. A row of five equal tanks runs the pair of @ex:sel-low-is-better to 90 percent. Between which two values does its selectivity lie?
:::
