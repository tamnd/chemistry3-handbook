---
title: The field around
---

Many papers have a picture of a molecule like a soap bubble, red on one side and blue on the other. A reader sees it and says: "Here is the negative side, and there it will react." The first half of this sentence can be checked. How about the second?

## What the colour means {#sec:chg-colour}

Bring a tiny positive charge from far away to a place near the molecule. The nuclei push it, and the cloud pulls it. The energy that it has there, for each unit of charge, is the potential.

::: law law:chg-potential (The potential of a molecule) {evidence=lab:chg-dipole-by-three lean="none: the law of Coulomb, added up over nuclei and the cloud"}
At the place $\mathbf r$ the **electrostatic potential** of a molecule is, in atomic units,
$$ V(\mathbf r) = \sum_\mathrm A\frac{Z_\mathrm A}{|\mathbf r-\mathbf R_\mathrm A|} - \int\frac{\rho(\mathbf r')}{|\mathbf r-\mathbf r'|}\,\mathrm dV'. $$ {#eq:chg-potential}
It holds for the cloud as it is, before the charge has moved it.
:::

There is no atom in this formula that owns electrons, so no fence is needed. The potential belongs in the left box of @fig:chg-boxes, together with the dipole moment. We give it in kJ/mol for a charge of one $e$. If the number is −100, a charge of $+1\,e$ would have an energy of −100 kJ/mol at this place, as long as the cloud stays as it is.

::: example ex:chg-both-sides (Two sides of water)
*How large is the potential 300 pm from the oxygen atom, on the side of the lone pairs and on the side of the hydrogen atoms? Take the three charges of @ex:chg-water-from-three for the gas.*

*A charge at a distance.* Two charges of one $e$ at the distance $r$ have the energy $1389.4/r$ kJ/mol, with $r$ in units of 100 pm.

*The side of the lone pairs.* Oxygen is 3.00 units away and each hydrogen atom 3.67. So
$$ V = 1389.4\left(\frac{-0.658}{3.00} + \frac{2\cdot0.329}{3.67}\right) = -55.6. $$

*The other side.* Now the hydrogen atoms are nearer, 2.53 units, and $V = +56.6$ kJ/mol.

*Check.* The two sides are nearly mirror images, as for one arrow. And the numbers are small beside a single charge of $1\,e$, which gives 463 kJ/mol at this distance. The plus and the minus of a neutral molecule nearly cancel, and only the rest is felt outside.
:::

A picture on paper needs a surface on which the colour can be painted. Usually it is the place where the density has a small value, such as 0.001 electrons per cubic bohr. We call it a *wall*. For a molecule in a gas it lies about where a neighbour is held up.

::: figure fig:chg-wall {fig=q2-11-colour-on-the-wall width=1}
The potential on the wall of water, methanol and formaldehyde, B3LYP/def2-TZVP. The wall is where the density is 0.001 atomic units. All three have the same scale, in kJ/mol for a charge of $+1\,e$.
:::

@fig:chg-wall has three molecules with one scale. @@walltext@@

## Two choices behind each picture {#sec:chg-two-choices}

The potential is a number of nature. The picture has two choices in it. The first is the scale. @fig:chg-scale has the same molecule three times, with the same data. On the left nothing seems to happen. On the right the molecule looks like a battery.

::: figure fig:chg-scale {fig=q2-11-scale-changes-the-story width=1}
One molecule, one calculation, three scales. Only the numbers beside the colours tell you that the pictures agree.
:::

Many pictures in papers have no scale at all, or each molecule has a scale of its own. Then a red place in one picture and a red place in the other say nothing about each other.

The second choice is the wall. Further out all potentials get weaker. Go in, and they grow (@fig:chg-two-walls). @@twowalls@@

::: figure fig:chg-two-walls {fig=q2-11-wall-changes-the-colour width=1}
Water with the same scale on two walls, at densities of 0.002 and 0.001 atomic units.
:::

So a picture needs four names: the method, the set, the wall and the scale. If one is missing, look at the shape and leave the colours alone.

## What a red place tells {#sec:chg-red-place}

@fig:chg-partner shows two water molecules that meet. The hydrogen atom of one, a blue place, turns to the red side of the other. Here the picture works well. From far away the potential is nearly all that a neighbour feels, so it tells how the two turn to each other when they come.

::: figure fig:chg-partner {fig=q2-11-where-a-partner-comes width=1}
Two water molecules. Left: far apart, the colours show how they turn. Right: near each other, where the two walls touch. There the push of the clouds sets the distance, and no colour shows it.
:::

And here is what the colours leave out.

- *The push.* When two clouds overlap, the energy rises steeply, because equal spins keep apart. The potential of one molecule knows nothing about this.
- *The answer of the cloud.* The formula has the cloud as it is without a neighbour. A charge that comes near pulls it out of shape. Soft clouds, as those of large atoms, give way a lot.
- *Everything after the first step.* In a reaction bonds break and new ones form. The energy of the pass between them is not in the picture (O3 has the maps for this).

So the honest sentence is: "A positive partner will first be drawn to this side." The sentence "it reacts here" needs a calculation of the way, or an experiment.

::: check chk:chg-read-colours
@fig:chg-check-colours has two molecules, each with its own scale.

1. Which molecule has the place with the lowest potential?
2. A sodium ion comes near each of them. To which place does it turn?
3. What does the picture say about the speed of a reaction at these places?
:::

::: figure fig:chg-check-colours {fig=q2-11-check-read-the-colours width=1}
Two molecules and two scales. B3LYP/def2-TZVP, wall at 0.001 atomic units.
:::
