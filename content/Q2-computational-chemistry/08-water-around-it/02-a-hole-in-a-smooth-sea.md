---
title: A hole in a smooth sea
---

Ethanol is not a ball, and its charge does not sit in the middle. In this section you see what a program does with a real molecule in a smooth liquid. At the end you can read the two parts of the energy that it prints, and say where each one comes from.

## A molecule is no ball {#sec:sur-hole}

A program cannot put ethanol into the formula of Born. Ethanol has no charge as a whole, so the formula gives zero. Yet ethanol goes into water with a gain of 20.9 kJ/mol [@freesolvfile2017]. (Ethanol is a liquid that catches fire easily [@cameoethanol2026].) It has places with more electrons and places with fewer, and water answers to each of them.

So the program needs a hole with the shape of the molecule. The usual recipe is plain. Put a ball around each nucleus, with a radius that depends on the element. Where two balls overlap, the wall between them is taken away. What stays is one hole with bumps.

::: figure fig:sur-hole-of-a-molecule {fig=q2-08-hole-of-a-molecule width=1 interactive=hole-of-a-molecule}
Ethanol and its hole. Nine balls overlap, and the smooth liquid begins at the wall that is left. Turn it: the bumps of the hydrogen atoms are small, and the oxygen atom is close under the wall.
:::

The radii are again chosen numbers, as in @sec:sur-radius. The model SMD takes 120 pm for hydrogen, 152 pm for oxygen and 185 pm for carbon in water [@marenich2009; @sun2026]. They were turned until many computed energies agreed with measured ones.

::: example ex:sur-hole (How large is the hole of ethanol?)
*Nine balls with these radii overlap. How much room does the hole take, and how much of the walls is left?*

*Add the balls first.* Two of carbon, one of oxygen, six of hydrogen: $2 \times 0.0265 + 0.0147 + 6 \times 0.0072 = \qty{0.111}{nm^3}$.

*Now count each place once.* This is a task for a computer: throw points into a box and count those that lie in at least one ball. It gives 0.057 nm³, half of the sum. Of the walls of the nine balls, 36 percent is left.

*Compare.* One mole of such holes takes 34 cm³. One mole of liquid ethanol takes 58 cm³. Molecules in a liquid leave gaps between them, so the hole has to be smaller.
:::

::: definition def:sur-continuum (Continuum solvation) {concept=continuum-solvation lean="none: a definition, with nothing to prove"}
In **continuum solvation** the solvent has no molecules. It is a smooth body with a relative permittivity $\varepsilon_\mathrm{r}$ that fills all space outside a hole. The molecule sits in the hole and is computed as before, and the charges of the molecule and the answer of the body act on each other.
:::

You also meet the names *implicit solvent* and *PCM*, for polarizable continuum model. SMD is one of this family, and the D stands for density: the model takes the whole cloud of the molecule, and not one charge for each atom [@marenich2009].

## The answer sits on the wall {#sec:sur-wall}

A smooth body fills all space outside. How can a program store that? It does not have to. Far from the wall, each small piece of the body has as much plus as minus. Only at the wall does one kind stick out. In front of the oxygen atom of ethanol, where the molecule is negative, the wall gets a positive charge. In front of the hydrogen atom of the O-H group it gets a negative one. Physics says that these charges on the wall act on the molecule in the same way as the whole body does.

::: figure fig:sur-charges-on-the-wall {fig=q2-08-charges-on-the-wall width=1}
The wall around ethanol with the charge that a smooth water puts there, computed with B3LYP/6-31G\* and the model PCM. {{WALLREAD}}
:::

So the program covers the wall with points and gives each point a charge. PySCF begins with 302 points on each ball [@sun2026]. For ethanol that makes 2718, and the points that lie inside a neighbour are thrown away. About a thousand are left, and a thousand numbers are cheap.

::: example ex:sur-wall (The wall around a ball)
*A chloride ion with a radius of 181 pm sits in smooth water. Which charge does the wall carry, and which energy do you get from it?*

*The charge.* Far outside, a charge in water acts 78.4 times weaker than in empty space. So the ion and the wall together must look like $-1/78.4$. The wall has the rest, $+(1 - 1/78.4) = +0.987$ elementary charges, spread evenly.

*The pull.* The ion in the middle and the charge on the wall are 181 pm apart. That gives
$$ -1389.4 \times 0.987 \times \frac{100}{181} = \qty{-757.8}{kJ/mol}. $$

*The bill.* This is twice what @ex:sur-chloride gave. The wall got its charge only because the water molecules turned, and to turn them costs energy too. The bill is half of the pull. What is left is −378.9 kJ/mol, as before.
:::

The half is general. In every model of this kind the gain is one half of the pull between the molecule and the wall, because the other half was spent to make the answer. Remember the first half of this chapter, the one of @der:sur-born. It is the same half, seen from the liquid.

## The cloud answers back {#sec:sur-answer}

There is a circle hidden here. The cloud of the molecule makes the charges on the wall. These charges pull on the cloud, so the cloud moves. Then the wall has to change too. You know what a program does with a circle: it walks around until nothing changes.

