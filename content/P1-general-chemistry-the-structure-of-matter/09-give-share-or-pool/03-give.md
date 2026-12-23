---
title: Give
---

Pour some table salt on a dark plate and look at it through a magnifying glass. Most of the grains are small cubes. Nobody cut them. The packet was shaken, the grains are chipped, and yet you find flat sides and square corners everywhere.

A shape like this is a message from below. If you could look a million times closer, you would see rows of ions that stand as straight as the sides of the grain. @fig:bon-three-views-salt-crystal shows them. Sodium and chlorine take turns, left and right, up and down, front and back. A grain that is 0.3 mm wide has about a million ions along each edge.

::: figure fig:bon-three-views-salt-crystal {fig=p1-09-three-views-salt-crystal width=1}
Table salt in three views. The middle one shows one flat layer from the inside of a grain. The layers in front of it and behind it look the same, moved by one ion. The symbol NaCl in the third view counts ions. It does not name a pair.
:::

How do two elements, a soft metal and a green gas, come to stand in rows like this? The story has two parts, and the first part is a loss.

## The electron moves over, at a loss {#sec:bon-the-bill}

Take one atom of sodium and one atom of chlorine, far from each other. Sodium has one electron in 3s, farther out than all the others. Chlorine has one free place in 3p. In @fig:bon-electron-moves-over this electron moves over. A positive ion and a negative ion remain, $\ce{Na+}$ and $\ce{Cl-}$.

::: figure fig:bon-electron-moves-over {fig=p1-09-electron-moves-over width=1}
One electron moves from sodium to chlorine. The arrows in the boxes are the outer electrons, as in Chapter 7. The bill below is for two atoms that stay far apart, in electronvolts for one electron.
:::

Look at the bill. It costs 5.139 eV to pull the electron out of sodium [@kramida2024]. When chlorine takes it in, 3.613 eV come back [@linstrom2026]. So 1.526 eV are missing, and for one mole this is 147.3 kJ. Two atoms that are far apart do not do this. If you made the two ions, the electron could go back, and you would get 147.3 kJ.

::: misconception mis:bon-want-eight (Atoms want eight electrons)
<!-- chb:allow W006 the wrong idea in the words of the people who hold it -->
*"Sodium gives its electron away because it wants a full shell of eight."* Pupils in a study explained salt in this way: the atoms desire an octet, and so the electron moves [@coll2003]. Test it with two measured numbers. You know the first one, and the second one is new.

First: sodium does not give the electron. You have to pull it out with 495.8 kJ/mol. Second: offer a sodium atom one electron more. It takes it, and 0.548 eV come out, which is 53 kJ/mol [@linstrom2026]. The ion $\ce{Na-}$ has two electrons in 3s, and that is no shell of eight.

An atom has no wishes and does not count to eight. The numbers in @sec:bon-the-bill say what each electron costs. The rule of eight tells you which ions to expect in a salt. It does not tell you why the salt holds.
:::

## What pays the bill? {#sec:bon-what-pays}

The two ions have opposite charges, so they pull on each other. Let them come together, and this pull pays. Chapter 4 has the law of the force between two charges. Here is the energy that belongs to it.

