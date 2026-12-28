---
title: Problems
---

Use $k_\mathrm{B} = 8.617 \times 10^{-5}$ eV/K, and for salt 2.12 eV for a Schottky pair, 6.2 $k_\mathrm{B}$ for its entropy and 0.80 eV for a jump. The cell of salt has an edge of 564.01 pm and that of potassium chloride one of 628.79 pm.

## First steps

::: exercise exr:vac-four-signs {level=1 kind=context views=true}
Write the sign of each defect, and say in words what somebody would see who could look at single ions.

1. In potassium bromide a potassium ion is missing.
2. In magnesium oxide an aluminium ion $\ce{Al^3+}$ sits on a magnesium place.
3. In calcium fluoride a fluoride ion sits between the places.
4. In magnesium oxide an oxide ion is missing, and two electrons sit in its place.
:::

::: exercise exr:vac-share-600 {level=1 kind=computation}
A pure crystal of salt is in balance at 600 K.

1. Compute the share of empty sodium places from the cost only.
2. Compute it with the entropy of the neighbours.
3. How many times more is it at 700 K? Is this factor the same in both ways of computing?
4. How far is it from one vacancy to the next at 600 K? Use @eq:vac-distance.
:::

::: exercise exr:vac-check-equation {level=1 kind=derivation}
Check the places, the mass and the charge. Repair what is wrong.

1. $0 \rightarrow \mathrm{V_{Ca}^{\prime\prime}} + \mathrm{V_{F}^{\bullet}}$, in $\ce{CaF2}$
2. $\mathrm{F_{F}^{\times}} \rightarrow \mathrm{F_i^{\prime}} + \mathrm{V_{F}^{\bullet}}$, in $\ce{CaF2}$
3. $\ce{MgCl2} \rightarrow \mathrm{Mg_{Na}^{\bullet}} + 2\,\mathrm{Cl_{Cl}^{\times}}$, in $\ce{NaCl}$
4. Which of the three is a Frenkel defect?
:::

::: exercise exr:vac-one-mole {level=1 kind=computation}
One mole of pure salt, 58.44 g, is in balance at 800 K.

1. How many empty sodium places does it have?
2. Which amount in mole is this?
3. How many joules were needed for all these pairs? Compare with the 205 kJ for a mole of pairs.
4. To cool a mole of salt by one kelvin you take away about 50 J, or 3R for each mole of ions. Would you notice the heat of the faults in a simple measurement?
:::

## Two ideas at once

::: exercise exr:vac-cost-from-shares {level=2 kind=computation}
For an invented salt with Schottky pairs the share of empty places was found to be $2.0 \times 10^{-5}$ at 500 K and $4.0 \times 10^{-4}$ at 600 K.

1. Compute the enthalpy of a pair, in eV and in kJ/mol.
2. Compute the entropy of a pair, in units of $k_\mathrm{B}$.
3. Which share do you expect at 550 K? Estimate first: is it above or below the mean of the two?
4. Somebody forgets the 2 in $\Delta H_\mathrm{S}/2RT$. Which value does this person get, and which question about the crystal does it answer?
:::

::: exercise exr:vac-faulty-layer {level=2 kind=context views=true}
@fig:vac-problem-layer shows a layer of salt with six faults.

1. Give the column and the row of each fault, and write its sign.
2. Add up the charges in the signs. Is the layer neutral?
3. Which of the faults could have come from heat, and which ones not?
4. A friend counts the ions: "28 positive and 29 negative ones, so the layer is charged." Where is the mistake?
:::

::: figure fig:vac-problem-layer {fig=m2-09-problem-faulty-layer width=0.75}
A layer with six faults, for a problem. The columns and rows have numbers.
:::

::: exercise exr:vac-strontium {level=2 kind=derivation}
A little strontium chloride, $\ce{SrCl2}$, is in a crystal of potassium chloride.

1. Write the equation in which potassium places stay empty.
2. Write the equation in which chloride ions go between the places.
3. A crystal has 10 strontium ions in a million places. How many empty potassium places and how many empty chloride places does it have in a million, if the pure crystal has 2 of each at this temperature?
4. Somebody adds rubidium chloride instead. What happens to the number of empty places?
:::

::: exercise exr:vac-density-strontium {level=2 kind=computation}
In a crystal of potassium chloride 0.50 percent of the potassium places have a strontium ion. The molar masses are 39.10, 87.62 and 35.45 g/mol.

