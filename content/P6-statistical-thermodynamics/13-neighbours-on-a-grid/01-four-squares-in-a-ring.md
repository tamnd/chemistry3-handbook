---
title: Four squares in a ring
---

Begin with four squares of paper. Each is dark on one side and light on the other. Lay them in a ring, so that each square has two neighbours. That is small enough to count everything.

## Sixteen ways {#sec:nei-sixteen-ways}

Each square shows dark or light. So there are $2^4 = 16$ ways. The squares are marked by their places. Now give the neighbours a price.

::: definition def:nei-grid-energy (The price of a neighbour)
Give each square a mark: $+1$ for dark and $-1$ for light. A pair of neighbours with *equal* marks has the energy $-\varepsilon_\mathrm{n}$, and a pair with *unequal* marks has $+\varepsilon_\mathrm{n}$. The energy of the grid is the sum over all pairs of neighbours. We write
$$ K = \frac{\varepsilon_\mathrm{n}}{kT} $$ {#eq:nei-k}
for the price measured in $kT$.
:::

This is the **Ising model**, in a row, in a sheet or in space. Physics uses it for magnets, and there the marks are small magnets that point up or down. Other books write $J$ for our $\varepsilon_\mathrm{n}$.

::: figure fig:nei-ring-all {fig=p6-13-ring-of-four-all-16 width=1}
All 16 ways of a ring of four, sorted by energy. The two ways in which all squares agree are lowest. A short line between two squares marks a break.
:::

::: example ex:nei-ring-of-four (One sum for four squares)
The ring has four pairs of neighbours.

*Count.* If all agree, the energy is $-4\varepsilon_\mathrm{n}$: 2 ways. If the squares take turns, all four pairs differ and the energy is $+4\varepsilon_\mathrm{n}$: 2 ways. The other 12 ways have two equal and two unequal pairs, so their energy is 0.

*Add up.* The sum over all ways is
$$ Q = 2\,\mathrm{e}^{4K} + 12 + 2\,\mathrm{e}^{-4K}. $$
At $kT = \varepsilon_\mathrm{n}$ we have $K = 1$ and $Q = 109.20 + 12 + 0.04 = 121.23$.

*Share out.* All squares agree with the share $109.20/121.23 = 0.901$.

*Look back.* The two best ways have 90 % although they are only 2 of 16. At $K = 0.5$ they have 0.546, and at $K = 0.25$ only 0.299. So the ring goes from "all agree" to "anything" little by little. There is no jump.
:::

::: figure fig:nei-ring-numbers {fig=p6-13-ring-in-numbers width=1}
The three energies of the ring at four temperatures: the number of ways, the factor, and the share of all of them together.
:::

## Count the breaks {#sec:nei-breaks}

For a ring of $N$ squares do not look at the squares. Look at the *breaks*. A break is a place between two neighbours that differ.

::: law law:nei-ring (The sum for a ring) {lean="none: a finite sum with the binomial theorem, derived below and checked with the ring of four"}
For a ring of $N$ squares
$$ Q = (2\cosh K)^N + (2\sinh K)^N. $$ {#eq:nei-ring}
This is exact.
:::

::: derivation der:nei-ring (All breaks of a ring) {lean="none: algebra with the binomial theorem"}
1. Walk once round the ring. Each break changes the colour, and at the end you are back at the first colour. So the number $n$ of breaks is even.
2. A ring has $N$ places for a break. The number of ways to choose $n$ of them is $\binom{N}{n}$. When the places are chosen, the colour of the first square fixes all others. That makes $2\binom{N}{n}$ ways.
3. With $n$ breaks, $N-n$ pairs agree and $n$ differ. The factor is $(\mathrm{e}^{K})^{N-n}(\mathrm{e}^{-K})^n$.
4. By the binomial theorem the sum over *all* $n$ gives $(\mathrm{e}^K + \mathrm{e}^{-K})^N$. With a minus sign for each odd $n$ it gives $(\mathrm{e}^K - \mathrm{e}^{-K})^N$. Add both. The odd terms drop out, and the even ones come twice:
$$ Q = (\mathrm{e}^K + \mathrm{e}^{-K})^N + (\mathrm{e}^K - \mathrm{e}^{-K})^N. $$
With $2\cosh K = \mathrm{e}^K + \mathrm{e}^{-K}$ and $2\sinh K = \mathrm{e}^K - \mathrm{e}^{-K}$ this is @eq:nei-ring.
:::

Test it: $(2\cosh1)^4 + (2\sinh1)^4 = 90.72 + 30.52 = 121.23$, as in @ex:nei-ring-of-four.

## A long row always breaks {#sec:nei-long-row}

In a long ring the second term is small beside the first one. Then $Q = (\mathrm{e}^K + \mathrm{e}^{-K})^N$, and this is a product of $N$ equal brackets. Each bracket belongs to one place between two squares, and it has two terms: "equal" and "break". So the breaks of a long row know nothing of each other. Each place has a break with the share
$$ \frac{\mathrm{e}^{-K}}{\mathrm{e}^{K} + \mathrm{e}^{-K}} = \frac{1}{1 + \mathrm{e}^{2K}}. $$ {#eq:nei-break-share}

::: law law:nei-neighbours-in-a-row (How far a row agrees) {lean="none: the mean over two terms, and breaks that are independent"}
Multiply the marks of two squares. The product is $+1$ if they agree and $-1$ if not. In a long row its mean is
$$ \tanh K \quad\text{for neighbours}, \qquad (\tanh K)^d \quad\text{for squares that stand $d$ places apart.} $$ {#eq:nei-tanh}
:::

The second part follows because the breaks are independent: the product over $d$ steps is the product of $d$ factors, and each has the mean $\tanh K$.

::: figure fig:nei-one-break {fig=p6-13-one-break-in-a-row width=1}
One break in a row. It costs $2\varepsilon_\mathrm{n}$, no matter how many squares stand behind it. And it can sit at each place between two squares.
:::

::: example ex:nei-long-row (A row of a million)
Neighbours agree with 0.197, 0.462, 0.762 and 0.964 for $K = 0.2$, 0.5, 1 and 2. These numbers are never 1.

*How often does a row break?* By @eq:nei-break-share there is one break for $1 + \mathrm{e}^{2K}$ squares. For $K = 1$ this is one in 8.4 squares, for $K = 2$ one in 56, and for $K = 3$ one in 404. A row of a million squares has about 2500 breaks at $K = 3$. The coat of the first person says nothing about the coat of the last one.

*Look back.* Make the row colder, and the pieces get longer. But for each temperature above zero there is a row so long that it breaks.
:::

::: figure fig:nei-agreement-fades {fig=p6-13-agreement-fades-in-a-row width=1}
How much two squares of a long row agree, against their distance, for four values of $K$. Each curve goes to zero.
:::

Why can a row not hold together? Look at @fig:nei-one-break. A break costs $2\varepsilon_\mathrm{n}$ once, however many squares are turned behind it. So the store keeps the factor $\mathrm{e}^{-2K}$ of its ways. But the break has as many places as the row has squares. In a long row the places win. This is the answer to the first part of the prediction: no.

Ernst Ising found this in his thesis in Hamburg, a hundred years ago. He then concluded that it is the same in space, and there he was wrong [@deoliveira2025]. The next two sections show you why a sheet is another story.

::: check chk:nei-count-the-breaks
1. @fig:nei-check-breaks shows three rings of six squares. Which energy has each of them, in $\varepsilon_\mathrm{n}$?
2. Can a ring have exactly three breaks?
3. How many ways has a ring of six with exactly two breaks?
:::

::: figure fig:nei-check-breaks {fig=p6-13-check-count-the-breaks width=0.9}
For @chk:nei-count-the-breaks. Three rings of six squares.
:::
