---
title: Where the rule leaks
---

The zero is exact for the molecule of our drawing: far from all others, stiff, and with one step at a time. A real sample is not always so kind. Here are the usual ways in which a spectrum can show more bands than you counted, or fewer. When your count and your spectrum disagree, go through them before you throw away the shape.

## Two bands that look like one {#sec:see-one-broad}

An instrument does not draw a line at one place. It draws a hill with a width. The sample adds its own width, and a powder more than a gas. When two bands are nearer to each other than about their width, the two hills melt into one. Try it in @fig:see-one-broad.

::: figure fig:see-one-broad {fig=f7-09-one-broad-band width=1 interactive=one-broad-band}
Two bands of equal height, 6 cm⁻¹ apart, as an instrument draws them. Make the hills wider, and the valley between them fills up.
:::

How wide is too wide? For two equal hills in the shape of a bell the valley is gone when the width at half height is 1.18 times the distance. The two bands of the cis complex in @ex:see-two-chlorides are 6 cm⁻¹ apart. A width of 7.1 cm⁻¹ is enough to hide one of them. Nothing leaked here. Both bands are there. Only your eye counts one.

## Two steps at once {#sec:see-two-steps}

Our rule speaks of *one* step. A molecule can also take two at once, two steps of the same vibration (an [overtone]{.idx}) or one step of each of two vibrations. Such bands are mostly weak. But they have rows of their own, and these are not the rows of the single steps. You find them by multiplying. In carbon dioxide each step of the bend has a u. Two of them make u times u, which is g. So the double step of the bend cannot take infrared light, though the single step does. It may show in Raman light.

Turn this into a warning: a weak band at a place where no fundamental vibration should be may be a double step. Add the places of your strong bands in pairs and see whether one of the sums fits.

## Two levels that meet {#sec:see-meet}

Now to the two lines of carbon dioxide in Raman light. We count one vibration with a g. The instrument shows two strong lines, at 1285 and 1388 cm⁻¹. This looks like a plain failure of the count.

::: proposition prop:see-same-row-may-mix (Same row, may mix) {lean="none: it follows from the first proposition of this chapter; the lean role ties it later"}
Two states of a molecule can mix only if they have the same row. If their rows differ, the integral that couples them is zero. If they are the same, they may mix, and they do it the more, the nearer their energies are.
:::

Why does this follow from our sentence? What mixes two states is again an integral with three factors: the one state, the energy of the molecule, the other state. No move changes the energy of a molecule. So the factor in the middle has the first row, and the two others must have the same row.

::: example ex:see-fermi-pair (One stretch, two lines)
*Who has the same row?* The symmetric stretch has the first row and lies at 1333 cm⁻¹. The double step of the bend lies near $2 \times 667 = 1334$ cm⁻¹. Its row comes from the product of the bend with itself, and this product contains the first row (always, as you know from @sec:see-three). So one part of the double step has the same row as the stretch.

*They may mix, and they lie nearly at the same height.* Volume F1 worked out what follows (@ex:eig-fermi): two levels of nearly the same height that are coupled go apart, one up and one down, and each of them is about half stretch and half double bend.

*Compare.* The lines are at 1285.40 and 1388.15 cm⁻¹ [@nistco2vib2026]. Their middle is 1336.8, close to both of the single places. The gap between them is 102.75 cm⁻¹, and the coupling is half of it, about 51 cm⁻¹.

*Was the count wrong?* No. It counts vibrations with one step, and there is one with a g. The second line is a double step that has borrowed half of the stretch and with it half of its strength. The row told us that this *may* happen. That the two levels lie so near to each other is an accident of carbon dioxide, and no table of characters could have said it.
:::

::: figure fig:see-overtone {fig=f7-09-overtone-meets-a-stretch width=1}
The levels of carbon dioxide before and after they mix. By themselves they would lie within a few cm⁻¹. Together they are 103 cm⁻¹ apart.
:::

## Neighbours {#sec:see-neighbour}

The shape of rest belongs to a molecule with no neighbours. In a crystal it has neighbours, and they push from all sides. If a molecule with a centre sits at a place that has no centre, then its surroundings pull it out of shape a little. The moves that the neighbours do not share are gone, and with them the zero (@fig:see-neighbour). Forbidden bands come out, most of them weak. Benzene is a good example. Its vibration at 975 cm⁻¹ has a row that light cannot use. But in *liquid* benzene there is a weak infrared band at this place [@shimanouchi1972]. It works the other way too: two molecules in one cell of a crystal can shake together or against each other, and one band becomes two.

::: figure fig:see-neighbour {fig=f7-09-neighbour-breaks-the-rule width=1}
A molecule with a centre, by itself and between neighbours that have none. What counts is the symmetry of the place in which it sits.
:::

Even nitrogen gives way. In a tube of air on a table you find nothing. But in nitrogen gas at high pressure, and in liquid nitrogen, there is a band at 2331 cm⁻¹ [@lofthus1977]. The molecules hit each other so often that some are being hit at each moment. While two of them touch, the cloud of each is pressed to one side. For this short time there is a small dipole, and it changes with the vibration. The pair does not have the centre that each of the two had.

A different kind of atom can take the centre away as well. In one of the rare molecules of carbon dioxide with two different kinds of oxygen, one light and one heavy, the ends are no longer equal. The inversion does not carry the molecule to itself, and the stretch at 1333 is no longer forbidden. How strong is it then? You know by now that the table is silent on this.

## Not seen {#sec:see-not-seen}

Molecules in a gas do one more thing: they turn while they shake. A turn can hand a little of the strength of an allowed vibration to a forbidden one. Methane has a vibration of the row $\mathrm{E}$ near 1534 cm⁻¹, which the infrared should not see. It is seen all the same, because it borrows from its neighbour at 1306 in this way [@shimanouchi1972]. Volume P5 treats the turns.

Put all of them together: two close bands, two steps, two levels that meet, neighbours, a different kind of atom, and turning. Most of them bring *more* bands than you counted. Only the first brings fewer. There is one more reason for fewer, and it is the most common one. The band is allowed and weak.

So the two reports of an instrument do not have the same weight. "There is a band at this place" is a fact about the molecule, once you have checked that nothing else in the sample makes it. "There is no band at this place" is a fact about the molecule *and* the instrument, the thickness of the layer, the width and the patience of the person who measured. Volume A2 gave you a question for this: would the band be loud if it were there (@sec:ifr-silence)? Symmetry has now given you the one case in which the answer is a clean no.

How often does the rule leak? We went through nine molecules of the old table, from water to benzene, and compared each place with the rows. The rule *forbids* 68 entries, 38 in the infrared and 30 in Raman light. Of these 68, eight were seen: the one of methane, and seven of benzene. The seven were all measured in a liquid or a solid, and those with a mark for the strength are weak or weaker. The rule *allows* 84 entries. Ten of them have no value in the table. So a forbidden band was rare, and each time a likely reason was at hand. An allowed band was missing just as often.

Do not take this count for a blind test. The people who made the table used the same rule to give each band its row.

::: check chk:see-leaks
1. A trans complex with a centre shows a weak second band in the infrared of its crystal powder, and not in a solution. What do you think of first?
2. The double step of a vibration in a molecule with a centre: can it ever take infrared light? What about one step of a u together with one step of a g?
3. Two vibrations of water have the row $\mathrm{A_1}$, at 1595 and 3657 cm⁻¹. Why do we hear nothing of a pair like that of carbon dioxide?
4. An instrument draws hills with a width of 4 cm⁻¹. Can it show the two bands of the complex at 344 and 339 cm⁻¹ apart from each other?
:::