::: law law:bon-coulomb (The energy of two charges) {lean="none: an empirical law; it is the force law of Chapter 4, added up along the way"}
Two charges $q_1$ and $q_2$ at the distance $d$ in empty space have the energy
$$ E = \frac{q_1 q_2}{4\pi\varepsilon_0\, d}, $$ {#eq:bon-coulomb}
counted from zero for charges that are far apart. Opposite signs give a negative energy.
:::

You need one number from it for this whole chapter. One mole of pairs with the charges $+1$ and $-1$, 100 pm apart, has the energy $-1389.4$ kJ/mol. At twice the distance it is half of that. Think of 100 pm and 1389, and you can do the rest in your head.

::: derivation der:bon-crossing (The distance at which the jump begins to pay) {lean="none: one step, two energies set equal"}
The electron has moved, and 147.3 kJ/mol are missing. Two ions at the distance $d$ pay back
$$ \qty{1389.4}{kJ/mol} \times \frac{\qty{100}{pm}}{d}. $$
The bill is paid when the two are equal:
$$ d = \frac{\qty{1389.4}{}}{\qty{147.3}{}} \times \qty{100}{pm} = \qty{943}{pm}. $$
Farther apart than this, two neutral atoms have the lower energy. Closer than this, two ions have it.
:::

This is a long distance, about ten times the size of a small atom. @fig:bon-crossing-distance shows both energies. Follow the curve from the right. The ions begin above the atoms. At 943 pm they cross the line, and then they go down fast.

::: figure fig:bon-crossing-distance {fig=p1-09-crossing-distance width=1}
Two ions against two neutral atoms. Right of 943 pm the atoms have the lower energy, and left of it the ions. The line of the ions ends at 236 pm, the bond length of a NaCl molecule in the gas. Closer in, the clouds push, and this curve does not contain the push.
:::

A bond between ions of opposite charge is an **ionic bond**. What holds the ions is the pull between charges, and not the electron that moved. The electron moved once, and that cost energy. The pull is there all the time, and it goes out in every direction.

## One neighbour is not enough {#sec:bon-row}

That last point changes everything. The shared pair of $\ce{H2}$ sits between two atoms and belongs to them. A charge has no such address. A chloride ion pulls on each positive ion around it, near or far.

So bring more ions. The simplest case is a long row with the signs in turn, as in @fig:bon-row-of-ions. Sit on the sodium ion in the middle. Your nearest neighbours are two chloride ions at the distance $d$, and they pull. Behind them stand two sodium ions at $2d$. They push, but they are farther away, so they push less. Then two more pull, and so on.

::: figure fig:bon-row-of-ions {fig=p1-09-row-of-ions width=1}
A row of ions. Above, the share of each neighbour for the sodium ion in the middle, when one pair at the distance $d$ counts as 1. Below, the sum for both sides, one step after the other. It jumps up and down and closes in on 1.386.
:::

::: derivation der:bon-row (The sum along a row)
Count the energy of one pair at the distance $d$ as 1, and call the sum $\mathcal{M}$. Each step has two ions, one on each side, and the signs change from step to step:
$$ \mathcal{M} = 2\left(1 - \frac12 + \frac13 - \frac14 + \dots\right) = 2\ln 2 = \qty{1.386}{}. $$ {#eq:bon-row}
The sum in the brackets is a well-known series of mathematics, and its value is the natural logarithm of 2.
:::

::: lean der:bon-row
**A computer checked this.** Lean checked that the sum goes to $2\ln 2$, and how fast. Stop after $n$ steps, and the error is at most $2/(n+1)$. That is the share of the next two ions, the first ones that you left out. After ten steps the error is less than 0.19. Lean took the ions as points. It did not check that real ions pull like points.
:::

An ion in the row is held 1.386 times as strongly as an ion in a single pair. So a pair gains when it joins a row. Now put rows side by side and layers on top of each other. That is the crystal, and @fig:bon-count-six-neighbours lets you stand in it.

::: figure fig:bon-count-six-neighbours {fig=p1-09-count-six-neighbours width=1 interactive=count-six-neighbours}
One sodium ion in the crystal of salt, with the ions around it. The six nearest ones all have the other sign, and all are 282 pm away. The distance comes from X-rays [@swanson1953]. The balls are drawn small, so that you can see through the block.
:::

Try to find the partner of the ion in the middle. There are six ions that could claim the title, and no one of them is closer than the rest. Choose a chloride ion, and you find the same: six sodium ions, all at 282 pm.

::: misconception mis:bon-salt-molecules (Salt is made of NaCl molecules)
*"One sodium atom gave its electron to one chlorine atom, so these two belong together. The other neighbours are only attracted."* Researchers put sentences of this kind before students in Greece and Turkey who were at the start of their university courses. The students agreed in large numbers, as others in England had done [@taber2012].

The crystal answers. If there were pairs in it, then one of the six distances around each ion would be shorter. X-rays find six equal distances. An ion also carries no label that says which atom had its electron before. @sec:bon-row explains why: a charge pulls on all the others.

NaCl molecules do exist. You find them in the hot vapour over melted salt, where few ions meet. There the distance is 236 pm, and in the solid it is 282 pm. If the solid were a heap of such molecules, you would find both numbers in it: 236 pm inside a molecule and a longer one between two molecules, as in part (a) of @fig:bon-salt-is-not-pairs.
:::

::: figure fig:bon-salt-is-not-pairs {fig=p1-09-salt-is-not-pairs width=1}
Two answers that X-rays could give, for sodium (small) and chlorine (large). (a) A heap of molecules has a short and a long distance. (b) In salt every neighbour is equally far away, to the right, upwards and to the front. The balls are drawn small, so that you see the distances.
:::

Then what does the formula NaCl say? It says one to one. For each sodium ion there is one chloride ion, in a grain or in a block as big as a house. In a formula of this kind the word "molecule" has no place. We say [formula unit]{.idx}.

## Adding up a crystal {#sec:bon-adding-up}

How strongly does the whole crystal hold? You may add up as in the row: six neighbours pull, twelve push from $\sqrt2\,d$, eight pull from $\sqrt3\,d$, and so on:
$$ \mathcal{M} = 6 - \frac{12}{\sqrt2} + \frac{8}{\sqrt3} - \dots $$

After one, two and three terms the sum is $6$, $-2.49$ and $2.13$. This does not calm down. After more steps the sum still jumps, and the right side of @fig:bon-cubes-that-close shows that it gets worse. Is something wrong with the crystal?

The crystal is fine. The way of counting is at fault. When you add ions in balls of growing size, the ball has a different number of positive and negative ions at each step. You add up the energy in a charged lump, and no real grain of salt is charged like that.

So count in cubes, and cut the outer ions. An ion on a face of the cube is half inside, so it counts one half. On an edge it counts one quarter, and on a corner one eighth. @fig:bon-cut-the-outer-ions shows the cut. Each cube is then neutral. For the smallest one, with the ion in the middle and one step to each side,
$$ \mathcal{M} = \frac{6}{2} - \frac{12}{4\sqrt2} + \frac{8}{8\sqrt3} = \qty{1.456}{}. $$

::: figure fig:bon-cut-the-outer-ions {fig=p1-09-cut-the-outer-ions width=0.8}
The smallest cube around one ion, cut out of the crystal. The ions are drawn smaller than in salt, so that you can see between them. (a) The layer in the middle, with the whole ion that the sum starts from. (b) The layer on top. Its ions also lose their upper half. The layer at the bottom looks the same.
:::

The next cubes give 1.752, 1.747 and 1.748, and then the sum stands still at 1.7476. The left side of @fig:bon-cubes-that-close shows it. This number is called the [Madelung constant]{.idx} of the salt lattice. It is the same for every crystal with this pattern, for MgO as well as for KBr.

::: figure fig:bon-cubes-that-close {fig=p1-09-cubes-that-close width=1}
Two ways to add up the same crystal. (a) In neutral cubes the sum settles after three or four steps. (b) In balls of whole ions it jumps, and larger balls do not help. The scales of the two graphs are different.
:::

::: simulation sim:bon-salt-sum (Cubes and balls) {sim=salt-sum}
The program adds up the pull and the push on one ion, in cubes with cut outer ions and in balls of whole ions. It also turns the sum into the energy of one mole of the crystal, as in @ex:bon-salt. Change one thing at a time.

- Make the balls larger. The sum does not calm down.
- Give each ion two charges and keep the distance. The energy is four times as large.
- Choose the pattern of caesium chloride, where each ion has eight neighbours. Now the cubes jump between two values, although each one is neutral. Their walls have ions of one kind only. The mean of the two values is right, 1.763, and that is hardly more than for six neighbours.
:::

::: example ex:bon-salt (From the bill to the crystal)
Moving the electron over costs
$$ \qty{495.8}{kJ/mol} - \qty{348.6}{kJ/mol} = \qty{147.2}{kJ/mol}, $$
and with one more digit in each number it is 147.3. What do the ions pay back?

*As a pair in the gas.* At 236.1 pm they pay
$$ \qty{1389.4}{kJ/mol} \times \frac{100}{\qty{236.1}{}} = \qty{588.5}{kJ/mol}. $$
This is four times the bill.

*In the crystal.* A pair at 282.0 pm would pay
$$ \qty{1389.4}{kJ/mol} \times \frac{100}{\qty{282.0}{}} = \qty{492.7}{kJ/mol}. $$
Each ion feels 1.7476 times as much. One mole of salt has two moles of ions, and each energy belongs to two ions, so the 2 and the ½ cancel:
$$ \qty{1.7476}{} \times \qty{492.7}{kJ/mol} = \qty{861}{kJ/mol}. $$

The neighbours in the crystal are farther away than the partner in the gas, and still the crystal pays much more. Many neighbours at a fair distance win against one that is close. @fig:bon-pair-against-crystal has these numbers side by side.
:::

::: figure fig:bon-pair-against-crystal {fig=p1-09-pair-against-crystal width=1}
The bill and the ways to pay it, in kJ for one mole of NaCl. The pair at 282 pm pays less than the pair in the gas. All the neighbours together multiply it by 1.7476. The last bar is the measured value of the next paragraph.
:::

How good is 861? The next figure has the measured way from the elements to the crystal, in five steps. Sodium metal turns into single atoms, chlorine molecules split, the electron moves over in two steps, and then the ions meet. The last step cannot be measured in one piece. It follows from the others and from the heat of formation, and it pays 787 kJ/mol.

Our point charges give 9 percent too much. The main reason is the push. The clouds of the ions touch, and a part of the gain goes into pressing them together. @fig:bon-pays-for-everything shows the whole account. The crystal lies 411.2 kJ/mol below the metal and the gas, and nearly all of that is due to one step, the last.

::: figure fig:bon-pays-for-everything {fig=p1-09-pays-for-everything width=1}
From sodium metal and chlorine gas to salt, for one mole of NaCl. Three steps cost energy, and two pay. The heats of formation of the atoms are from [@cox1989] and that of the crystal from [@wagman1968]. The two steps of the electron are those of @fig:bon-electron-moves-over.
:::

## Back to the board with the splinters {#sec:bon-splinters}

Now you can answer the first of the three questions from the start. The salt holds strongly, and one blow breaks it. How do these fit together?

Look at two layers of the crystal, one on the other, in @fig:bon-why-salt-breaks. Before the blow each ion stands on an ion of the other sign. The blow pushes the upper part sideways. After a move by one ion, sodium stands on sodium and chloride on chloride. The forces that held the parts together now push them apart, and the crystal opens along a flat face.

::: figure fig:bon-why-salt-breaks {fig=p1-09-why-salt-breaks width=1}
Why salt breaks along flat faces. A blow moves the upper half by one ion. Now equal charges face each other, and the halves part. The picture leaves out that a real crack starts at a small fault in the crystal and runs from there.
:::

So a crystal of ions is firm and brittle for one and the same reason. The charges stand in a strict pattern. As long as the pattern holds, it holds firmly, and a small shift turns the pull into a push.

The same picture foretells what a lamp in a circuit does. An electric current needs charges that can move. In solid salt there are many charges, and each one is locked in its place. In melted salt, and in salt water, the ions can walk. @fig:bon-ions-that-can-walk shows the three cases. Notice what moves in the last two. In a wire it is electrons, and here it is whole ions, in both directions.

::: figure fig:bon-ions-that-can-walk {fig=p1-09-ions-that-can-walk width=1}
Solid salt, melted salt and salt in water between two plates. The lamp shines when ions can move. Do not try this with table salt at home: a cell in salt water can make chlorine, a poisonous gas. The home lab of this chapter uses another salt.
:::

::: check chk:give
1. How much energy do two ions with the charges $+1$ and $-1$ have at a distance of 200 pm, in kJ/mol?
2. Your classmate says: "The ionic bond in salt is the electron that sodium gave to chlorine." What is missing in this sentence?
3. Magnesium oxide has the same lattice as salt, with $\ce{Mg^2+}$ and $\ce{O^2-}$. By what factor does the pull between two neighbours grow, if the distance stays the same?
4. How many nearest neighbours has an ion in the middle of the crystal? How many has an ion in the middle of a flat face, and how many at a corner of the grain?
5. The solid does not conduct and the melt does. A friend concludes that the ions form when the salt melts. What do you answer?
:::
