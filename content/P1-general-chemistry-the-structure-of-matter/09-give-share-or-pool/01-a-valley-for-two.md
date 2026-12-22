---
title: A valley for two
---

Start with the smallest case that there is. Two hydrogen atoms float in empty space, far from each other. Each has one proton and one electron. Now you bring them together, slowly, as if you held one in each hand. What do your hands feel?

At first, nothing. At a distance of 1000 pm, ten times the size of an atom, neither one notices the other. At about 300 pm a weak pull starts. It grows as you come closer, so you must hold the atoms back. Then the pull fades again, and at one distance your hands feel nothing at all. Come closer still, and the atoms push you away, harder with each picometre.

Hands feel forces. Chemists prefer to write down the energy, because energies are easy to add up. We count it from zero for two atoms that are far apart and at rest. Each time the atoms pull your hands along, they do work for you and their energy falls. Each time you push or pull against them, you pay, and their energy rises. @fig:bon-valley-of-two-atoms keeps this account for each distance $d$ between the two nuclei.

::: figure fig:bon-valley-of-two-atoms {fig=p1-09-valley-of-two-atoms width=1 interactive=valley-of-two-atoms}
The energy of two hydrogen atoms against the distance $d$ of their nuclei, for one mole of pairs. The dots show the pair at 50, 74 and 200 pm. The arrow from each dot up to zero is the energy that your hands must put in to part the pair from there. Calculated [@pachucki2010].
:::

The curve has the shape of a valley. On its right side the land is flat. The floor of the valley is at 74 pm, and on the left a steep wall goes up. If you let the two atoms go, and something takes their energy of motion away, they come to rest near the floor. That is a molecule of hydrogen.

::: model mod:bon-curve (Two atoms and one curve) {lean="none: a model of measured and computed energies"}
The energy of two atoms that can share a pair of electrons depends only on the distance $d$ of their nuclei. Far apart it is zero. It falls when the atoms come together, has one lowest point, and rises steeply when they come too close. The slope is the force: where the curve goes up to the right, the atoms pull on each other, and where it goes down to the right, they push.
:::

@fig:bon-three-parts-of-the-curve reads the model from left to right. Put a finger on the curve at 120 pm. Which way does the ground slope there? It goes down to the left, so the atoms move closer. Do the same at 60 pm, and they move apart. At the floor there is no slope and no force. For two hydrogen atoms the model asks that the two electrons have opposite spins, as in a full box of Chapter 7. With equal spins there is no such valley, and the atoms push.

::: figure fig:bon-three-parts-of-the-curve {fig=p1-09-three-parts-of-the-curve width=1}
Three parts of one curve. On the wall the atoms push each other apart. On the slope they pull each other together. On the flat end they hardly know of each other. The arrows on the atoms show the directions of the forces.
:::

## Where does the pull come from? {#sec:bon-where-the-pull}

Both atoms are neutral. So why do they pull on each other at all?

Think of the electrons as the clouds of Chapter 6. When two hydrogen atoms meet, their clouds run into one, and it is not the sum of the two old ones. @fig:bon-where-the-cloud-goes shows the difference: the cloud of the molecule, less the clouds of two single atoms put at the same places. Between the nuclei the cloud got thicker. Behind the nuclei it got thinner. The change is small: only about a quarter of one electron moved, out of two.

::: figure fig:bon-where-the-cloud-goes {fig=p1-09-where-the-cloud-goes width=1}
Where the electrons of $\ce{H2}$ went. (a) A cut through both nuclei. Inside the solid lines the molecule has more electron than two single atoms would have there, and inside the dashed lines it has less. (b) The change along the line through the nuclei. Calculated for a distance of 74 pm.
:::

Now look at the forces on the left nucleus. The other nucleus pushes it away. The electrons between the two nuclei pull it inward, and there are more of them than before. At 74 pm the pull and the push are equal. Closer than that, the two nuclei push harder than any cloud between them can pull.

The two electrons do not belong to one atom or the other any more. Each of them moves about both nuclei. We say that the atoms share the pair. A bond made by electrons that two atoms share is a **covalent bond**. In a molecule of two equal atoms, as in $\ce{H2}$, $\ce{N2}$ or $\ce{Cl2}$, the shares must be equal too, because nothing tells the left atom from the right one.

## Two numbers from one curve {#sec:bon-two-numbers}

<!-- chb:allow W006 the depth of a valley is a number in kJ/mol -->
You can forget most of the curve and keep two numbers. One says where the valley is, and the other how deep it is.

::: definition def:bon-bond-length (Bond length) {lean="none: a definition, with nothing to prove"}
The **bond length** $d$ is the distance between two bonded nuclei at the lowest point of their curve.
:::

