---
title: Inside a cell
---

In a tube *you* choose the substrate. In a cell nobody does. One enzyme makes the substance, the next one uses it, and the amount goes up and down. How does an enzyme react to that?

## Twice the substrate {#sec:mmk-dose}

Let the substrate double and ask by what factor the rate rises. From @eq:mmk-law, with $x = [\mathrm{S}]/K_\mathrm{M}$, the factor is
$$ \frac{r(2x)}{r(x)} = \frac{2(1 + x)}{1 + 2x}. $$ {#eq:mmk-doubling}

| $x$ before | 0.1 | 0.5 | 1 | 2 | 10 |
| ---------------- | --- | --- | --- | --- | --- |
| factor in the rate | 1.83 | 1.50 | 1.33 | 1.20 | 1.05 |

An enzyme far below its $K_\mathrm{M}$ follows its substrate. If twice as much comes, it does nearly twice as much, and the substrate does not pile up. But most of its pockets are empty, and the cell has made them all. An enzyme far above its $K_\mathrm{M}$ is used well, and it cannot react to anything (@fig:mmk-dose).

::: figure fig:mmk-dose {fig=b1-08-dose-and-response width=0.97}
The substrate doubles at three places on the curve. Both axes are scales of powers of ten, so equal lengths are equal factors. The arrow to the right is always a factor of two. The arrow upwards gets shorter and shorter, with a factor of 1.83, 1.33 and 1.05.
:::

Near $K_\mathrm{M}$ an enzyme has something of both: half of the pockets are used, and the rate still answers. This is an argument for enzymes that work near their $K_\mathrm{M}$, and you will find it in many books. It says what such an enzyme can do. It does not say how many enzymes in a real cell are there. For that one has to measure both the substrate and $K_\mathrm{M}$, and we have found no open table of both that we could check.

## When the flow is given {#sec:mmk-flow}

Turn the question round. An enzyme in a chain of reactions gets a fixed amount of substrate every second from the enzyme before it. It *has to* turn it into product at this rate. The substrate then rises until the enzyme is fast enough. Solve @eq:mmk-law for the substrate:
$$ [\mathrm{S}] = K_\mathrm{M}\,\frac{r}{r_\mathrm{max} - r}. $$ {#eq:mmk-needed-substrate}

::: example ex:mmk-traffic-jam (The last ten percent)
How much substrate gathers if the flow is 50, 80, 90 and 99 percent of $r_\mathrm{max}$?

*Solution.* $K_\mathrm{M}$, $4K_\mathrm{M}$, $9K_\mathrm{M}$ and $99K_\mathrm{M}$.

*Check.* These are the numbers of @ex:mmk-multiples, read backwards.
:::

From 50 to 80 percent of the flow the substrate becomes four times as much. From 90 to 99 it becomes eleven times as much, for a gain of a tenth. And if the flow is larger than $r_\mathrm{max}$, it never comes to rest at all. You know this from a road: near its limit a little more traffic makes a long queue. So a cell needs a reserve of enzyme that looks like waste, and it needs other ways to steer the flow. One of them is an enzyme with several seats that open together. Another one is a guest that blocks the pocket.

::: check chk:inside-a-cell
1. The substrate of an enzyme rises from 2 to 4 times $K_\mathrm{M}$. By what factor does the rate rise?
2. An enzyme carries 60 percent of its highest rate. How large is its substrate, in multiples of $K_\mathrm{M}$? What happens if the flow rises by a half?
3. An enzyme with a small $K_\mathrm{M}$ is full at any amount that occurs in the cell. What is good about this, and what is bad?
:::
