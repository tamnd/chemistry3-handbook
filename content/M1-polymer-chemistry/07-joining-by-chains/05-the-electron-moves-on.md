---
title: The Electron Moves On
---

A growing chain can do one more thing. It can pull a hydrogen atom, or another atom that sits loosely, off a molecule in its way. Then the chain is dead. But the electron is not. It sits on the other molecule now, and if that one is lively enough, a new chain starts there.

## A thiol gives a hydrogen atom {#sec:rdc-thiol}

::: figure fig:rdc-moves-on {fig=m1-07-electron-moves-on width=1}
Chain transfer. The growing chain takes the hydrogen atom of a thiol R$-$S$-$H and is dead. The sulfur atom has the electron now, and it starts the next chain.
:::

::: definition def:rdc-transfer (Chain transfer) {lean="none: a definition"}
In a **chain transfer** a growing chain takes an atom from another molecule and stops, and the radical that is left behind starts a new chain. One chain ends and one begins, and the number of living chains stays the same.
:::

Look what this does to our two numbers. The level of the living chains is the same as before, so the *speed* is the same as before. But there are more ends in the same time, so the chains are *shorter*. In all sections up to now more chains meant more speed. Here the two come apart.

So a transfer is a tool. A kettle that makes chains which are too long, so that nobody can press the mass into a form, gets a pinch of a thiol. In the 1940s the rubber factories of the United States did this on a large scale, and the makers of rubber still speak of a "modifier" [@wikipediachaintransfer2026]. (Many small thiols are poisonous, and all of them stink.)

## A straight line of Mayo {#sec:rdc-mayo}

How much shorter? Do not ask for the length. Ask for the number of chains for each unit, $1/X_\mathrm{n}$. Chains can be added, lengths cannot.

::: law law:rdc-mayo (Mayo equation) {lean="none: a count of chains and a ratio of two rates"}
If a substance T takes the electron with the constant $k_\mathrm{tr}$,
$$ \frac{1}{X_\mathrm{n}} = \frac{1}{X_{\mathrm{n},0}} + C\,\frac{[\mathrm{T}]}{[\mathrm{M}]}, \qquad C = \frac{k_\mathrm{tr}}{k_\mathrm{p}} . $$ {#eq:rdc-mayo}
Here $X_{\mathrm{n},0}$ is the mean length without T.
:::

*Why it is so.* For each unit that joins there are some dead chains. Without T they come from the deaths in pairs, and their number for each unit is $1/X_{\mathrm{n},0}$. With T there come more, one for each transfer. Transfers go with $k_\mathrm{tr}[\mathrm{T}][\mathrm{M}\bullet]$ and units with $k_\mathrm{p}[\mathrm{M}][\mathrm{M}\bullet]$. Their ratio is the last term. The living chains cancel.

::: figure fig:rdc-mayo-line {fig=m1-07-transfer-cuts-the-length width=1}
The Mayo line for three values of $C$. The height at zero is the chain without T, and the slope is $C$. Drawn from the law with invented numbers, because we have opened no paper with measured ones.
:::

::: example ex:rdc-mayo (Half as long)
A flask makes chains with 500 units. The substance T has $C = 2$. How much T for each mole of monomer makes the chains half as long?

$1/250 - 1/500 = 0.002$. So $[\mathrm{T}]/[\mathrm{M}] = 0.002/2 = 0.001$.

*Look back.* One molecule of T for a thousand monomers is enough. The numbers are invented, but the size is typical for the whole idea: a pinch cuts a chain in two, because it competes with one death in 500 units and not with the units.
:::

The solvent can do the same, only more weakly, and so can the monomer itself. For this reason chains cannot become longer than some limit, even if there is next to no starter.

## A bite into the own back {#sec:rdc-bite}

::: figure fig:rdc-bite {fig=m1-07-branch-by-a-bite width=1}
The end of a polyethylene chain bends round and takes a hydrogen atom from its own back, at the fifth carbon atom if the end is the first. The chain goes on from there, and the old end stays behind as a short branch with four carbon atoms.
:::

In the plastic of thin bags the growing end sometimes bites into its own back (@fig:rdc-bite). The electron moves a few carbon atoms down the chain, and growth goes on from there. What was the end is now a little branch. If the end takes the hydrogen atom from *another* chain, a long branch grows. In the early 1950s chemists at DuPont found that the short and the long branches come from these two ways of transfer [@wikipediachaintransfer2026].

The branches keep the chains from lying side by side. So this polyethylene is lighter and softer than the one without branches, and it has its own number in the triangle on the bag, a 4 (Chapter 1). A small habit of an electron, and you feel it between your fingers.

## The electron goes to sleep {#sec:rdc-sleep}

What if the new radical is *not* lively? Then no new chain starts, and the electron is lost for the growth. A substance that does this is an inhibitor (@def:whl-inhibitor).

The most common one is in the air. Oxygen has two single electrons (@fig:rad-oxygen-singles), and it catches a growing chain at once. The new radical has its electron on an oxygen atom, and it adds to the next monomer only slowly [@wikipediaradicalpolymerization2026]. Other inhibitors are put into the monomer by its maker, so that it does not start by itself on the way.

::: figure fig:rdc-pause {fig=m1-07-inhibitor-waits width=1}
Conversion against time in three flasks: nothing added, a good inhibitor, and a retarder, which catches only a part of the radicals. Computed with invented numbers.
:::

With a good inhibitor *nothing* happens at first. Each radical is caught as it is born. When the inhibitor is used up, the reaction starts as if nothing had been. The pause is longer, the more inhibitor there is, and it tells you how many radicals were born in it (@eq:whl-wait).

One warning goes with this picture. The pause looks like peace. If somebody loses patience and warms the vessel or gives more starter, all of it comes at once when the pause is over. This is one more reason why such reactions belong to people with a plan for the heat.

::: figure fig:rdc-slower-or-shorter {fig=m1-07-slower-or-shorter width=1}
Four substances and what they do to the speed and to the length.
:::

So there are two questions to each added substance. *Does it change the number of living chains?* Then it changes the speed. *Does it end chains?* Then it changes the length. @fig:rdc-slower-or-shorter sorts four substances by them.

::: check chk:rdc-slower-or-shorter (Slower, or shorter?)
::: figure fig:rdc-check-slower {fig=m1-07-check-slower-or-shorter width=1}
Conversion against time on the left, the curve of the lengths on the right. The grey curve is the flask with nothing added. The curves are invented.
:::

1. In flask P the first curve is the same as the grey one, and the lengths have moved to the left. What was added?
2. In flask Q the first curve starts late and then runs with the old slope. What was added?
3. In a third flask the reaction is twice as fast and the chains are half as long. Nothing new was added. What was changed?
:::
