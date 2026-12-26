---
title: A tree that does not end
---

A net goes from wall to wall. For a molecule the walls of the glass are almost endlessly far away. So we ask a simpler question: when does a tree stop growing, and when does it go on for ever?

## One in, two out {#sec:gel-one-in-two-out}

Go for a walk on a tree of units with three arms. You come into a unit by one arm. Two arms are left. Behind each of them there is a link with the chance $p$, the share of the arms that have reacted. If there is a link, you can walk on (@fig:gel-walk-on-the-tree).

::: figure fig:gel-walk-on-the-tree {fig=m1-06-walk-on-the-tree width=1}
A walk on a tree of units with three arms. The arrow comes in by one arm, and two arms lead out. Each of the two has a link with the chance $p$.
:::

How many ways lead out, as a mean? Two arms with the chance $p$ each, so $2p$. This one number decides.

*If $2p$ is below 1,* each step finds fewer ways than the one before. At $p = 0.4$ the number of ways is multiplied by 0.8 in each step: 0.8, 0.64, 0.51 and so on. Every walk ends, and each tree is a molecule of finite size.

*If $2p$ is above 1,* the number of ways grows from step to step. Some walks still end early, by bad luck. But the others never do.

The border is at $2p = 1$, and that is $p = \tfrac12$. Look at your prediction. Half of the arms are enough, and the other half is still free.

::: figure fig:gel-tree-at-three-conversions {fig=m1-06-tree-at-three-conversions width=1 interactive=arms-until-it-gels}
The same tree at three conversions. Each arm got one random number. It has a link when its number is below $p$. Filled dots can be reached from the middle. Simulated.
:::

In @fig:gel-tree-at-three-conversions nothing happens to the arms but one thing: the bar for a link moves. At 0.4 the tree in the middle is small. At 0.6 it reaches the edge of the picture.

## The rule for any number of arms {#sec:gel-rule-for-arms}

::: definition def:gel-gel-point (Gel point)
The **gel point** is the moment at which the first molecule without a limit to its size appears. The conversion at this moment is $p_\mathrm{c}$. A mixture that has passed it is a [gel]{.idx}: the net holds the shape, and small molecules can still sit in it.
:::

::: derivation der:gel-tree (The conversion at the gel point) {lean="none: a mean number of ways, one product"}
*One step.* You come into a unit with $f$ arms by one of them. So $f - 1$ arms lead on.

*The chance.* Each of them has a link with the chance $p$. As a mean, $(f-1)p$ ways lead to a next unit.

*Many steps.* After $n$ steps the mean number of ways is $[(f-1)p]^n$. It goes to zero when $(f-1)p < 1$, and it grows without limit when $(f-1)p > 1$.

*The border.* So
$$ p_\mathrm{c} = \frac{1}{f-1}. $$ {#eq:gel-critical}
:::

Test it with $f = 2$, the line. It gives $p_\mathrm{c} = 1$. A line becomes endless only when *all* ends have reacted. This is what @eq:stg-carothers said as well.

Two assumptions stand behind the count [@wikipediaflorystockmayer2026]. All arms of one sort react with the same chance, and no arm knows what hangs at the others. And no molecule bites itself: each link goes to a *new* unit. The second one is the weak one, and @sec:gel-ring-wastes comes back to it.

@fig:gel-critical-against-arms shows the rule for three to eight arms. More arms make a net sooner. With six arms one link in five is enough.

::: figure fig:gel-critical-against-arms {fig=m1-06-critical-against-arms width=1}
The conversion at the gel point against the number of arms. Lower points: units that join with each other. Upper points: units that join with a partner with two arms. Computed.
:::

## The same count in a flame {#sec:gel-flame}

You have seen this argument before. In a flame of hydrogen a carrier makes new carriers, or it dies. If each carrier makes more than one new one, as a mean, the number runs away (@sec:whl-race). In the tree a link leads to new links, or the arm is free. If each link leads to more than one new link, the tree runs away (@fig:gel-one-carrier-makes-more-than-one).

::: figure fig:gel-one-carrier-makes-more-than-one {fig=m1-06-one-carrier-makes-more-than-one width=1}
The mean number of links in each generation when one leads to 0.8, to 1.0 and to 1.2 new ones. The axis goes up in factors of ten. The same three lines hold for carriers in a flame. Computed.
:::

The two stories differ in one point. In the flame the steps follow each other in *time*. In the tree they are steps in *space*, from unit to unit, and all of them are there at the same moment.

## A partner with two arms {#sec:gel-partner}

Most nets are made from two sorts of units. One has many arms, and the other one has two. The arms of the first sort join only with arms of the second one. Then a way from knot to knot has two links and not one.

::: figure fig:gel-partner-with-two-ends {fig=m1-06-partner-with-two-ends width=1}
Knots with three arms and partners with two. From one knot to the next one the walk needs two links, so the chance is a product of two numbers.
:::

::: derivation der:gel-with-a-partner (The gel point with a partner) {lean="none: a product of two chances"}
*The balance.* Let one sort of arms be scarce, and let $s$ be the balance: the scarce arms divided by the others (@sec:stg-left-over). Let $p$ be the share of the *scarce* arms that have reacted. Each link takes one arm of each sort. So of the other sort the share $s\,p$ has reacted.

*From knot to knot.* Go out by one arm of a knot. One of the two links on this way counts with $p$ and the other one with $s\,p$. The chance to reach the next knot is $s\,p^2$.

*The border.* At the next knot $f - 1$ arms lead on. So the border is $(f-1)\,s\,p^2 = 1$, and
$$ p_\mathrm{c} = \frac{1}{\sqrt{s\,(f-1)}}. $$ {#eq:gel-critical-partner}
:::

It does not matter which of the two sorts is the scarce one, because the product is the same.

::: example ex:gel-arms (Three, four and six arms)
At which conversion does the net appear, for units that join with each other, and for units with a two-armed partner in balance?

| Arms $f$ | By themselves | With a partner, $s = 1$ |
| --- | --- | --- |
| 3 | 0.500 | 0.707 |
| 4 | 0.333 | 0.577 |
| 6 | 0.200 | 0.447 |

*Why is the second column higher?* The walk needs two links where it needed one before. The numbers are the square roots of the first column.

*Test.* For $f = 2$ both columns give 1, because a line with a partner is still a line.
:::

::: figure fig:gel-check-critical {fig=m1-06-check-critical width=1}
Three mixtures, P, Q and R, before the reaction. Filled arms join only with open arms. In P all arms are of one kind.
:::

::: check chk:gel-a-tree-that-does-not-end
1. At which conversion does each mixture of @fig:gel-check-critical get its net? The numbers of arms are in balance.
2. Units with five equal arms have reacted to 22 percent. Is there a net?
3. At $p = 0.3$ a unit with three arms stands in the middle. How many units are in the next generation, as a mean? How many are in the one after it?
4. In a mixture $2p = 1.02$. A friend says: "So nearly every tree is endless." What do you think?
:::
