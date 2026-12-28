---
title: Every question is a difference
---

One total energy says nothing that a chemist asks. Two of them can say a great deal, if they were made in the same way. In this section you learn to find the two calculations behind a question, and to see when a difference is no answer.

## Find the two runs {#sec:pln-two-runs}

Think of questions that people bring to a chemist. Which shape does this molecule have more often? Does this reaction give heat? Does it get easier with a methyl group here? Is it stronger in water than in the gas? They look different, and each one has two sides.

::: figure fig:pln-question-as-difference {fig=q2-01-question-as-a-difference width=1}
Four questions and their two sides. One shape and another, before and after, without and with, here and there.
:::

The last two need more than two runs. A molecule is hard to turn when the top of its hill lies far above the valley. So each side of the third question is a difference already, top minus valley, and in each of these the atoms balance. The fourth is of the same kind: "stronger" compares one step in water with the same step in the gas.

::: law law:pln-difference (A question is a difference) {lean="none: a rule of good practice and no statement of mathematics"}
A question of chemistry asks for a difference between two numbers. The two numbers must be made in the same way: the same method, the same functions, the same settings, and the same atoms and electrons on both sides.
:::

We take two questions about ethanol through the whole chapter. Here it is only nine nuclei on paper.

**Question 1.** *Ethanol and dimethyl ether have the same formula, $\ce{C2H6O}$. Which of the two lies lower, and by how much?* You met this pair in S14 (@sec:shr-one-formula-two-molecules). Dimethyl ether is a gas that catches fire easily [@cameodimethylether2026]. The two runs are one molecule of each.

**Question 2.** *The $\ce{O-H}$ group of ethanol can point away from the carbon chain, or it can be bent to the side. Which shape lies lower, and by how much?* The two runs are the same molecule in two shapes.

Both questions have a measured answer. From the heats of formation of the two gases, dimethyl ether lies 49.9 ± 2.1 kJ/mol above ethanol at 25 °C [@nistethanolgas2026; @nistdimethylether2026]. And from the light that the gas takes up, the bent shape of ethanol lies about 0.5 kJ/mol above the straight one [@nandi2022]. A large gap and a tiny one, for the same nine atoms. Remember these two, because @sec:pln-four-is-enough turns them into a lesson.

## What cancels {#sec:pln-what-cancels}

Each total energy of the two molecules is wrong by a thousand kilojoules or so. The gap that you look for is 50. How can the difference of two such numbers be of any use?

Look at numbers. A public database, CCCBDB, holds the energies of many small molecules by many methods [@cccbdbenergy2022]. We took ethanol and dimethyl ether from it, by two methods in seven sets of functions. The names of the sets are explained in Chapter 3. From top to bottom the sets get larger, with one exception: 6-31G** and cc-pVDZ have nearly the same size. Each molecule stands at the shape that its own line finds lowest.

| Set | Straight ethanol by Hartree-Fock, $E$ in $E_\mathrm{h}$ | Ether − ethanol by Hartree-Fock, kJ/mol | Ether − ethanol by B3LYP, kJ/mol |
| --- | --- | --- | --- |
| STO-3G | −152.13268 | −3.2 | −16.4 |
| 3-21G | −153.22268 | 24.9 | 15.7 |
| 6-31G* | −154.07575 | 28.9 | 23.0 |
| 6-31G** | −154.09016 | 42.1 | 34.8 |
| cc-pVDZ | −154.09278 | 42.9 | 36.3 |
| cc-pVTZ | −154.14366 | 43.1 | 42.3 |
| cc-pVQZ | −154.15557 | 44.0 | 44.5 |

::: figure fig:pln-what-cancels {fig=q2-01-what-cancels width=1}
Ethanol and dimethyl ether by Hartree-Fock in seven sets of functions. Left, the two total energies, each counted from the lowest one of the graph. They fall by 5300 kJ/mol and stay side by side. Right, the difference of the two, on a scale that is about eighty times finer. The dashed line is the measured heat, 49.9 kJ/mol.
:::

Read the second column from top to bottom. The energy of ethanol falls by 5311 kJ/mol, a hundred times the gap that we look for. Now read the third column. The gap moves by 47 kJ/mol, about a hundredth of that. In the last three lines the total still falls by 165 kJ/mol, and the gap moves by 1. How can this be?

The error of a total energy sits mostly near the nuclei. There the electrons are fast and close together, and a small set of functions describes them badly. But it describes them *equally* badly in both molecules, because both have the same two carbon atoms and the same oxygen atom. In the difference this part falls out. What stays is the part of the error that the two molecules do not share, and here it is about a hundred times smaller.

This is the captain on the ship again. The scale for ships may be wrong by ten tonnes. If it is wrong by the same ten tonnes both times, the captain still gets his 70 kg.

Cancelling has its limits, and the table shows them, too. The smallest set puts ether *below* ethanol, by both methods. And look at the step from 6-31G* to 6-31G**. The new functions sit on the hydrogen atoms. Ethanol has a hydrogen atom on its oxygen atom, and ether has none. So the new functions help ethanol more, and the gap jumps by 13 kJ/mol. What the two molecules do not share does not cancel.

The rule has a price, and it stands in the words "in the same way". Take ethanol from one line of the table and ether from another one (@fig:pln-apples).