::: algorithm alg:sur-circle (A molecule in a smooth body)
1. **Cut the hole.** Put a ball around each nucleus, take the wall of what is left, and cover it with points.
2. **Start.** Take the cloud of the molecule in the gas.
3. **Ask the wall.** From the nuclei and the cloud, compute the field at each point and the charge that the body puts there.
4. **Move the cloud.** Solve for the orbitals again, with the pull of the charges on the wall added.
5. **Compare.** Has the energy changed by more than you allow? Then go back to step 3 with the new cloud.
6. **Pay.** Take off half of the pull between the molecule and the wall. Compare the energy with that of the gas.
:::

Each round of a normal calculation has steps like these already, and the wall is a small part of the work. That is why this model became so common. It costs little more than the gas.

What does the cloud do? Look at acetone, with its $\ce{C=O}$ double bond. (Acetone is a liquid that catches fire easily [@pubchemacetone2026].)

::: figure fig:sur-density-answers {fig=q2-08-density-answers width=1}
Acetone, and what a smooth water does to its cloud: the cloud in the body minus the cloud in the gas, in the plane of the four heavy atoms. B3LYP/6-31G\*, model PCM. {{DENREAD}}
:::

The oxygen atom had a small surplus of electrons in the gas. The wall in front of it turned positive, and that draws more electrons to the oxygen atom. So the molecule is more polar in water than in the gas. The body is more strongly polarized by the more polar molecule, and both together settle at a new balance.

::: figure fig:sur-dipole-grows {fig=q2-08-dipole-grows width=1}
Computed dipole moments of six molecules, in the gas and in a smooth water. B3LYP/6-31G\*, model PCM. {{DIPREAD}}
:::

{{DIPTEXT}}

This is why a table of charges for a molecule in a gas is not a table for the same molecule in water. Chapter 9 needs that, because a force field has *one* set of charges for all places.

## What the wall leaves out {#sec:sur-first-layer}

Now take methane. (It is a gas that burns [@ukhsamethane2026].) It has no dipole moment, and its electrons are spread almost evenly. The wall finds next to nothing to answer to, so the electric part of its energy is almost zero: {{METHELEC}}. But the measured value is not zero. It is +8.4 kJ/mol [@freesolvfile2017]. Methane does not like to be in water, and the electric model does not know why.

Three things are missing, and none of them is about $\varepsilon_\mathrm{r}$.

- **The hole costs.** Water molecules hold on to each other. To make room, you must pull some of them apart or force them into a narrower order. This pushes the energy up.
- **The pull of all matter.** The electrons of the molecule and those of the nearest water molecules pull on each other, as in @sec:ipr-more-than-field and in Chapter 3. This pushes the energy down.
- **The first layer is no smooth body.** Hydrogen bonds point in a direction. The molecules of the first layer lie in an order that no permittivity describes.

All three happen at the wall or close to it. So a model adds them up in the cheapest way: a number for each kind of atom, times the area that this atom shows to the liquid. In SMD these numbers were fitted. Nobody computed them from the laws of physics.

::: law law:sur-two-parts (Two parts of one sum) {lean="none: it says how the models are built"}
A computed energy of hydration has two parts. The *electric part* comes from the charges of the molecule and the answer of a smooth body. The *first-layer part* stands for the hole, the pull at short distance and the order of the nearest molecules. The first is computed from the cloud, the second is fitted to measured values.
:::

::: figure fig:sur-two-parts-of-the-sum {fig=q2-08-two-parts-of-the-sum width=1}
The two parts for ten molecules with SMD and B3LYP/6-31G\*. {{TWOREAD}}
:::

| Molecule | Electric part | First-layer part | Sum |
| --- | --- | --- | --- |
{{TWOROWS}}

The numbers are in kJ/mol, with SMD and B3LYP/6-31G\*. {{TWOTEXT}}

The second part has a price that you should know. SMD was fitted to 2821 measured values, and 2346 of them belong to 318 neutral molecules [@marenich2009]. So when it hits the measured value of a small alcohol, it may have met that alcohol before. That is a good reason to use it for another alcohol. It is no test of the physics.

## Three ways to put a molecule into water {#sec:sur-three-ways}

A smooth body is one of three ways. You can also put a few real water molecules around the ion and compute them all with the same quantum method. Or you can fill a whole box with water molecules, let them move, and take an average.

::: figure fig:sur-three-ways {fig=q2-08-three-ways-to-put-water width=1}
The same ion in three kinds of water. Left: a smooth body. Middle: a few molecules, with the smooth body outside. Right: a box full of molecules that move.
:::

The left way asks one question of the water: how strongly does it answer a field? The middle way also knows about hydrogen bonds, but only for the molecules that you put there, and you must choose their places. The right way knows most and costs most. @sec:sur-hydrogen-bond-lost goes the middle way, and Q5 goes the right one.

::: figure fig:sur-check-name-the-part {fig=q2-08-check-name-the-part width=1}
Six sentences about a molecule in water. Each one belongs to the electric part, to the first-layer part, or to neither.
:::

::: check chk:a-hole-in-a-smooth-sea
1. Sort the six sentences of @fig:sur-check-name-the-part.
2. What is the sum of all charges on the wall around ethanol? And around a sodium ion?
3. A program finds a pull of −64 kJ/mol between a molecule and its wall. How large is the electric part of the gain, if the cloud did not move?
4. Methane and butane both have an electric part near zero. Why is the measured value positive for both?
5. A friend sets $\varepsilon_\mathrm{r} = 1$ in the electric part and leaves the first-layer part as it is. Which molecules of @fig:sur-two-parts-of-the-sum hardly change?
:::
