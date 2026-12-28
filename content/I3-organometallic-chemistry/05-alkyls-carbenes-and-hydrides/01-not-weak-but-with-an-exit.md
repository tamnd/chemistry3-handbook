---
title: Not Weak, but with an Exit
---

A house has lost its people. Were the walls bad, or was a door open? You can look at the walls, or you can look for the door. For a hundred years people looked at the walls.

::: figure fig:mca-sentence {fig=i3-05-wrong-sentence-with-date width=1}
The same bond in five sentences, from 1848 to 1973. All five are from one lecture and one page [@wilkinson1973; @wikipediadiethylzinc2026].
:::

::: definition def:mca-metal-alkyl (Metal alkyl) {lean="none: a definition, with nothing to prove"}
A *metal alkyl* is a molecule or ion in which a metal holds a carbon atom that has only single bonds. In the count with neutral pieces each alkyl group brings 1 electron. In the count with ions it brings 2, and it has a charge of −1.
:::

## How strong is it? {#sec:mca-strength}

Let us look at the walls first, with numbers. The tables of the National Institute of Standards and Technology have the heat of formation of some alkyls in the gas [@nistwebbookalkyls2026]. From it you can compute what it costs to take the molecule apart into atoms of the metal and free methyl groups. Divide by the number of methyl groups, and you have the mean energy of one bond.

For tungsten: a gas of tungsten atoms has 851 kJ/mol, six methyl groups have $6 \times 145.7$, and the molecule has $775 \pm 36$.

$$\frac{851 + 6 \times 145.7 - 775}{6} = 158 \pm 6 \text{ kJ/mol}$$

::: figure fig:mca-strengths {fig=i3-05-bond-strengths-measured width=1}
The mean energy of a bond from an atom to a methyl group, computed here from the heats of formation of the gases [@nistwebbookalkyls2026]. On the right stands what happens to the substance.
:::

Look at two lines of @fig:mca-strengths, tungsten and lead. The numbers are 158 and 160. Nobody could call them different, because the first one has an error of 6. Now look at the right side. Tetramethyllead is a liquid that boils at 110 °C [@wikipediatetramethyllead2026], and one can boil it without breaking it [@wilkinson1973]. Hexamethyltungsten gives off methane at room temperature [@wikipediahexamethyltungsten2025].

Equal bonds, different fates. So the strength of the bond cannot be what makes the difference.

Titanium tells the same story in another way. $\ce{Ti(CH3)4}$ falls apart above about −70 °C. But the light that its bonds swallow says that they are about as stiff as those of the tetramethyls of silicon, germanium, tin and lead [@wilkinson1973].

Read the figure honestly. It does not say that the bond is *strong*. 158 is a small number. A bond from silicon to a methyl group has twice as much. It says that a weak bond and a short life are not the same thing.

## The valley and the wall {#sec:mca-valley}

You know this from I2 and from the kinetics of P4. A valley has a depth, and it has a wall at its side. The depth tells what it costs to leave for good. The wall tells how long it takes to get out.

::: figure fig:mca-valley {fig=i3-05-valley-and-wall width=1}
Two valleys of the same depth. On the left the only way out is over the edge: the bond breaks, and two pieces fly apart. On the right somebody has cut a pass, and the way goes down to other molecules. The drawing is a sketch without numbers.
:::

To tear a bond to a metal means that you climb the full depth. That is the left picture. A molecule in the right picture never climbs that high. It breaks one bond and makes another *at the same time*, and in the end it lies lower than before.

So the old sentence had a true half. The alkyls did fall apart. What was wrong is the word *because*. The question for this whole chapter is: *where is the pass?*

## The hydrogen on the second carbon {#sec:mca-beta}

Someone who looks for a door asks first what came out of it. Take copper with a butyl group. What comes out is butene. The chain has lost a hydrogen atom, and it has a double bond that was not there before [@wilkinson1973]. The hydrogen went to the metal.

Which hydrogen? We need names for the places. The carbon atom on the metal is the *alpha* carbon, and the next one is the *beta* carbon. A hydrogen atom has the name of its carbon.

::: figure fig:mca-beta {fig=i3-05-beta-hydrogen-shown width=1}
Four alkyl groups on a metal M. The beta hydrogens are filled. Methyl has no second carbon atom. In the group with three methyl groups at its beta carbon, all the hydrogens are one step too far away.
:::

An alkene needs a double bond between two neighbours. The metal is on the alpha carbon, and it will leave. So the other carbon atom of the double bond must be the beta carbon, and this one must give something away too. It gives a hydrogen atom.