::: figure fig:pln-apples {fig=q2-01-apples-and-pears width=1}
Two numbers from two lines of the table. Nothing cancels, and the difference is a fact about the two sets of functions and not about the two molecules.
:::

Ethanol in cc-pVDZ and ether in cc-pVTZ give −90 kJ/mol: ether would lie far below ethanol. The other way round you get +176. Both are wrong by more than 100 kJ/mol, and nothing in the numbers tells you. With a size like this you may notice it. The dangerous case is the small one: a paper that takes one number from its own program and the other from a table of somebody else, with "almost the same" settings. Then the difference is wrong by 5 or 20 kJ/mol, and it looks like any other.

## The atoms must balance {#sec:pln-balance}

Your friend writes again. "I have also computed ethanol. It has −154.09 $E_\mathrm{h}$, and water has only −76.03. So ethanol is twice as stable as water?"

::: figure fig:pln-which-is-lower {fig=q2-01-check-which-is-lower width=1}
Two molecules and two energies, by Hartree-Fock in cc-pVDZ. Before you read on: which one is "more stable", and compared with what?
:::

::: misconception mis:pln-lower-is-stabler (The lower number is the more stable molecule)
It sounds right, because within one energy surface lower *is* more stable. So one carries the rule over to two different molecules. There it fails, as @sec:pln-what-it-counts lets you see. Each number is counted from its own heap of nuclei and electrons, and the heaps are different. We expect this error from anybody who sees a list of total energies for the first time. We found no study about it.
:::

Ethanol has 26 electrons and nine nuclei. Water has 10 electrons and three nuclei. Each molecule is counted from its own heap of particles. A larger heap falls farther, whether its molecule is stable or not. So the answer to your friend is no. A comparison needs the same heap on both sides, and this is what an equation of a reaction gives you (@fig:pln-balance).

::: figure fig:pln-balance {fig=q2-01-atoms-must-balance width=1}
The same nuclei and the same number of electrons on both sides. Only then does the zero fall out, and the difference belongs to the reaction.
:::

For $\ce{CH3OCH3 -> C2H5OH}$ there are two carbon atoms, six hydrogen atoms, one oxygen atom and 26 electrons on each side, so the difference means something. For "water against ethanol" there is no such equation until you add other molecules. "Is A more stable than B?" is a complete question only when A can turn into B, at least on paper.

## From E to something that one can measure {#sec:pln-from-e-to-h}

The last line of the table says that ether lies 44.5 kJ/mol above ethanol, by B3LYP. The measurement says 49.9. Is the method off by 5.4 kJ/mol? Not so fast. The two numbers do not count the same thing. The computed one holds the nuclei still. In the calorimeter the nuclei move, and even at 0 K each vibration keeps half a quantum. So the bare difference of $E$ cannot be compared with a measured heat [@bursch2022].

::: example ex:pln-ethanol-and-ether (Ether above ethanol, from E to heat)
*By how much does the enthalpy of dimethyl ether gas lie above that of ethanol gas at 25 °C?*

*Three parts.* All are by B3LYP in cc-pVTZ, because for this line the database has the vibrations as well [@cccbdbenergy2022]. The first line is in $E_\mathrm{h}$ for the two molecules, everything else in kJ/mol.

| Part | Straight ethanol | Ether | Ether − ethanol |
| --- | --- | --- | --- |
| $E$, the nuclei at rest | −155.10598 | −155.08986 | 42.3 |
| half a quantum for each of the 21 vibrations | 209.1 | 208.3 | −0.8 |
| warming from 0 K to 25 °C | 13.8 | 13.9 | 0.0 |

In the last line the difference is 0.04 before rounding, and this is why 13.8 and 13.9 stand beside 0.0.

*The sum.* $42.3 - 0.8 + 0.0 = \qty{41.5}{kJ/mol}$.

*Compare.* The measured 49.9 ± 2.1 counts the same thing. So the calculation is 8.4 kJ/mol too low, and this is four times the band of the measurement.

*What was left out.* A part of the ethanol molecules is bent and not straight. By question 2 this changes the mean by less than half a kilojoule. The vibrations were counted as if each spring were perfect, and most of this error falls out in the difference.
:::

You do not need to know yet how the second and the third line are made. That is Chapter 6. For now, take one thing from the example: the motion changed this gap by less than 1 kJ/mol, so nearly the whole miss belongs to the method and its set. That is so because the two molecules have the same number of vibrations, and most of them are alike. In a reaction that makes two molecules from one, the motion counts for far more. You can only see this if you ask, before you compare, what each of the two numbers counts.

::: check chk:pln-differences
1. Look at @fig:pln-find-runs. Which two runs answer each question?
2. Two runs for a gap between two shapes have the same method and the same set, but one was started with a finer grid of points than the other. Is the rule kept?
3. In a table the total energies are wrong by 0.4 $E_\mathrm{h}$, and the differences are good to 4 kJ/mol. Which part of the error has cancelled, in percent?
4. Your friend asks, "Is oxygen or nitrogen more stable?" Give her two complete questions that she could mean.
:::

::: figure fig:pln-find-runs {fig=q2-01-check-find-the-two-runs width=1}
For question 1 of @chk:pln-differences. Three questions, each with two empty places for the runs.
:::
