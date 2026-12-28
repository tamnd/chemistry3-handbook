---
title: Who Walks, and How Fast
---

We know who walks. Now we ask how fast, and what the speed tells about the moment in the middle that nobody has seen so far.

## It never lets go {#sec:mig-never-free}

Does the methyl group fly from the metal to the carbon atom? For a moment it would be a piece on its own, with one electron. To get there, the bond between manganese and carbon must be broken first, and this costs 44 kcal/mol, or 184 kJ/mol. The energy of activation of the whole step was measured in 1962 [@calderazzocotton1962]. It is 14.8 kcal/mol, or 62 kJ/mol [@weberkirchner2022].

A reaction cannot go over a mountain of 184 with 62 in its pocket. So the methyl group is never free. While the old bond opens, the new one forms, and the group is held at each moment of the way. It walks with one foot on the ground.

Look at what kind of argument this is. We have not seen the way. We have shut one of the possible ways with two numbers.

## Fast and slow walkers {#sec:mig-order}

::: figure fig:mig-order {fig=i3-08-order-of-the-walkers width=1}
Six groups on manganese with five carbon monoxide, in the order of their speed [@weberkirchner2022]. Only the order is reported there. The lengths of the bars are ours and mean nothing more than "faster" and "slower".
:::

Put another group in the place of the methyl group and measure again. Propyl is the fastest of the six and trifluoromethyl by far the slowest.

What do the fast ones have? In all stories the group brings the pair of its bond and gives it to a carbon atom. Groups that push electrons away from themselves do this more easily. Ethyl and propyl push more than methyl. Three fluorine atoms pull, and $\ce{CF3}$ keeps its pair. The authors of the open paper read the order in this way: the more the group is a giver, the faster it walks. We think of it as an attack of the group on its neighbour, and this will help us in Section 4.

But the row has a turn in it. From propyl to heptyl the speed goes *down* again, when a large phosphine is the new partner, and with still longer chains it hardly changes. The authors say that after propyl the group does not give more, and only gets in the way more [@weberkirchner2022]. Two reasons pull in two directions, and one of them wins at first and the other one later. So do not turn the order of six groups into a law for all.

## Who holds the empty place? {#sec:mig-solvent}

After the walk there is an acetyl group, and beside it an empty place, 16 electrons. This complex waits for a partner. Most of the time it has company while it waits.

::: figure fig:mig-solvent {fig=i3-08-solvent-holds-the-place width=1}
In a liquid whose molecules have a pair to give, a molecule of the solvent can stand in the empty place and keep it. It goes when a partner comes that holds better.
:::

The reaction goes much faster in polar solvents whose molecules have a pair to give [@weberkirchner2022]. A helper that holds the empty place makes the middle complex less costly, and more molecules reach it. In a solvent that does not give, the acetyl group helps itself: its oxygen atom can lean over and hold the metal as well, or a hydrogen atom of its methyl group can.

Can one *see* the middle? In a gas, yes. A complex $\ce{CH3COMn(CO)4}$ was found by its lines in the microwave region, and the lines fit best to a form in which the acetyl group holds with carbon *and* oxygen [@tanjaroon2021]. So it exists outside a sentence. That the reaction in the flask goes through the same thing is a further step, and it needs a measurement of speeds.

## A rate with two ends {#sec:mig-two-limits}

Now we do what you know from the steady state. Call the methyl complex M, the complex in the middle I, and the partner L. L can be carbon monoxide or a phosphine.

$$ \ce{M <=> I}, \qquad \ce{I + L -> P}, $$

with $k_1$ for the way to I, $k_{-1}$ for the way back and $k_2$ for the way on. The difference to the case that you know (@der:nev-whole) is that the way on needs a partner. Its rate is $k_2[\mathrm{I}][\mathrm{L}]$.

::: derivation der:mig-two-limits (The law with a partner) {lean="none: one balance of flows and two steps of algebra"}
*Balance of I.* It is made with $k_1[\mathrm{M}]$ and lost with $k_{-1}[\mathrm{I}]$ and $k_2[\mathrm{I}][\mathrm{L}]$. There is little of it at any time, so we set gain equal to loss (@def:nev-steady-state):
$$ k_1[\mathrm{M}] = \bigl(k_{-1} + k_2[\mathrm{L}]\bigr)[\mathrm{I}]. $$

