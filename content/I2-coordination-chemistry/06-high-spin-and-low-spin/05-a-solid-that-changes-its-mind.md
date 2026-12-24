---
title: A Solid That Changes Its Mind
---

In section 2 the gap was smaller than the price or larger, and the matter was settled. But what if the two are nearly equal? Then something as small as the warmth of a room can decide. There are solids in which this happens, and one can watch it.

## White when warm, purple when cold {#sec:spn-white-and-purple}

A crystal of iron(II) with six rings of propyltetrazole and with tetrafluoroborate beside it is white at room temperature. Cool it, and at about 135 K, or $-138$ °C, it turns red-purple. Warm it, and it is white again, and so on as often as you like [@gutlich2013]. Nothing goes in or out. Six nitrogen atoms sit around each iron before and after.

You can read this from the colours. The white form has a single weak band at about $\qty{12000}{cm^-1}$, in the infrared, so it takes no visible light. The purple form has bands at 18,000 and $\qty{26000}{cm^-1}$. The first of them lies in the green. The ligands are the same, but the gap has become larger, and the electrons sit in another way.

The magnet confirms it. The white form is pulled in, as strongly as iron with four single electrons should be. The purple form is not.

::: definition def:spn-crossover (Spin crossover) {lean="none: a name for something observed"}
A substance shows **spin crossover** when the ions in it change from low spin to high spin, or back, because of warmth, pressure or light, and keep their ligands.
:::

## The iron becomes thicker {#sec:spn-swells}

Two electrons that go up to the $\mathrm{e_g}$ stand where the ligands are (@def:cfs-crystal-field-splitting). They should push the ligands away. Is that so? One can measure it, atom by atom.

::: figure fig:spn-iron-swells {fig=i2-06-iron-swells width=1 interactive=iron-swells}
The molecule $\ce{[Fe(phen)2(NCS)2]}$ in a crystal at 15 K, with low spin and with high spin, drawn from the coordinates of two records of the Crystallography Open Database [@cod2300188; @cod2300187]. Blue is nitrogen, grey is carbon, light brown is sulfur, and the hydrogen atoms are left out. In the moving figure you go from one to the other and turn the molecule. The dashed circles show where nitrogen sits with low spin.
:::

::: figure fig:spn-six-distances {fig=i2-06-six-distances-twice width=1}
The six distances from iron to nitrogen in the two crystals of @fig:spn-iron-swells. Each point stands for two equal bonds.
:::

In this molecule the iron holds two flat ligands, phen, with two nitrogen atoms each, and two thiocyanate ions. With low spin the mean of the six distances is 197.0 pm. With high spin it is 216.7 pm. That is 20 pm more, a tenth of the bond, and for a bond it is a great deal. The two shelves of @sec:spn-four-to-seven are lines on paper, but this is a ruler laid on real atoms, and it shows the same two electrons.

The whole crystal feels it. Its cell grows by 2.8 %, or 15 cubic ångströms for each molecule. And the angle between the two nitrogen atoms of one phen, which should be 90° in a perfect octahedron, goes from 82.4° to 75.5°, since the ligand is stiff and the iron has moved away from it.

::: remark
**Between the two pictures.** Slide the moving figure to the middle, and the distance is 207 pm. No iron in the crystal has this distance. There are irons with 197 and irons with 217, and a crystal in which half of them have changed shows the mean to the X-rays. A single ion is either low or high.
:::

::: example ex:spn-gap-from-distance (Why the gap changes as well)
*The question.* The purple form of the tetrazole crystal has its first band at 18,000, the white form at $\qty{12000}{cm^-1}$. Do the longer bonds explain this?

*The idea.* In the picture of charges, the gap grows quickly when the ligands come nearer, with the inverse fifth power of the distance (@sec:cfs-fifth-power).

*Computation.* Take the two mean distances of the phen compound as an example. $(216.7 / 197.0)^5 = 1.10^5 = 1.61$.

*Compare.* The bands give $18{,}000 / 12{,}000 = 1.5$.

*What it says.* The size is right, and more one cannot ask. The distances are from one compound and the bands from another, and the first band of the low-spin form is somewhat smaller than its gap, as I6 explains. But the main point stands: the electrons that go up push the ligands out, and with the ligands further out the climb is cheaper. Each of the two states makes the prices that suit it.
:::

## Jump or slope {#sec:spn-jump}

::: figure fig:spn-jump {fig=i2-06-jump-with-temperature width=1}
The share of iron with high spin in three solids. Blue: $\ce{[Fe(phen)2(NCS)2]}$, which jumps at 176 K [@senthilkumar2021]. Green: a compound that changes slowly, computed from its heat and entropy [@de2018]. Red: a compound with triazole and iodide, warmed and cooled, with the two temperatures read from the light that it reflects [@jureschi2015]. The flat ends of the blue and the red line are drawn by us.
:::

Three solids, three ways. The green one goes over a wide range of temperature, one ion here and another there, as if each decided for itself. The blue one jumps within one or two kelvin. There the ions influence each other. An ion that swells pushes against its neighbours, and the next one swells more easily.

