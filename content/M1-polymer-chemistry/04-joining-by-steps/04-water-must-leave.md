---
title: Water must leave
---

Until now each link was made for good. But you know from Volume O2 that an ester opens again when water comes (@sec:acy-share). The link and the water are partners in an equilibrium. What does this do to the length?

::: figure fig:stg-the-way-back {fig=m1-04-the-way-back width=1}
The way back. One molecule of water opens one link in the middle of a chain. The mass is almost the same as before, and there is one chain more.
:::

## A closed vessel {#sec:stg-closed-vessel}

Seal the acid and the alcohol in a vessel. Nothing goes out. How long do the chains get?

The [equilibrium constant]{.idx} counts links and water against free ends:
$$ K = \frac{[\text{link}][\text{water}]}{[\text{acid end}][\text{alcohol end}]}. $$ {#eq:stg-constant}

We assume again that an end does not know how long its chain is. Then one $K$ is enough for all the steps.

::: derivation der:stg-closed-vessel (The length in a closed vessel) {lean="none: a law of mass action and a square root"}
*At the start* there are equal numbers of both ends. Call the concentration of each sort $c_0$. There is no link and no water.

*At equilibrium* a share $p$ has reacted. Links and water are both $pc_0$, because each link gave one water. The free ends of each sort are $(1-p)c_0$. So
$$ K = \frac{p^2}{(1-p)^2}, \qquad p = \frac{\sqrt K}{1 + \sqrt K}. $$ {#eq:stg-closed}

*The length.* From $1 - p = 1/(1 + \sqrt K)$ follows
$$ X_\mathrm{n} = 1 + \sqrt K. $$ {#eq:stg-closed-length}
:::

The formula for $p$ is the one that Volume O2 found for a single ester (@der:acy-ester-share). Only the question is new.

::: example ex:stg-closed-ester (A polyester in a closed vessel)
For ethanoic acid and ethanol $K$ is 4. Say that the ends of our chains have the same number. Then $p = 2/3$, and the mean length is $1 + 2 = 3$ units.

With $K = 1$ it would be 2 units, and with $K = 100$ it would be 11. To have 100 units in a closed vessel, $K$ must be $99^2 = 9801$.
:::

A mean of three units after an endless wait: that is no plastic. The square root is hard. A constant that is a hundred times larger makes the chains only about ten times longer.

## How little water {#sec:stg-how-little}

The vessel must be open. The water leaves, and each time the equilibrium makes new links to replace it (@sec:far-two-thirds). How much water may be left for a wanted length?

Let $w$ be the water that is left, counted in molecules for each unit. In the vessel this is the same as water for each end of one sort at the start. The links are $p$ and the free ends of each sort are $1 - p$. So
$$ K = \frac{p\,w}{(1-p)^2}, \qquad w = \frac{K(1-p)^2}{p} = \frac{K}{X_\mathrm{n}(X_\mathrm{n}-1)}. $$ {#eq:stg-water-left}

For long chains this is nearly $K/X_\mathrm{n}^2$. Chains that are twice as long allow only a quarter of the water.

::: figure fig:stg-how-little-water {fig=m1-04-how-little-water width=1}
The water that may be left, for three values of $K$. Both scales go in factors of ten. The dots on the left mark the closed vessel, where all the water is still there. Computed.
:::

::: example ex:stg-how-dry (How dry must it be?)
A polyester shall have 100 units, and its ends have $K = 4$. How much water may be left in 1 kg of it?

*For each unit:* $w = 4/(100\times99) = 4.04\times10^{-4}$.

*In one kilogram.* With $M_0 = \qty{96.09}{g/mol}$ there are 10.41 mol of units. The water is $10.41\times4.04\times10^{-4} = 4.2\times10^{-3}$ mol, or 0.076 g.

*Compare.* When the kilogram was made from an acid and a diol, one water left for each unit. This is $10.41\times18.015 = \qty{187}{g}$. So of 187 g of water, all but 76 mg must go.
:::

This is a hard task for an engineer. At the start the water boils off by itself. At the end there are traces in a melt as thick as honey. They must travel through the melt to its surface, and there they must be taken away at once. So such a plant works with a pump at a very low pressure, and it spreads the melt in thin layers. The way out is short then.

The water sets the time, too. If the ends are fast and the water is slow, @eq:stg-line does not hold any more. Then the growth goes only as fast as the water leaves.

## A wet melt {#sec:stg-wet-melt}

The equation works in both directions. Take a finished polyester, melt it, and let it have some water. The water finds links and opens them. No mass is lost, and yet the plastic is ruined.

::: example ex:stg-damp-pellets (A little damp)
One kilogram of PET has a mean length of 200 units. It goes into a hot machine with 0.2 g of water in it, and all this water opens links. What is the new length?

*Before:* 10.41 mol of units in $10.41/200 = 0.0520$ mol of chains.

*Water:* $0.2/18.015 = 0.0111$ mol. Each molecule opens one link and makes one chain more.

*After:* $0.0520 + 0.0111 = 0.0631$ mol of chains, and $10.41/0.0631 = 165$ units.

Two parts of water in 10,000 parts of plastic have taken a sixth of the length.
:::

This is why a factory dries its pellets before it melts them. If too much water is in the melt, the chains are cut and the product is brittle [@wikipediapolyester2026]. A drink bottle does not have this trouble. It is cold, it is solid, and the water stands outside of the wall.

Nylon plays the same game with better cards. An amide holds together much better than an ester when water is there, so its $K$ is larger, and a little more water may stay. But it is not large enough for a closed vessel.

::: check chk:stg-water-must-leave
1. In a closed vessel the chains stop at a mean of 9 units. What is $K$?
2. The amount of water that is left falls to a quarter. What happens to a long mean length, if you wait for the new equilibrium?
3. A friend says: "The water boils away in the first ten minutes, so the water is no problem." What do you answer?
4. A closed vessel already holds some water at the start. Are the chains longer or shorter than $1 + \sqrt K$, and why?
:::
