---
title: Charges that lean
---

Two flat plates of metal stand close together, and a battery is joined to them. For a moment charge flows, and then nothing moves any more. Now somebody slides a sheet of plastic between the plates. It touches nothing that could give it a charge, and no current can go through it. All the same, the battery sends more charge to the plates at once, more than twice as much as before. What did the plastic do?

## A number for each solid {#sec:fie-a-number}

The number that tells how much more charge the plates take is the **relative permittivity** $\varepsilon_\mathrm{r}$. For a layer that fills the whole space between the plates
$$ C = \frac{\varepsilon_0 \varepsilon_\mathrm{r} A}{d} . $$ {#eq:fie-capacitor}
Empty space has $\varepsilon_\mathrm{r} = 1$, and air is so near to it that only the fourth figure differs. Polyethylene, the plastic of thin bags, has 2.25 [@wikipediapermittivity2026]. With plates of 1 cm², a sheet of 0.1 mm and a battery of 9 V there are 80 pC on each plate in air, and 179 pC with the plastic between them.

::: definition def:fie-dielectric (Dielectric) {lean="none: a word for a job"}
A **dielectric** is a solid, liquid or gas that carries no current and is used for what it does in an electric field.
:::

The word is a name for a job. The same glass is a window in one place and a dielectric in another. "Insulator" says what a solid does *not* do. "Dielectric" says that it does something.

## Nobody leaves, all lean {#sec:fie-nobody-leaves}

::: figure fig:fie-lean-but-stay {fig=m3-07-lean-but-stay width=1 interactive=lean-but-stay}
An atom, a pair of ions and a molecule of water in a field. In the moving figure you raise the field. No charge leaves its place for good, and when the field goes, all of them come back. All shifts are drawn far too large.
:::

A metal has electrons that can go from one end to the other. In polyethylene each electron belongs to its bond or its atom. A field pulls at it, and at the nuclei the other way. It gives way a little, until the pull back is as large as the push. Then it stays there, leaning.

*How much is a little?* We can compute it from the 2.25. In a field of 1 MV/m each $\ce{CH2}$ group gets a moment of $2.7 \times 10^{-34}$ C m. It has eight electrons. If all of them shifted together, they would shift by $2 \times 10^{-16}$ m. An atom is about $10^{-10}$ m wide, so this is two *millionths* of an atom. Nobody could draw it, and still it doubles the charge on the plates, for there are so many of them: $4 \times 10^{28}$ groups in one cubic metre.

Leaning comes in three ways.

- *Electrons* lean against their nuclei. All matter does this.
- *Ions* lean against each other. In a crystal of salt the field pulls the plus ions one way and the minus ions the other way. Oxides and salts do both, electrons and ions.
- *Molecules* turn. A molecule of water has a plus side and a minus side before any field comes. In the liquid the molecules point everywhere. A field makes a few more of them point its way. This needs molecules that can turn. In water they can, and in most solids they cannot.

## What the plates notice {#sec:fie-what-plates-notice}

Inside the plastic nothing seems to happen. Where one group has its plus end, the next one has its minus end, and the two cancel. Only at the two faces is there no neighbour. So one face of the sheet is a little negative and the other a little positive, though the sheet as a whole has no charge.

::: figure fig:fie-plates-need-more {fig=m3-07-plates-need-more-charge width=1}
Left, two plates in air. Right, the same plates at the same voltage with a dielectric. The charge at the faces of the solid holds a part of the charge on the plates, so the battery has to send more.
:::

::: definition def:fie-polarization (Polarization) {lean="none: a definition of a measured quantity"}
The **polarization** $P$ of a solid is its electric moment for each unit of volume. Its unit is C m/m³, which is C/m². It is also the charge on each square metre of a face that stands across the leaning.
:::

::: derivation der:fie-permittivity (From leaning to the permittivity) {lean="none: two charges on a face are added"}
*We need:* a voltage that a battery holds fixed, flat plates, and a solid that leans in step with the field.

1. *Without the solid.* The field is $\mathcal{E} = U/d$, and each square metre of a plate carries the charge $\varepsilon_0 \mathcal{E}$. This is @eq:fie-plates, divided by the area.
2. *With the solid.* The voltage and the distance are the same, so the field is the same. The face of the solid next to the plus plate carries $-P$ on each square metre. It would weaken the field. To keep the field as it was, the battery sends just as much more to the plate. So each square metre of the plate now has $\varepsilon_0\mathcal{E} + P$.
3. Divide the second by the first:
$$ \varepsilon_\mathrm{r} = 1 + \frac{P}{\varepsilon_0 \mathcal{E}} . $$ {#eq:fie-lean}

*What it says.* The 1 is for empty space, which needs its charge too. All that is above 1 is the work of the solid. In polyethylene the lean adds 1.25.

*Where it stops.* The solid has to lean in step with the field: twice the field, twice the lean. In @sec:fie-two-bottoms you meet solids that do not.
:::

*A test with water.* Its number is 80 at 20 °C [@wikipediapermittivity2026]. In a field of 1 MV/m the polarization is $79 \times 8.85 \times 10^{-12} \times 10^6 = 7 \times 10^{-4}$ C/m². If *all* molecules pointed one way, their moments of 1.855 D [@wikipediawaterproperties2026] would make 0.21 C/m². So the field wins only a third of one percent. The rest goes on tumbling in the warmth. And warmer water leans less: 88 at 0 °C, and 56 at 100 °C.

## Up the ladder {#sec:fie-ladder}

::: figure fig:fie-ladder {fig=m3-07-permittivity-ladder width=1}
Relative permittivities in slow fields, near room temperature [@wikipediapermittivity2026]. A bar shows the range that the page gives. Each step to the right is a factor of ten.
:::

Read @fig:fie-ladder from the left. The plastics made of carbon and hydrogen stand between 2 and 3. They have only electrons that lean, and electrons in short bonds are held tightly. Glass, silicon nitride and sapphire follow, from 4 to 11: here ions join in. Silicon with 11.7 is an exception to that story. It has no ions. Its electrons are held more loosely, and you know that from its small band gap.

Far to the right stand water, titanium dioxide and strontium titanate, and then barium titanate with some thousands. How can a solid lean a thousand times more than plastic? Its ions sit in a cell that hardly holds them. One of them has nearly as much liking for a place beside the middle as for the middle. This is a story of its own, and @sec:fie-shifted tells it.

::: example ex:fie-tiny-capacitor (A capacitor smaller than a grain of rice)
*The question.* A chip is built of 100 layers. Each has an area of 0.5 mm² and is 1 µm thick, with thin metal between the layers, joined to the left end and to the right end by turns. How much does it hold with polyethylene, and how much with a ceramic of $\varepsilon_\mathrm{r} = 3000$? The sizes are chosen by us.

*One layer of plastic.* $C = 8.854 \times 10^{-12} \times 2.25 \times 0.5 \times 10^{-6}/10^{-6} = 1.0 \times 10^{-11}$ F, or 10 pF.

*A hundred layers.* All of them stand between the same two ends, so their charges add: 1.0 nF.

*With the ceramic.* $3000/2.25 = 1333$ times more: 1.3 µF.

*Look back.* With air in place of the ceramic you would need two plates of 0.15 m², as large as an open book, held one thousandth of a millimetre apart. Real chips do still more with less. About $10^{12}$ ceramic capacitors are made in a year, some with 500 layers and more, and since about 2010 with layers of half a micrometre [@wikipediaceramiccapacitor2026].
:::

## Who can keep up? {#sec:fie-keep-up}

Turn the field round, and all that leans must lean the other way. Turn it round a billion times in a second. Who can still follow?

A molecule of water has to push its neighbours aside when it turns. At some ten billion changes in a second, $10^{10}$ Hz, it comes too late. Ions are quicker. They follow up to the infrared, near $10^{13}$ Hz, and then stop too. The electrons keep up through all visible light, to about $10^{15}$ Hz [@wikipediadielectricmaterial2026]. So for light water has a number of 1.77 and not 80 [@wikipediapermittivity2026].

::: figure fig:fie-fast-field {fig=m3-07-fast-field-slow-ions width=0.9}
A sketch of the permittivity against the frequency of the field. At each step down one kind of leaning has dropped out. Heights and places are drawn by hand and belong to no real solid.
:::

Take the square root of 1.77. It is 1.33, and this is the refractive index of water. So the bent straw in your glass is work of the same leaning electrons (Chapter 9).

*What does this mean for a choice?* The number in a table belongs to a frequency. A solid that is good for the slow job beside a battery can be poor in a radio that works a billion times faster.

::: figure fig:fie-check-leans {fig=m3-07-check-who-leans width=1}
For the check questions. Four solids and three ways to lean. The fields of the table are for you.
:::

::: check chk:fie-charges-that-lean
1. Fill the table in @fig:fie-check-leans. Which way is open to every one of them?
2. Somebody pulls the plastic out while the battery is still joined to the plates. Which way does charge flow?
3. The battery is taken off first, and then the plastic is pulled out. What stays the same now, and what changes?
4. For light the number of a certain solid is 2.3. For a slow field it is 5.9. What sits in this solid?
:::