1. Compute the density of the pure crystal from its cell.
2. Compute the density with empty potassium places, in the same cell.
3. Compute it with chloride ions between the places, in the same cell.
4. The edge of the cell is known to 0.05 percent. Is this good enough to tell the two defects apart?
:::

::: exercise exr:vac-bend {level=2 kind=data}
@fig:vac-problem-bend shows the conductivity of an invented salt with Schottky pairs. In each part the slope is $-E/(1000\,k_\mathrm{B}\ln 10)$, with the energy $E$ in eV and 1000/T on the level axis.

1. Read both slopes and compute the two energies.
2. Which energy does a jump cost, and which one a pair?
3. At which temperature is the bend?
4. Estimate the share of foreign ions with two charges, from the cost of a pair only. In which direction would the entropy of the neighbours change your answer?
:::

::: figure fig:vac-problem-bend {fig=m2-09-problem-bend width=0.75}
An invented line with a bend, for a problem.
:::

::: exercise exr:vac-defects-are-impurities {level=2 kind=context}
A web page says: "Defects are impurities, and a pure crystal has none."

1. Name a defect that is no impurity.
2. Name an impurity in salt that changes no charge. Is it a defect in the sense of this chapter?
3. Under which condition is the sentence nearly right for what one *measures*?
4. Write a better sentence with at most 20 words.
:::

## Long roads

::: exercise exr:vac-frenkel-share {level=3 kind=derivation}
A crystal has $N$ places for the positive ion and $N^{*}$ sites between the places. At balance $n$ of the ions have moved from a place to a site between (@fig:vac-frenkel).

1. In how many ways can the $n$ empty places be chosen? And the $n$ filled sites?
2. Take the change of the Gibbs energy with $n$, and set it to zero. Show that $n^2 = N N^{*}\,\mathrm{e}^{-\Delta H_\mathrm{F}/RT}$ for small $n$, without the entropy of the neighbours.
3. In the pattern of salt there are two such sites for each positive ion. Compute $n/N$ for an invented salt with 1.40 eV for a pair, at 500 K.
4. Why does the same formula with $N^{*} = N$ hold for Schottky pairs?
:::

::: exercise exr:vac-blue-evidence {level=3 kind=context}
Somebody shows you a piece of blue salt and says: "It is blue because of radiation from the potassium beside it, over millions of years."

1. Which two claims are in this sentence?
2. Name one measurement for each claim.
3. Which find in a mine would speak *against* the second claim?
4. The piece loses its blue when it dissolves in water. What does this tell you, and what does it not tell you?
:::

::: exercise exr:vac-how-far {level=3 kind=estimation}
Estimate first, then compute.

1. How far apart are two empty places at a share of $10^{-4}$, in steps from sodium to sodium?
2. How far apart are they in pure salt that is in balance at 298 K, in micrometres?
3. The smallest dust of salt that floats in the air has an edge of about 0.1 µm. How many sodium places does it have? How many empty ones of its own at 298 K?
4. At which temperature does such a grain have about one empty sodium place in balance?
:::

::: exercise exr:vac-own-slope {level=3 kind=data}
You want to see the crystal's own slope of 1.86 eV in the conductivity of salt, even below 700 K.

1. Which share of empty places does the pure crystal have at 700 K and at 600 K? Compute it as in @ex:vac-table, with the entropy of the neighbours.
2. The crystal's own part shall be ten times larger than the foreign ions, down to 700 K. How many foreign ions with two charges are allowed in a million sodium places?
3. The same down to 600 K. Express it as a purity in percent.
4. The "pure" crystal of 1950 had 4.5 in a million. By which factor would it have to become cleaner for part 2? Name another way to see the own slope with the old crystal.
:::

::: exercise exr:vac-room-from-colour {level=3 kind=estimation}
F centres take 3.70 eV in sodium fluoride, 2.75 in sodium chloride, 2.30 in potassium chloride and 2.05 in potassium bromide. The distances between neighbours are 230.9, 282.0, 314.4 and 328.9 pm.

1. Compute the edge L of the box for each salt as in @ex:vac-room.
2. Divide each edge by twice the distance between neighbours. What do you see?
3. Potassium iodide has a distance of 353 pm. Predict the energy and the colour of the light that is taken.
4. In which salt is the box model worst? Give a reason that has to do with the size of the ions.
:::
