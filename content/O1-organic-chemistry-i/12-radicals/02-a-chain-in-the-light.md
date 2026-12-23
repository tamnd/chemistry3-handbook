---
title: A Chain in the Light
---

Methane burns, and otherwise it does next to nothing. It has no pair to give and no poor place that a pair could go to. But when chlorine is mixed with it and light falls on the two gases, they react. Chloromethane and hydrogen chloride come out:
$$ \ce{CH4 + Cl2 -> CH3Cl + HCl}. $$

This is a reaction to read about and not one to do. Chlorine is a poisonous gas that harms the lungs [@njchlorine2015]. Bromine, which comes later in this chapter, burns the skin, and its vapour harms the lungs too [@njbromine2017]. A chain that gives off heat at every turn can also run away: the heat makes it faster, and the vessel can burst. So it belongs in a plant, in the hands of trained people.

The strange thing is the account of the light. For each photon that is taken in, *thousands* of molecules react [@reusch2023]. One photon cannot break a thousand bonds. So the light only makes the beginning. What does the rest?

## One photon, two atoms {#sec:rad-light}

Chlorine is a yellow-green gas. It has this colour because it takes violet and blue out of white light. A photon that a molecule takes in gives it all of its energy at once (@law:lin-photon). Is this enough to break the bond? @fig:rad-light shows what happens if it is, and the example after it has the numbers.

::: example ex:rad-split-chlorine
**Light against a bond.** *The bond in $\ce{Cl2}$ costs 242.6 kJ/mol, and the one in $\ce{Br2}$ costs 193 kJ/mol. What is the longest wavelength that can break each of them?*

*Solution.* By @eq:lin-photon and @eq:lin-factor, a photon of 1 nm would have 1239.84 eV, and a mole of such photons $1239.84 \times 96.485 = 119{,}600$ kJ. A wave that is $\lambda$ times as long has $\lambda$ times less energy in each photon. So divide by the bond energy, and you get the wavelength in nanometres. For chlorine it is $119{,}600/242.6 = 493$, a blue-green. For bromine it is $119{,}600/193 = 620$, an orange-red.

*Check.* The weaker bond needs the longer wave, as it should. And methane? Its C−H bond needs 272 nm, far in the ultraviolet. A lamp for a room gives no such light, so the methane stays whole.
:::

::: figure fig:rad-light {fig=o1-12-light-splits-chlorine width=1}
A photon goes in, and two chlorine atoms fly apart. Below, all colours to the left of the mark carry enough energy for the bond. Whether a molecule takes such a photon in is another question, and the colour of the gas answers it.
:::

Now there are two chlorine atoms in the gas, and each has a single electron. This is all that the light has to do.

## One in, one out {#sec:rad-wheel}

A chlorine atom meets a methane molecule. It takes a hydrogen atom, together with one electron of the C−H bond. That makes a pair for the new H−Cl bond. But the other electron of the old bond stays with carbon. A methyl radical is left.

Could it be otherwise? Count the electrons. The chlorine atom has an odd number of them, and methane has an even number. Together they are odd. Whatever comes out, you cannot sort an odd number into pairs. So when a radical meets a molecule that has only pairs, one electron must be left over. *One radical in, one radical out.*

The methyl radical now meets a chlorine molecule. It takes one of the two atoms, and by the same count another radical must be left. This time it is a chlorine atom. And with a chlorine atom the story began. @fig:rad-wheel draws the two steps as a wheel.

::: figure fig:rad-wheel {fig=o1-12-chain-as-a-wheel width=1}
One turn of the wheel. In step 1 methane goes in and hydrogen chloride comes out. In step 2 chlorine goes in and chloromethane comes out. Each step has three hooks: two electrons meet in the new bond, and one is left over.
:::

Read the figure slowly, because here most people make a mistake. They read the second chlorine atom as a new one, made by a new photon. No light was needed for it. The atom came out of the *molecule* that the methyl radical had met. The first atom is gone, into hydrogen chloride, and the second one has its place. For the chain they are the same: one chlorine atom at the start of the turn, one at the end.

@fig:rad-turns counts this. With each turn one methane and one chlorine go away, and one hydrogen chloride and one chloromethane come. The number of radicals does not change.

::: figure fig:rad-turns {fig=o1-12-turn-the-wheel width=1 interactive=turn-the-wheel}
One box after 0, 1, 2 and 3 turns. The places of the particles are chosen by chance. Look for the single chlorine atom in each box.
:::

::: definition def:rad-chain-reaction {lean="none: a definition, with nothing to prove"}
**Chain reaction.** A **chain reaction** is a reaction in which a reactive particle, here a radical, is used up in one step and made again in a later one, so that the steps repeat. It has three kinds of steps:

- the *start* (initiation) makes radicals from molecules;
- the *turn* (propagation) has a radical on both sides of the arrow;
- the *end* (termination) makes molecules from two radicals.
:::

You can tell the three kinds without any memory. Count the radicals on both sides of the arrow. In a start the number goes from 0 to 2, in a turn it stays 1, and in an end it falls from 2 to 0.

## How does it stop? {#sec:rad-ends}