The red one is the strangest. When it is warmed, it changes at 292 K. When it is cooled, it does not go back at 292. It waits until 275 K. In between, at a pleasant 285 K, the solid can be white or pink, and which of them it is depends on where it came from. It *remembers*. People hope to build memories and sensors from such solids.

## Why warmth favours high spin {#sec:spn-why-warm}

This is odd at first. The low-spin form has the stronger bonds and the lower energy. Why does it not simply stay?

Because energy is only one half of the account. At each temperature the change goes toward the lower Gibbs energy (@def:gib-gibbs-energy), and for low spin going to high spin it is
$$\Delta G = \Delta H - T\,\Delta S.$$

The heat $\Delta H$ is positive. The bonds have to be stretched, and this must be paid. But the entropy $\Delta S$ is positive too. The high-spin form has *more ways to be* [@reeves2021]. There are two reasons for that.

*More ways to point.* Four single electrons with equal spins act as one magnet with five positions, as in step 4 of @der:spn-where-the-rule-comes-from. The low-spin form has one position only. Five ways in place of one add $R \ln 5 = \qty{13.4}{J/(K.mol)}$ to the entropy.

*Softer bonds.* Long bonds are loose, and a loose spring has more ways to swing at a given temperature than a stiff one. For $\ce{[Fe(phen)2(NCS)2]}$ this share was computed, not measured: about 33 J/(K mol), with an uncertainty of 13 [@wolny2025]. That is more than the share of the spins, even at the lower end.

::: figure fig:spn-why-warm {fig=i2-06-why-warm-is-high width=1}
The two sides of the account for $\ce{[Fe(\text{Mebik})2(NCS)2]}$, where Mebik is a ligand with three nitrogen atoms. The heat stays the same, and $T\Delta S$ grows with the temperature. Computed from the heat and the entropy in [@de2018].
:::

::: example ex:spn-half-and-half (Where both are equal)
*The question.* For the solid in @fig:spn-why-warm the heat of the change is 22.2 kJ/mol and the entropy 85.3 J/(K mol). At which temperature do half of the ions have high spin?

*The idea.* When the Gibbs energy of the change is zero, neither side wins. Then $T = \Delta H / \Delta S$.

*Computation.* $22{,}200 / 85.3 = 260$ K.

*Where the entropy comes from.* The spins give 13.4 of the 85.3. The other 72 come from the looser bonds, from the looser crystal, and from whatever the fit of a simple formula to a real solid has put into this number.

*What it says.* Below 260 K the heat wins, and above it the entropy. At 150 K one ion in two thousand has high spin, and at 400 K 97 of 100. The magnet agrees. The authors found $\chi_\mathrm{m}T = 0.08$ at 150 K and 3.25 at 400 K, and four single electrons give 3.00 by their spins only.
:::

Not all sources agree on such numbers. For $\ce{[Fe(phen)2(NCS)2]}$ one paper cites 9 kJ/mol for the heat, with an entropy of 49 J/(K mol) [@kreutzburg2017], and another gives about 11 [@matar2015]. The first pair gives half and half at 184 K, and the jump is at 176. That is near enough for a law with two numbers, and it shows how far one can trust it.

## Light and pressure {#sec:spn-light-and-pressure}

::: figure fig:spn-light-switches {fig=i2-06-light-switches-it width=1}
The tetrazole crystal of @sec:spn-white-and-purple in the cold. Drawn after the data in [@gutlich2013].
:::

In 1984 people in Mainz shone green light on the purple crystal at about 10 K, and it became white. The light lifts an electron, and on the way down some ions land in the high-spin state. There they stay. Low spin would have the lower energy, but the ion would have to pull all six ligands nearer, and at 10 K there is no warmth to help it over the hill. Below 20 K the state lives for days. Warm the crystal, and it is purple again. For $\ce{[Fe(phen)2(NCS)2]}$ this happens at 62 K [@senthilkumar2021]. The high-spin molecule in @fig:spn-iron-swells is of this kind: it was made by light at 15 K, and by warmth it could not exist there.

::: figure fig:spn-pressed {fig=i2-06-pressed-powder-turns-pink width=1}
A layer of white high-spin powder on a dark disc, and the same layer after a stamp was pressed on it at six places, with 25 to 250 megapascals. Photographs from the paper of Jureschi and others [@jureschi2015], CC BY 4.0, made smaller.
:::

And pressure? You can foretell it. The low-spin ion is the smaller one. Press on the solid, and the smaller form has the advantage. In @fig:spn-pressed the powder is the red one of @fig:spn-jump. It was white, and where the stamp had been it is pink, with low spin. The spots stay when the stamp is taken away, because at this temperature the solid remembers. Warming wipes them out.

::: figure fig:spn-check-cold {fig=i2-06-check-cold-or-warm width=1}
One solid of iron(II) with six nitrogen neighbours, measured at two temperatures. Both numbers are means of six distances.
:::

::: check chk:spn-cold-or-warm
Look at @fig:spn-check-cold.

1. Fill the three blanks on each card.
2. A friend says: "All solids expand when they are warmed. This is nothing else." What do you answer? Compare the size of the change.
3. The solid is squeezed strongly at the higher temperature. Toward which card does it go?
4. Could a solid of nickel(II) with six neighbours do the same? Give a reason.
:::
