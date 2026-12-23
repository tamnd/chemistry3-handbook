---
title: Families That Climb
---

A shelf in a chemical store has a bottle of hexane, a bottle of heptane and a bottle of octane. Someone took heptane away and did not write down its boiling point. The labels of the other two say 69 °C and 126 °C. What will you write on the new label of heptane?

You would write something in the middle, and the middle is 97 °C. The measured value is 98 °C [@linstrom2026]. You used no theory and no computer, and you are off by one degree. This section asks why such a guess works, and when it fails.

## The same again, and one more {#sec:drw-one-more}

::: definition def:drw-homologous-series (Homologous series) {lean="none: a word for a list of molecules"}
A **homologous series** is a family of molecules that have the same functional group and differ only in the number of $\ce{CH2}$ in the chain.
:::

Methanol, ethanol, propan-1-ol and so on are such a family. In the drawing one corner more is added to the zigzag each time, and nothing else happens. @fig:drw-ladder has the boiling points of three families.

::: figure fig:drw-ladder {fig=o1-02-family-ladder width=1 interactive=family-slider}
Boiling points of alkanes, alcohols and acids with a straight chain, at the pressure of the air. Most values are means of many measurements in the NIST WebBook [@linstrom2026].
:::

Read the graph in two directions. Go *up* at one number of carbon atoms, and you see the group: with three of them, propane boils at −42 °C, propan-1-ol at 97 °C and propanoic acid at 141 °C. The chain is the same, so the groups make the difference, and it is hydrogen bonds that do it. Go *to the right* along one family, and you see the frame. Each $\ce{CH2}$ lifts the curve a little.

Now look at the distance between the curves. It gets smaller to the right. At one carbon atom, alcohol and alkane are 227 degrees apart, at ten only 58. The group is as good at holding on as before. But it has to share the work with a longer and longer chain, and the chain takes over.

## Why each step is a little smaller {#sec:drw-steps}

::: figure fig:drw-step {fig=o1-02-step-of-ch2 width=1}
Two chains side by side touch along a strip. One corner more makes the strip longer. The bars show how much this lifts the boiling point.
:::

P1 found the reason for the rise (@law:sti-boiling-trend): clouds of electrons that lean together. In a drawing you can see it as a strip of contact, as in @fig:drw-step. Two chains lie side by side, and each $\ce{CH2}$ adds a piece to the strip. So each one adds about the same energy.

But the boiling point does not climb by equal steps. In the alkanes the steps are 47, 42, 36, 33, 30, 27, 25, 23 and 21 degrees, from ethane up to undecane. Why not equal? The boiling point compares two things: the energy that holds the molecule in the liquid, and the freedom that it wins when it leaves. Each new $\ce{CH2}$ adds a piece to both. When a chain of 3 gets a new link, the strip becomes one third longer, and the ratio of the two changes much. When a chain of 10 gets one, the strip becomes one tenth longer, and the ratio changes little.

The shape of the strip counts too. P1 did this with three molecules of one formula (@ex:sti-pentanes), and @fig:drw-pentanes puts their drawings beside the numbers.

::: figure fig:drw-pentanes {fig=o1-02-three-pentanes-again width=1}
Three molecules $\ce{C5H12}$ and their boiling points. The rounder the molecule, the smaller the strip on which it can touch a neighbour.
:::

This gives you two rules for a drawing. A longer chain lifts the boiling point, and a fork lowers it. Both work without a table.

## Foretell from two neighbours {#sec:drw-two-neighbours}

::: model mod:drw-neighbours (The middle of two neighbours) {lean="none: a rule of thumb, tested with data"}
In a family with a straight chain, a boiling point lies near the middle of the two next to it. In symbols, with $n$ carbon atoms:

$$
T_n \approx \frac{T_{n-1} + T_{n+1}}{2}
$$
:::

How near is *near*? Test the rule before you trust it. Pentane should have $(-0.1 + 68.8)/2 = 34.4$ °C, and it has 36.1 °C. Propan-1-ol should have $(78.4 + 117.5)/2 = 98.0$ °C, and it has 97.2 °C.

