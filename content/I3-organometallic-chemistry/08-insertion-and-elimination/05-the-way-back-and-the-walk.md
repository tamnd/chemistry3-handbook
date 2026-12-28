---
title: The Way Back and the Walk
---

You have a film of four frames in your hands. Put it into the projector the other way round.

## The film backwards {#sec:mig-backwards}

::: figure fig:mig-backwards {fig=i3-08-film-backwards width=1}
From right to left a hydrogen atom walks to an alkene. From left to right an ethyl group gives a hydrogen atom to the metal, and ethene stays. The same frames, in the same plane.
:::

Read the figure from the left. An ethyl group sits on the metal, and beside it a place is empty. The second carbon atom bends towards the metal. One of its hydrogen atoms comes near the empty place. Four atoms stand in one plane, a bond opens here and a bond forms there. Then the hydrogen atom sits on the metal, and next to it lies ethene.

Chemists count the carbon atoms from the metal with Greek letters. The one that holds the metal is alpha, the next one is beta. The hydrogen atom that leaves sits on the second one. So people call it a beta hydrogen, and the step has its name from it.

::: definition def:mig-beta-elimination (Beta elimination) {lean="none: a name for a step, with nothing to prove"}
In a **beta elimination** a carbon group on a metal gives a hydrogen atom from its second carbon atom to an empty place of the metal, *cis* to itself. A hydrogen atom and an alkene sit on the metal afterwards. The count grows by two, the oxidation number stays, and one more place is taken.
:::

There is no need to learn a second reaction. By the law of the way back (@law:evi-way-back) everything that you know about the insertion holds here too: four atoms, one plane, one side. You can say what the step needs by asking what the insertion leaves behind.

*A hydrogen atom on the second carbon atom.* The insertion puts it there.

*An empty place beside the group.* The insertion leaves it empty.

*Metal and hydrogen atom on the same side.* The insertion brings them to one face.

In organic chemistry you have met another elimination, with a base (@def:eli-antiperiplanar). There the two partners leave from *opposite* sides. Here they leave from the *same* side, because the one takes the other along. When both ways are open, the double bond that comes out tells which of them was used.

## Who cannot go back {#sec:mig-cannot}

If one of the three things is missing, the way back is closed.

A *methyl* group has no second carbon atom. A *neopentyl* group, $\ce{CH2C(CH3)3}$, has one, but it holds three methyl groups and no hydrogen atom [@wikipediabetahydride2026]. In a *benzyl* group, $\ce{CH2C6H5}$, the second carbon atom belongs to the ring and has no hydrogen atom either. And a group on a metal with 18 electrons has no empty place, unless a neighbour leaves first.

What if the hydrogen atom is there, but cannot come near? In a ring of the metal and four carbon atoms each second carbon atom has two hydrogen atoms. But the ring holds them away from the metal. To come into one plane with the metal, the ring would have to fold on itself. By this argument such a ring should live longer than a complex with two open chains, and you can hold it against measurements.

So a chemist who wants a metal alkyl that stays has a short list: methyl, benzyl, neopentyl. When you meet one of these three in a paper, ask whether it was chosen for this reason.

::: figure fig:mig-check-stops {fig=i3-08-check-where-it-stops width=1}
For @chk:mig-where-it-stops. Four alkyls of a metal.
:::

There is a state between the frames. The second carbon atom has bent over, the hydrogen atom touches the empty place, and nothing breaks. B. Burger, J. Bercaw and others measured how fast ethene goes into three scandium alkyls at −80 °C [@burger1990]. The rate constants were $8.1 \times 10^{-4}$ for methyl, $4.4 \times 10^{-4}$ for ethyl and $6.1 \times 10^{-3}$ L mol⁻¹ s⁻¹ for propyl. Why is ethyl the slowest of the three, 14 times slower than propyl? The authors say that the hydrogen atoms of its second carbon atom lean over and hold the metal. The place that ethene needs is not fully empty. It has a foot in the door.

## Which way wins? {#sec:mig-which-way}

Both ways are open, so the question is where the balance lies. Look at the pieces. In the insertion two particles become one, if the alkene comes from outside. One double bond becomes a single one, and a new bond between carbon and hydrogen appears. So heat is given off, and the freedom of one particle is lost. The free energy is $\Delta G = \Delta H - T\,\Delta S$, and both terms on the right count against each other.

::: figure fig:mig-which-way {fig=i3-08-which-way-wins width=1}
Computed lines for three heats that we chose, all with $\Delta S = -130$ J mol⁻¹ K⁻¹. Below zero insertion wins, above zero elimination. The pressure of the alkene is 1 bar.
:::

At the point where a line crosses zero, both are equal, and $T = \Delta H/\Delta S$. For −40 kJ/mol this is $40{,}000/130 = 308$ K, for −60 it is 462 K, for −80 it is 615 K.

Where does −130 come from? From a reaction that has the same number of particles: two ethene become but-1-ene, as gases at 25 °C. From the tables of the National Bureau of Standards we get $\Delta H = -103$ kJ/mol and $\Delta S = -131$ J mol⁻¹ K⁻¹ [@kilpatrick1946]. This is also nearly what a chain gains when one more ethene goes in. There the two ways are equal only near $103{,}400/131 = 790$ K, that is above 500 °C. A chain that grows has a lot of heat behind it.