If each turn gives the radical back, why does one photon not use up the whole flask? Two radicals can meet. Then their single electrons make a pair, and nothing is left over that could go on. @fig:rad-three-ways has the three cases.

::: figure fig:rad-three-ways {fig=o1-12-three-ways-to-end width=1}
Two radicals meet, and two chains end. The hooks meet in the middle, where the new bond will be.
:::

The third case is a good witness. Where does the ethane come from, if you begin with methane and chlorine? No step of the wheel makes it. A small amount of it in the product shows that methyl radicals were there and met each other.

Such a meeting costs no bond, so there is no hill to climb. Only the energy of the new bond must go somewhere. Two chlorine atoms in a gas need the wall or a third particle for that, or they fly apart again. But two radicals seldom meet at all. At each moment there are few of them among a great many molecules. So the wheel turns thousands of times before two radicals meet.

This also shows how you can stop a chain on purpose. You do not have to catch all the molecules. You have to catch a few radicals. Section 12.5 begins with this thought.

## The account of one turn {#sec:rad-account}

Which of the two steps is the hard one? The bond energies tell it.

::: example ex:rad-first-step
**The first step.** *A chlorine atom takes a hydrogen atom from methane. Does this step cost energy, or does it give energy? And what if the hydrogen is on a tertiary carbon atom? What changes with a bromine atom?*

*Solution.* The C−H bond breaks and the H−X bond is made. So the step costs the first bond energy less the second one. In kJ/mol:

| | methane, 439 | tertiary, 404 |
|---|---|---|
| chlorine, H−Cl 432 | $439 - 432 = +7$ | $404 - 432 = -28$ |
| bromine, H−Br 366 | $439 - 366 = +73$ | $404 - 366 = +38$ |

*Check.* Each column has the same C−H bond, so the two rows must differ by $432 - 366 = 66$ in both columns. They do. With chlorine the step is level or goes down. With bromine it climbs each time.
:::

In the second step the methyl radical breaks a Cl−Cl bond (243) and makes a C−Cl bond (350). This gives $243 - 350 = \qty{-107}{kJ/mol}$. Add the two steps, and you get $7 - 107 = \qty{-100}{kJ/mol}$ for one turn.

::: derivation der:rad-turns-add-up (The two steps add up) {lean="none: Hess's law for the two steps; the numbers are measured"}
Add the two turning steps, and the radicals cancel. What is left is the equation of the whole reaction. So its heat is the sum of the heats of the two steps:
$$ \Delta H = \underbrace{D(\ce{C-H}) - D(\ce{H-X})}_{\text{step 1}} + \underbrace{D(\ce{X-X}) - D(\ce{C-X})}_{\text{step 2}}, $$ {#eq:rad-turns-add-up}
where $D$ is the bond energy and X the halogen.
:::

This is Hess's law (@law:hea-hess) for a wheel. The photon does not stand in the sum. It paid 242.6 kJ/mol for two chains, and when they end, this energy comes out again. With thousands of turns for one start, nobody would notice it in the heat. @fig:rad-account draws the whole turn.

::: figure fig:rad-account {fig=o1-12-account-of-a-turn width=1}
The energy along one turn, in kJ/mol. The first pass has a height of 17 [@malik2026]. The second pass is drawn low, and it is not a measurement. The three levels come from bond energies.
:::

The figure tells you what a chain needs. No step may climb far, or the radical waits there and meets another radical before it can go on. Here the way goes 7 up and then 107 down. The first pass is low, and behind the second one there is no way back.

## Why it does not stop at one {#sec:rad-more}

Chloromethane has three more hydrogen atoms. A chlorine atom does not know that it should spare them. So dichloromethane, trichloromethane and tetrachloromethane come too. All four are poisonous, and leaks of chloromethane from refrigerators killed people in 1928 and 1929 [@wikipediachloromethane2026]. How much of each?

Take the simplest model: every C−H bond in the gas has the same chance, no matter which molecule it is in. @fig:rad-four-chlorines shows what comes out for four amounts of chlorine.

::: figure fig:rad-four-chlorines {fig=o1-12-four-chlorines-in-turn width=1}
Methane and its four chlorides, computed with pure chance. The number on the left says how many chlorine atoms have gone into the molecules for each carbon atom. This is a model and not an experiment, because in truth the C−H bonds of the five molecules are not alike.
:::

Look at the row with one chlorine atom for each carbon. You might have hoped for chloromethane and nothing else. The model gives 42 % of it, and nearly a third of the methane is not touched. Chance does not share out fairly. In the first row there is much more methane than chlorine. Few molecules are hit there, and still fewer are hit twice. With plenty of methane, most of what is made is chloromethane.

::: check chk:rad-kind-of-step
1. @fig:rad-check-kind has six steps with bromine and ethane. Count the radicals and say of each step whether it is a start, a turn or an end.
2. Which two of the six steps make one full turn? Add them, and write the equation of the whole.
3. Step F undoes one of the other steps. Which one? What does it do to the chain when much hydrogen bromide has collected?
4. In the row "1" of @fig:rad-four-chlorines, which share of the molecules *with* chlorine is chloromethane?
:::

::: figure fig:rad-check-kind {fig=o1-12-check-which-kind-of-step width=1}
Six steps for the check questions.
:::
