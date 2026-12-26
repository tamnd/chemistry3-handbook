---
title: Send some back
---

The third pot leaves a liquid with 63 percent of A. The second pot had got a feed with 61 percent. These two are almost the same. So where does the leftover of the third pot belong? In the second.

## Each leftover has a home {#sec:eqs-home}

Put the pots on top of each other. Vapour climbs by itself, and liquid falls by itself. The vapour of each pot goes up into the next one. The liquid of each pot flows down into the one below (@fig:eqs-leftover-goes-home).

::: figure fig:eqs-leftover-goes-home {fig=t2-08-leftover-goes-home width=1}
On the left each pot keeps its leftover. On the right it flows down one floor, and there it meets the vapour that comes up. The colours fit nearly, so nothing good is mixed with something bad.
:::

Now each floor is a stage with two streams in and two streams out. Vapour comes from below, liquid comes from above. They touch, they agree, and they part. The vapour leaves a bit richer in A, the liquid a bit poorer. This tower is a *distillation column*.

One floor has no neighbour above: the top one. Its vapour goes out, and no liquid comes down to it. But without liquid it is no stage. There is nothing that the vapour could agree with. What is the only liquid that is good enough for the top floor?

::: figure fig:eqs-reflux-first-look {fig=t2-08-reflux-first-look width=1}
The top of a column. All the vapour becomes liquid in the condenser. One part goes out as the product, the other part goes back down. Here two parts go back for each part that leaves.
:::

It is the product itself (@fig:eqs-reflux-first-look). You condense the vapour, and you send a part of this liquid back onto the top floor. It looks like a waste: you had it, and you give it away. But this stream is what washes the B out of the rising vapour. Without it the whole tower is one long pipe.