Three sentences follow, and none of them needs a new number.

*Hot helps the way back.* The term $T\,\Delta S$ grows, and it is on the side of the many particles.

*More alkene helps the way there.* It is a partner in the balance, as in each equilibrium (@eq:far-gibbs-quotient).

*An alkene that leaves ends the matter.* When the alkene goes away from the metal and out of the flask, nothing can walk back.

## A metal goes for a walk {#sec:mig-walk}

Now comes the best part. Hydrogen goes in, and hydrogen comes out. But it need not be *the same* hydrogen atom.

::: figure fig:mig-walks {fig=i3-08-metal-walks width=1 interactive=metal-walks}
Hex-1-ene and a metal with a hydrogen atom. In frame 2 the metal sits on carbon atom 2 and has beta hydrogen atoms on *both* sides of it, on 1 and on 3. In the moving form you take the metal along the whole chain, step by step.
:::

Put a hydrogen atom on carbon atom 1 of hex-1-ene. The metal is on 2. Now the way back has a choice. If it takes a hydrogen atom from 1, everything is as before. If it takes one from 3, the double bond lies between 2 and 3. It has moved by one place. Let the hydrogen atom go in again, this time on 2, and the metal is on 3. And so on.

The metal walks along the chain, step by step, and never lets go of it. This is called *chain walking*.

::: definition def:mig-chain-walking (Chain walking) {lean="none: a name for a repeated step"}
In *chain walking* a metal moves along a carbon chain by turns of beta elimination and insertion. In each turn the hydrogen atom goes back to the other carbon atom of the double bond, and the metal ends up one place further.
:::

::: example ex:mig-where-the-double-bond-goes (Where the double bond goes)
*The question.* A metal with a hydrogen atom meets hex-1-ene. Which other alkenes can appear, and after how many steps?

*Metal on 1.* Its only beta hydrogen atoms are on 2. The way back gives hex-1-ene again. A dead end, but no harm is done.

*Metal on 2.* Beta hydrogen atoms on 1 and 3: hex-1-ene or hex-2-ene.

*Metal on 3.* Beta hydrogen atoms on 2 and 4: hex-2-ene or hex-3-ene.

*Metal on 4.* Turn the chain round, and 4 becomes 3. Nothing new.

So one step gives hex-2-ene and two steps give hex-3-ene. Each of them has two forms, *E* and *Z* (@def:han-e-z). With hex-1-ene that is five alkenes, four of them new, and no more. The chain cannot branch in this way, because the metal moves and the carbon atoms do not.
:::

A walk is not the only way to move a double bond. There is a second one, in which the metal takes a hydrogen atom from the carbon atom beside the double bond and holds three carbon atoms for a moment [@turczel2026]. The product can be the same. So to say "the metal walks" one needs a test.

::: figure fig:mig-scrambles {fig=i3-08-heavy-hydrogen-scrambles width=1}
What a mark would tell. If the metal visits once, the heavy hydrogen atom stays near the place where it went in. If it walks up and down many times, a little of it is found on each carbon atom. A drawing of the idea, not a measurement.
:::

## Where does the walk end? {#sec:mig-end}

If the metal walks long enough, it forgets where it began. Then only the free energies of the five alkenes decide. They are in a table from 1946. As gases at 25 °C the authors give 20.80 kcal/mol for hex-1-ene, 19.18 and 18.46 for *Z* and *E* of hex-2-ene, and 19.66 and 18.86 for *Z* and *E* of hex-3-ene [@kilpatrick1946]. A part of these numbers was estimated by them from smaller alkenes.

The share of each goes with $e^{-G/RT}$, with $RT = 0.5925$ kcal/mol (@eq:far-gibbs-constant). Take (*E*)-hex-2-ene as 1. Hex-1-ene lies 2.34 kcal/mol higher, so it has $e^{-2.34/0.5925} = 0.019$.

::: figure fig:mig-mixture {fig=i3-08-mixture-at-the-end width=1}
Computed from the table of 1946, for gases at 25 °C: the mixture at the end of a long walk.
:::

Look at what the walk does with a pure substance. You put in hex-1-ene, and at the end one percent of it is left. All five alkenes swim in one flask. If you want a product with the double bond at the end, a metal that walks works against you.

But a walk can also be put to work. In some catalysts for plastics the metal walks back into the chain that it is growing, and then the next ethene goes in there. A branch appears, from ethene and nothing else [@wikipediachainwalking2025]. And if somebody waits at the end of the chain and catches only the form with the metal on carbon atom 1, then even the one percent can be drawn out of the mixture, bit by bit, while the walk makes it again. An open article of 2026 has such examples [@turczel2026]. The metal does not know where it should go. The trap decides.

::: check chk:mig-where-it-stops
1. Which of A, B, C and D can do a beta elimination as they stand? Say for each of the others what is missing.
2. What does the one that can do it become?
3. What would have to happen first for D?
4. In a long walk along pent-1-ene, which alkenes can appear?
:::