A comparison shows it best. Two copper compounds were made as alike as possible. One had a chain with beta hydrogens, $\ce{-CH2CH2CH2CH3}$. The other one had none, for its beta carbon holds two methyl groups and a ring: $\ce{-CH2C(CH3)2C6H5}$. The first one gave an alkene. The second one fell apart too, but by another way: the bond broke in the middle, and [[radical>|radicals]] came out [@wilkinson1973]. No beta hydrogen, no alkene.

## What the exit needs {#sec:mca-needs}

A hydrogen on the right carbon is not enough. Before the step the chain uses one place at the metal. After it there are two neighbours: the hydrogen atom and the held alkene. So a second place has to be there, and it has to lie *beside* the first one. And the hydrogen has to reach the metal. It can do this when metal, alpha carbon, beta carbon and hydrogen lie in one plane, with the hydrogen on the side of the metal.

::: figure fig:mca-needs {fig=i3-05-three-things-it-needs width=1}
Three things at once: a beta hydrogen, an empty place beside the chain (the dashed square with the word "empty"), and four atoms in one plane. Take one away, and the exit is closed.
:::

::: law law:mca-three-exits (What the exit needs) {lean="none: a habit found in many compounds, with other ways out beside it"}
An alkyl can leave a metal as an alkene when three things are there:

1. a hydrogen atom on the beta carbon;
2. an empty place at the metal beside the alkyl;
3. a chain that can turn so that the metal, both carbon atoms and this hydrogen lie in one plane, with the hydrogen on the side of the metal.

*Where it stops.* The rule tells whether this one exit is open. An alkyl with a closed exit can still fall apart by another way: its bond can break into radicals, or an *alpha* hydrogen can go. And an open exit does not say how fast it is. A metal without d electrons goes through it less easily, for it has nothing to push with [@wikipediabetahydride2026].
:::

## The way out in four frames {#sec:mca-frames}

::: figure fig:mca-frames {fig=i3-05-exit-in-four-frames width=1 interactive=way-out-in-four-frames}
An ethyl group leaves. Follow the filled hydrogen atom and the empty place. The number below each frame is the count of the metal, when it begins with 16.
:::

1. *The chain waits.* The metal has 16 electrons and an empty place.
2. *The chain leans.* It has turned, and the beta hydrogen comes near the empty place. Its bond to carbon gives a part of its pair to the metal. The count is 18.
3. *The hydrogen has gone over.* Now a hydrogen atom sits on the metal, and beside it lies ethene, held by its pair of [[pi-bond|pi electrons]]. The chain brought 1 before. The hydrogen brings 1 and the ethene 2, so the count is still 18.
4. *Ethene leaves.* The metal has 16 again. It has a hydrogen atom where it had a chain.

Look at the ends. A hydrogen atom has come to the metal, and an alkene is gone. The metal has the count that it had at the start. This is why the step can be a part of a wheel, and you will meet it in several wheels of this volume. Its usual name is [[beta-hydride-elimination>]]. All four frames also run backwards: ethene comes, slides in, and a chain is born. That is Chapter 8.

Which of the frames has been seen? The ends are molecules of a common kind. Frame 2 has a relative that was seen in a crystal, and you will meet it in @sec:mca-leaning. Frame 3 is foretold here. The order of the frames is a path that fits what comes out.

::: example ex:mca-which-one-leaves (Four chains on one metal)
*The question.* A metal has an empty place, and it holds one of these: methyl, ethyl, neopentyl ($\ce{-CH2C(CH3)3}$) or benzyl ($\ce{-CH2C6H5}$). Which of them can go as an alkene?

*Methyl.* There is no beta carbon. No.

*Ethyl.* The beta carbon has three hydrogen atoms. Yes. Ethene comes out.

*Neopentyl.* The beta carbon has four carbon neighbours: the alpha carbon and three methyl groups. No hydrogen is on it. No.

*Benzyl.* The beta carbon is a corner of the ring. It has two neighbours in the ring and the alpha carbon, and no hydrogen. No.

*Compare.* The most stable among some simple alkyls of manganese were the ones with methyl and with benzyl [@wilkinson1973]. Both have no beta hydrogen.
:::

::: figure fig:mca-check-exit {fig=i3-05-check-has-it-an-exit width=1}
For @chk:mca-has-it-an-exit. Five metals with an alkyl. A dashed square marks an empty place.
:::

::: check chk:mca-has-it-an-exit
Look at A to E in @fig:mca-check-exit.

1. For each one go through the three points of @law:mca-three-exits. Which have the exit, and what closes it in the others?
2. Write the alkene that comes out where the exit is open. One of them can give two. Which?
3. Somebody says: "C has no beta hydrogen, so it lives for ever." What is wrong?
:::