*Solve for I and put it into the rate of the way on:*
$$ \text{rate} = k_2[\mathrm{I}][\mathrm{L}] = \frac{k_1k_2[\mathrm{M}][\mathrm{L}]}{k_{-1} + k_2[\mathrm{L}]}. $$ {#eq:mig-two-limits}
:::

With much more L than M the concentration of L stays the same during a run. Then the rate is $k_\mathrm{obs}[\mathrm{M}]$, and we can read $k_\mathrm{obs}$ from a line for the first order. Its dependence on L is what we want to look at.

::: law law:mig-two-limits (The two ends) {evidence=lab:mig-two-limits lean="none: the two limits of a fraction, shown in the text"}
For a step that makes a hidden complex, which then takes a partner L,
$$ k_\mathrm{obs} = k_1\,\frac{[\mathrm{L}]}{k_{-1}/k_2 + [\mathrm{L}]}. $$ {#eq:mig-kobs}

*Little L:* $k_\mathrm{obs} = (k_1k_2/k_{-1})\,[\mathrm{L}]$. A straight line from zero. Twice as much partner, twice the speed.

*Much L:* $k_\mathrm{obs} = k_1$. A ceiling. More partner changes nothing.

Half of the ceiling is reached at $[\mathrm{L}] = k_{-1}/k_2$.
:::

::: figure fig:mig-two-limits {fig=i3-08-two-limits-of-a-rate width=0.95 interactive=two-limits-of-a-rate}
The law for $k_1 = 10.0 \times 10^{-4}$ s⁻¹ and $k_{-1}/k_2 = 0.20$ mol/L, both chosen by us. The broken line is the end with little L, the horizontal one the ceiling.
:::

::: example ex:mig-two-limits (How near is the ceiling?)
*The question.* Which share of its ceiling has the rate when $k_2[\mathrm{L}]$ is ten times $k_{-1}$, and when it is one tenth?

The share is $k_2[\mathrm{L}]/(k_{-1} + k_2[\mathrm{L}])$. With ten times it is $10/11 = 91$ percent. With one tenth it is $0.1/1.1 = 9$ percent.

So nine percent are missing even with ten times more, and with one tenth the straight line promises 10 percent and is a little too high.
:::

Think of a door with a bell. Visitors come through the garden gate, wait a minute at the door, and go home if nobody opens. When few people are in the house to open, twice as many people let in twice as many visitors. When there is always somebody at the door, all visitors get in, and then it is the gate that sets the number. The visitors are the molecules that have walked, and the people in the house are L.

Now you can say which step is slow from a curve. If the rate goes up in a straight line with L, most molecules turn back, and L decides. If it lies flat, nearly all go on, and the walk decides. And the ceiling is the speed of the walk, measured without seeing it. If L is a phosphine on one day and carbon monoxide on another, the ceiling should be the same, because L has no part in the walk. That is a test which could fail.

::: figure fig:mig-double-line {fig=i3-08-double-line-with-numbers width=1}
The same law turned upside down. The points are the six runs of the data lab on a later page. They are computed, with errors added.
:::

With one over both sides the curve becomes a line:
$$ \frac{1}{k_\mathrm{obs}} = \frac{1}{k_1} + \frac{k_{-1}}{k_1k_2}\cdot\frac{1}{[\mathrm{L}]}. $$ {#eq:mig-double}
Where it cuts the axis you read $1/k_1$. This is handy and a little dangerous. The point with the least L lies far to the right and pulls at the line most, and it is often the one with the largest error. The data lab shows how much this matters.

::: remark rem:mig-no-measured-set (What we do not have)
We looked for a free set of measured rates with both ends for this reaction, and we found none. So the runs in this chapter are computed, and each figure says so.
:::

::: figure fig:mig-check-slow {fig=i3-08-check-which-is-slow width=1}
For @chk:mig-which-is-slow. Two complexes with their runs, invented by us.
:::

::: check chk:mig-which-is-slow
1. Which step decides in A, and which in B?
2. In B somebody doubles the concentration of L. What happens to the speed?
3. Can you read $k_1$ from A? What do you read from its slope?
4. How would you see from B that the points are not at the ceiling after all?
:::