For $\ce{H2}$ it is \qty{74.1}{pm} [@linstrom2026]. Where does such a number come from, if nobody can hold a ruler to a molecule? The molecule turns, and it can turn only at certain speeds. The light that a molecule takes up or gives off gives these speeds away. They depend on the masses of the two atoms and on $d$, so $d$ comes out to four digits or more.

::: definition def:bon-bond-energy (Bond energy) {lean="none: a definition, with nothing to prove"}
The **bond energy** $D$ is the energy that you must put in to break the bond in one mole of molecules, when the molecules and the pieces are gases at 25 °C and 1 bar. It is always positive.
:::

For $\ce{H2}$ it is \qty{436.0}{kJ/mol} [@cox1989]. Your prediction can meet its first test here. Look at @fig:bon-valley-of-two-atoms again, and find a way out of the valley that does not go up. There is none. Whoever breaks a bond must pay.

::: example ex:bon-one-bond (One bond against the heat of a room)
How much energy does a single bond need? Divide the bond energy of $\ce{H2}$ by the number of bonds in a mole:
$$ \frac{\qty{436.0}{kJ/mol}}{\const[5]{N_A}} = \qty{7.24e-19}{J}. $$

Is that much? A molecule in the air of your room has \qty{6.17e-21}{J} of energy of motion on average, as Chapter 13 shows. The bond needs about 117 times as much. So hydrogen gas can stand in its bottle for years, and its molecules hit each other billions of times in a second and do not fall apart.
:::

### Three depths for one valley

If you read the curve with care, you find a riddle. The floor lies at $-458$ kJ/mol, and the bond energy is 436 kJ/mol. Where are the other 22?

The molecule never rests on the floor. Its nuclei are light, and like the electron in a box of Chapter 6 they cannot lie still in a narrow place. Even in the coldest gas they tremble along the bond, and the least motion that nature allows keeps them 26 kJ/mol above the floor. From there it is 432 kJ/mol to the edge, and this height is known to one part in a hundred million [@liu2009]. The last 4 kJ/mol belong to the temperature. At 25 °C one mole of molecules turns into two moles of flying atoms. These carry a little more energy of motion, and they need more room.

So "the depth" has three values: 458 for the curve, 432 for a cold molecule and 436 for the gas in your room. In this book $D$ is the third one, because it fits the tables. @fig:bon-three-depths draws them side by side. Look at the temperature and at the wording when you compare two books.

::: figure fig:bon-three-depths {fig=p1-09-three-depths width=1}
One valley and three depths, in kJ/mol. The graph shows the curve of hydrogen, and the arrows stand to the right of it. The coloured line is the lowest state that the nuclei may have. The arrow for the gas ends 4 kJ/mol above the edge.
:::

<!-- chb:allow W006 the depth of a valley is a number in kJ/mol -->
## Short and deep {#sec:bon-short-and-deep}

Other pairs of atoms have other valleys. @fig:bon-length-and-depth shows eleven of them, each as one dot. From HF to HI the bond gets longer and weaker step by step, because the atoms get bigger and the shared pair is farther from both nuclei. Among the pairs without hydrogen, $\ce{N2}$ has the shortest bond, and it needs \qty{945.4}{kJ/mol}, more than twice as much as hydrogen. Its atoms share three pairs, as you will see in Chapter 10.

::: figure fig:bon-length-and-depth {fig=p1-09-length-and-depth width=1}
Bond length and bond energy of eleven molecules of two atoms. Lengths from the spectra of the gases [@linstrom2026], energies from tables of heats of formation [@cox1989]. The lines join families. $\ce{F2}$ does not fit its family.
:::

May you say "the shorter, the stronger"? As a first guess, yes. As a law, no. Fluorine has a shorter bond than chlorine, and it should be the stronger one. It needs only 158.8 kJ/mol, and chlorine needs 242.6. In $\ce{F2}$ the two small atoms bring many electrons close together that are not in the bond, and these push each other. A curve takes care of both things. A slogan takes care of one.

The picture of one curve has its limits. It belongs to two atoms with no neighbours. In water or in wax each atom has several neighbours, and the energy depends on all of them. Then we still speak of a bond length and a bond energy, but the second one becomes a mean value. The next section shows how good such a mean is.

::: check chk:a-valley-for-two
1. In @fig:bon-valley-of-two-atoms the energy of the pair at 200 pm is about $-58$ kJ/mol. Do the atoms pull or push there? How much must your hands pay to part them from there?
2. The energy of two atoms goes from $-458$ to $-274$ kJ/mol when you press them from 74 to 50 pm. Who pays, and how much?
3. Which bond is longer, the one in HCl or the one in HI? Which is stronger?
4. Your friend says: "At the bottom of the valley there is no force, so there is no bond." What do you answer?
5. The bond energy of $\ce{Cl2}$ is 242.6 kJ/mol. How much energy does one single bond need?
:::