::: definition def:eqs-reflux-ratio (Reflux ratio) {lean="none: a definition"}
The liquid that goes back from the top is the *reflux*. The **reflux ratio** $R$ is the reflux divided by the product that leaves at the top, both in moles per time:
$$ R = \frac{\dot n_\mathrm{L}}{\dot n_\mathrm{D}} . $$ {#eq:eqs-reflux}
:::

At $R = 2$ you boil three moles to get one. All three must be boiled below and condensed above, so the bill for the heat is three times as high. *You pay for purity with heat.*

## A balance that is a line {#sec:eqs-line}

Now we must know which liquid meets which vapour *between* two floors. These two have not left the same stage, so they need not agree. But they have to obey a balance.

Draw a box round the top of the column, down to a cut between two floors (@fig:eqs-balance-round-the-top). Three streams cross the border of the box. Vapour $\dot n_\mathrm{V}$ with the mole fraction $y$ goes in. Liquid $\dot n_\mathrm{L}$ with $x$ comes out, and so does the product $\dot n_\mathrm{D}$ with $x_\mathrm{D}$.

::: figure fig:eqs-balance-round-the-top {fig=t2-08-balance-round-the-top width=1}
A box round the top of the column. One stream goes in and two go out. You may put the cut between any two floors, and the balance has the same form each time.
:::

::: theorem thm:eqs-operating-line (Operating line) {lean="none: a balance over a model of a column, not a statement of mathematics alone"}
In the upper part of a column let the flow of the vapour and the flow of the liquid be the same on all floors. Then at each cut between two floors
$$ y = \frac{R}{R + 1}\,x + \frac{x_\mathrm{D}}{R + 1} . $$ {#eq:eqs-line}
This straight line is the **operating line**. It goes through the point $(x_\mathrm{D}, x_\mathrm{D})$ on the diagonal.
:::

::: derivation der:eqs-operating-line (From the box to the line) {for=thm:eqs-operating-line lean="none: the steps are the balances of a model"}
1. Balance of all moles: $\dot n_\mathrm{V} = \dot n_\mathrm{L} + \dot n_\mathrm{D}$. With $\dot n_\mathrm{L} = R\,\dot n_\mathrm{D}$ this is $\dot n_\mathrm{V} = (R + 1)\,\dot n_\mathrm{D}$.
2. Balance of A: $\dot n_\mathrm{V}\,y = \dot n_\mathrm{L}\,x + \dot n_\mathrm{D}\,x_\mathrm{D}$.
3. Put the first into the second and divide by $\dot n_\mathrm{D}$: $(R + 1)\,y = R\,x + x_\mathrm{D}$. Divide by $R + 1$, and you have the line.
4. Set $x = x_\mathrm{D}$. Then $y = x_\mathrm{D}(R + 1)/(R + 1) = x_\mathrm{D}$. So the line crosses the diagonal there.
:::

*When may the flows be the same on all floors?* On each floor some vapour becomes liquid, and its heat turns some liquid into vapour. If one mole of B gives as much heat as one mole of A needs, then the numbers of moles do not change. For our pair the heats of boiling at 25 °C are 33.9 kJ/mol for benzene and 37 kJ/mol for toluene [@nistbenzene2026; @nisttoluene2026]. That is a difference of about 9 percent, and the table gives the 37 only to within 3. So the line is a good model and not an exact one.

::: figure fig:eqs-line-from-a-balance {fig=t2-08-line-from-a-balance width=1}
The line for $R = 2$ and $x_\mathrm{D} = 0.95$, with the two points that you need to draw it: one on the diagonal at $x_\mathrm{D}$, one on the left edge at $x_\mathrm{D}/(R + 1)$.
:::

## Two lines, and you walk between them {#sec:eqs-steps}

Now you have both rules on one sheet (@fig:eqs-line-from-a-balance). The curve joins what *leaves one floor*. The line joins what *passes between two floors*. So you can walk down the column with a ruler.

::: example ex:eqs-reflux-line (The first three floors)
A column gives a product with $x_\mathrm{D} = 0.95$ at $R = 2$, and $\alpha = 2.5$. What is on the first three floors?

The line is $y = 0.667\,x + 0.317$. The vapour of the top floor becomes the product, so $y_1 = 0.950$.

- *Curve:* the liquid that agrees with $y_1$ has $x_1 = y_1/(2.5 - 1.5\,y_1) = 0.884$.
- *Line:* the vapour that comes up to it has $y_2 = 0.667\times0.884 + 0.317 = 0.906$.
- *Curve:* $x_2 = 0.794$. *Line:* $y_3 = 0.846$. *Curve:* $x_3 = 0.687$.

*Look back.* Three floors lead from 0.95 down to 0.69. Turn it round: a vapour of $0.667\times0.687 + 0.317 = 0.775$ comes in below, and three floors make 0.95 of it. And nothing is left over in a pot.
:::

::: figure fig:eqs-first-three-steps {fig=t2-08-first-three-steps width=1}
@ex:eqs-reflux-line on the square. Across to the curve is a floor, down to the line is a cut between two floors. The numbers of the floors stand at the corners on the curve.
:::

Compare this with the staircase of @fig:eqs-staircase-of-boiling. There the steps went to the diagonal. Here they go to the line, and the line lies nearer to the curve. So the steps are *smaller*. That is the price: with a product to take out you need more floors.

::: figure fig:eqs-line-moves-with-r {fig=t2-08-line-moves-with-r width=1}
Four reflux ratios with the same product. The more goes back, the steeper the line, and the larger the steps. When all goes back, the line lies on the diagonal. Computed.
:::

*What if everything goes back?* Then $R$ is without limit, and @eq:eqs-line becomes $y = x$. The steps are as large as they can be: 0.95, 0.884, 0.752, 0.549. It is the chain of @sec:eqs-chain-of-boilings, read from the top. But no product comes out.

*What if nothing goes back?* Then $R = 0$, and the line is flat: $y = x_\mathrm{D}$. Each floor gets the vapour that it already has. The steps have no height, and the tower does nothing (@fig:eqs-line-moves-with-r).

A real column lies between the two. More floors or more heat: that is the choice. Chapter 9 draws the whole column and lets you choose.

## A tower of the 1830s {#sec:eqs-history}

The idea of the way back is older than the diagram. In 1813 Jean-Baptiste Cellier-Blumenthal got a patent for the first column that worked without a stop. In it stood a tower of plates with holes. In 1830 Aeneas Coffey, who had collected taxes for the state in Ireland, got a patent for a still with two towers [@wikipediacolumnstill2026].

::: figure fig:eqs-history-coffey {fig=t2-08-history-coffey width=1}
A still with two towers, cut open, in the manner of the 1830s. In the one tower steam rises against the liquid. In the other the vapour climbs past cold pipes, and a part of it becomes liquid and runs back. The drawing shows the idea and is no plan of a machine.
:::

Such a tower could run without a stop. A pot had to be emptied and filled again each time (@fig:eqs-history-coffey). Nobody had to know a curve for it. The builders had the order: what is better goes up, and what is worse goes down.

::: figure fig:eqs-check-line {fig=t2-08-check-line width=1}
For the questions. Three operating lines for the same product.
:::

::: check chk:send-some-back
1. Which of the three lines in @fig:eqs-check-line belongs to the largest reflux ratio? Which one would need the most floors?
2. Write down the line for $R = 3$ and $x_\mathrm{D} = 0.90$. Where does it meet the left edge?
3. In a model of a column nothing goes back any more, and all the liquid leaves as product. What happens to the purity at the top, and why?
4. Which pair obeys the curve, and which pair obeys the line: (a) the vapour that leaves floor 4 and the liquid that leaves floor 4; (b) the vapour that leaves floor 5 and the liquid that leaves floor 4?
:::