We did this for all members of the three families in @fig:drw-ladder that have two neighbours. In the alkanes from propane on, no error is larger than 3 degrees. For alcohols and acids the largest is also below 3 degrees. For ethane it is 14 degrees, and we come back to this.

In the alkanes the guess comes out *too low* nearly every time. Can you say why? The steps shrink. So the step up to a member is larger than the step after it, and the member lies above the straight line between its neighbours.

::: check chk:drw-foretell-one
@fig:drw-foretell has the acids with one to six carbon atoms, and butanoic acid is missing. Foretell its boiling point. Do you expect the true value to be higher or lower than the middle?

::: figure fig:drw-foretell {fig=o1-02-check-foretell-one width=1}
Boiling points of six acids with a gap at the fourth.
:::
:::

## Other steps: mixing with water {#sec:drw-mixing}

The boiling point is not the only thing that goes in steps. The first three alcohols mix with water in any amount. From butan-1-ol on, there is a limit, and @fig:drw-head-tail shows how fast it falls.

::: figure fig:drw-head-tail {fig=o1-02-head-and-tail width=1}
One OH and a growing tail. The bars show how many grams go into one litre of water at 25 °C [@pubchem2026]. The scale goes in powers of ten.
:::

From 63 g for butan-1-ol it falls to 0.54 g for octan-1-ol. Divide each value by the next one. You get 2.9, 3.7, 3.5 and 3.1. So each $\ce{CH2}$ divides the number by about three. This is another kind of step. The boiling point goes up by *adding* about the same each time. The amount that dissolves goes down by *dividing* by about the same each time, and equal factors are equal distances on a scale with powers of ten.

Where does the factor come from? The OH holds water, and a $\ce{CH2}$ does not. Around each piece of chain the water molecules must arrange themselves, and that has a price. The price is about the same for each $\ce{CH2}$, and P2 has shown that equal steps of energy give equal factors in a balance.

In the kitchen of a chemist this is a rule of thumb for the look at a leaflet: one group that holds water can carry about three or four carbon atoms with it. After that the frame wins.

## When the rule breaks {#sec:drw-breaks}

A rule that you trust too much is worse than none. So let us try to break this one. We foretell methane from ethane and propane. The step between those two is 46.5 degrees, so methane should boil at $-88.5 - 46.5 = -135$ °C. It boils at −162 °C, 27 degrees lower.

Worse, we can go below the first alcohol. An alcohol of our family is a chain with OH at one end and H at the other. Take all carbon atoms away, and H−OH is left, which is water. From methanol and ethanol we foretell $64.7 - 13.7 = 51$ °C. Water boils at 100 °C.

::: figure fig:drw-breaks {fig=o1-02-when-the-rule-breaks width=1}
Two ways to fail. On the left the first members stand far from the foretold places, the open circles. On the right the melting points of the alkanes climb in a zigzag.
:::

The reason is in the word *family*. The members are alike because the chain is most of the molecule and the ends are small. In methane there is no chain. In ethanol one corner of two carries the OH. When there is almost only group and no frame, one $\ce{CH2}$ is not "a little more of the same". And water has two O−H and gives two hydrogen bonds. No alcohol with one OH does that.

::: law law:drw-first-member (The first member stands apart) {lean="none: an observation on many families"}
In a family the first one or two members often lie far from the values that the others foretell. Never extend a family down to its first member.
:::

The right side of @fig:drw-breaks shows the second way to fail. The *melting* points of the alkanes climb too, but by a small step and a large step in turn. The middle of hexane and octane is −76 °C. Heptane melts at −91 °C, 15 degrees lower. Boiling takes a liquid apart, and a liquid does not care much how the ends of its chains lie. Melting takes a *crystal* apart. In a crystal the chains lie in layers, and the ends of one layer must fit on the next. With an even number of carbon atoms the two ends of a zigzag point to opposite sides, and with an odd number to the same side. One of these fits better than the other.

So keep this for the next section: **boiling asks how long the chain is, and melting also asks how well it fits.** What happens to a chain that does not fit at all?
