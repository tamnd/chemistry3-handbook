---
title: From the bottle to the model
---

Chemists have questions about bottles. Programs have answers about a few nuclei in empty space. This section walks from the one to the other, and at every step it writes down what is lost.

## Four steps down {#sec:pln-four-steps}

Take 100 g of ethanol in a glass. In it are $1.3 \times 10^{24}$ molecules. They bump into each other, they hold each other at their $\ce{O-H}$ groups, they turn and bend, and some water is in there too. No computer takes this. So we make the thing smaller, in four steps.

::: figure fig:pln-bottle {fig=q2-01-from-bottle-to-model width=1}
From a bottle to an input file. At each step something falls away, and it stands beside the arrow.
:::

*One molecule out of many.* We keep one molecule and forget its neighbours. The hands that it gives to them are gone, and so is the reason why ethanol is a liquid at all.

*Empty space.* Around the molecule there is nothing: no glass, no air, no water. This is the state of a thin gas. "In water" is not in the model until somebody puts it there.

*One shape.* The real molecule goes through many shapes. The model has one, and you choose it, whether you notice it or not.

*Cold and still.* The nuclei stand on their places like pins in a board, and these are the places that somebody typed, not the best ones. No temperature, no motion, and not even the small trembling that stays at 0 K.

After the fourth step there is one point on an energy surface (@def:dyn-surface). A program can work out its height, and for this it takes two more steps of its own. It uses a method that treats the push between electrons only partly, and it builds the orbitals from a limited number of functions. So six things stand between the bottle and the number.

::: figure fig:pln-falls-away {fig=q2-01-what-falls-away width=1}
What fell away on the way down, and the chapter of this volume that brings it back.
:::

| Lost on the way | What it changes | Brought back in |
| --- | --- | --- |
| the way in which electrons avoid each other | every energy | Chapter 2 |
| the rest of the functions | every energy, and the dipole moment | Chapter 3 |
| the best place for each nucleus | lengths, angles, waves | Chapter 4 |
| motion and temperature | heat, entropy, $\Delta G$ | Chapter 6 |
| the other shapes | shares, spectra, every mean | Chapter 7 |
| the neighbours | solubility, acids, everything with charges | Chapter 8 |

Nobody brings back all six at once for a molecule of any size. The art is to know which of them your question needs. For the question "ether or ethanol?" the method matters most. For "which shape does alanine have in water?" the neighbours decide, and the best method in the world fails without them.

::: figure fig:pln-crowd {fig=q2-01-ethanol-in-a-crowd width=1}
The same molecule twice. On the left it has neighbours that hold its $\ce{O-H}$ group. On the right nobody is there, and this is the molecule that a program sees if you say nothing else.
:::

## Which ethanol? {#sec:pln-which-ethanol}

Your friend types "ethanol" into a program with pictures, and a molecule appears. Which one? Turn the $\ce{O-H}$ group about the $\ce{C-O}$ bond, and three valleys come by (@fig:pln-three-shapes). In one of them the hydrogen atom points away from the CH₃ group. We call this shape *straight*. In the other two it is bent to one side, once to the left and once to the right. These two are mirror images, so their energies are equal.

::: figure fig:pln-three-shapes {fig=q2-01-one-shape-of-three width=1}
The three shapes of ethanol. The straight one has no twin. The two bent ones are mirror images of each other. The round drawings look along the bond from the oxygen atom to the carbon atom.
:::

In the gas each molecule goes from one valley to the next all the time. A measurement on the gas gives a mean over all of them. A calculation gives *one*, namely the valley nearest to the place where you, or the program with the pictures, put the hydrogen atom at the start. For ethanol the gap is only half a kilojoule, so for many questions you will not notice a wrong choice. For a molecule with ten bonds that can turn, there are thousands of valleys, and Chapter 7 is about them.

::: figure fig:pln-still {fig=q2-01-cold-and-still width=1}
A photograph and a single drawing. The gas at room temperature runs through many arrangements. The model is one of them, held still.
:::

::: misconception mis:pln-button (The computer gives the properties of the molecule)
The picture in many heads is a machine with a slot. You throw in a molecule, press a button, and out come "its properties": boiling point, colour, acidity, melting point (@fig:pln-button).

But no property on this list belongs to one still molecule in empty space. A boiling point needs many molecules. A colour needs an excited state and, for a liquid, the neighbours. Acidity needs water. All of this was lost in @sec:pln-four-steps. What comes out are numbers of the *model*: the energy of one arrangement, its slopes, its dipole moment. The way from them to a property of the substance is work, and it is the larger part of this volume. We expect that many beginners have this wrong idea, but we found no study that counted them.
:::

::: figure fig:pln-button {fig=q2-01-error-properties-button width=1}
The wrong picture. No such machine exists, and the two things that are missing are drawn in grey: a question and a model.
:::

## The input file, read aloud {#sec:pln-input}

Here is everything that your friend's program was told (@fig:pln-input). It is a file for PySCF, and other programs have their own way to say the same. You do not need to be able to write it now. Read it once like a letter, slowly, and ask at each line: who decided this?

::: figure fig:pln-input {fig=q2-01-input-file-read-aloud width=1}
The input file behind −76.02677, with a note at each line. It has ten lines, and five decisions stand in them.
:::

The first decision is the places of the three nuclei. Here the $\ce{O-H}$ distance is 95.78 pm and the angle 104.48°, close to the measured shape of water. Then come the set of functions, the charge of the whole molecule, and the number of unpaired electrons. The method stands in one word, and the last line asks for one number.

Now the more interesting part: what does the file *not* say?

::: figure fig:pln-not-said {fig=q2-01-what-the-file-does-not-say width=1}
Seven things about which the file is silent. For some of them the program has a value of its own. The others are not in the model at all.
:::

There are two kinds of silence, and they are not equally dangerous. *The program fills some gaps.* It has a rule for when the rounds of the calculation have come to rest, a first guess of the cloud, a unit for the distances. These are its *defaults*. They are usually sensible, they can differ from program to program, and they can change with the next version. A careful person looks them up and writes them down.

*Other gaps nobody fills.* The file does not say "gas". It does not say "at 0 K without any motion". It does not say "one shape of three". The program does not warn you either, because for the program nothing is missing. Those lines you have to add yourself, in words, next to the number.

So to your friend's question we now have six of the seven boxes. One molecule in empty space. $\ce{O-H}$ 95.78 pm, angle 104.48°. Hartree-Fock. The set cc-pVDZ. Hartree. No temperature. Only the last box is empty: what for?

## Questions that one molecule cannot answer {#sec:pln-cannot}

::: example ex:pln-three-questions (Three questions for one molecule of ethanol)
*You have the best energy in the world for one still molecule of ethanol. Which of these can you answer with it? (a) Does ethanol mix with water? (b) How fast does it turn into something else in the bottle? (c) How does it smell?*

*(a)* No. Mixing is a difference between a molecule among its own kind and a molecule among water, and with all the freedom that both have. You need the neighbours on both sides and the entropy. Chapter 8 does the half with water.

*(b)* No. "Into something else" needs a second molecule, the height of the pass between the two, and a temperature. And "in the bottle" asks for everything else that is in there: air, light, traces of metal. Chapter 5 finds the pass for simple cases. For the traces no calculation helps, because nobody knows them.

*(c)* No, and here not even a larger computer helps. A smell is an answer of a nose and a brain. A calculation could say how a molecule sits in one protein. Between that and "it smells sweet" is a gap that no chapter of this volume closes.

*What all three have in common.* The number for one molecule is needed somewhere in (a) and (b), but it is never the whole answer. Before you compute, write down what else the question needs.
:::

::: check chk:pln-gas-or-bottle
1. @fig:pln-gas-or-bottle has six sentences. Which speak about one still molecule, which about a gas, and which about a bottle?
2. A program gives a dipole moment for one shape of ethanol. A measurement on the gas gives a slightly different one. Name two reasons that have nothing to do with the method.
3. Which of the six lost things of the table does the question "Which is the better acid in water?" need most?
4. Two people compute "ethanol" with the same program, the same method and the same set, and their energies differ by 0.0002 $E_\mathrm{h}$. What do you look at first?
:::

::: figure fig:pln-gas-or-bottle {fig=q2-01-check-gas-or-bottle width=1}
For question 1 of @chk:pln-gas-or-bottle.
:::
