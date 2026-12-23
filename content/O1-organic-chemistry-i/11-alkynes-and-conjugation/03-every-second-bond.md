---
title: Every Second Bond
---

A molecule can have more than one double bond. A hydrocarbon with two of them is a **diene**. Does it matter how far apart they are, as in @fig:cjg-three-kinds? You would perhaps say no. A double bond is a double bond, and if you have two, you have the same thing twice.

::: figure fig:cjg-three-kinds {fig=o1-11-apart-side-by-side-every-second width=1}
Three dienes with five carbon atoms: the two double bonds share a carbon atom, or they stand one single bond apart, or they stand farther apart.
:::

In @fig:cjg-three-kinds the three substances differ only in the place of the double bonds. The one on the right does behave like two alkenes in one molecule. The one in the middle does not, and the rest of this chapter is about it.

::: definition def:cjg-conjugation (Conjugation) {lean="none: a definition, with nothing to prove"}
Two double bonds are **conjugated** when exactly one single bond stands between them. In the pattern double, single, double each of the carbon atoms has a p orbital, and neighbours can overlap along the whole row. This overlap across the single bond is called **conjugation**.
:::

The row can be longer than two double bonds. It ends where a carbon atom without a p orbital stands in it, for example a $\ce{CH2}$ group with four single bonds.

## Put them on the scale of heat {#sec:cjg-scale}

How can you find out if two double bonds help each other? You let them react with hydrogen until none is left, and you measure the heat. The substance that lies lower gives less.

The reaction of one double bond at the end of a chain gives 125.0 kJ/mol. This is the value for but-1-ene, from its heat of formation and that of butane [@linstrom2026]. Two separate bonds should give twice as much. First a test: penta-1,4-diene has two such bonds, and a $\ce{CH2}$ group keeps them apart. It gives 253.1 kJ/mol, and twice 125.0 is 250.0. So the rule of adding works well for bonds that are apart, within about 3 kJ/mol. Now the other case.

::: derivation der:cjg-extra-stability (How much lower the pair lies) {lean="none: a sum of measured heats"}
Let one double bond at the end of a chain give the heat $q_1 > 0$ when it takes up hydrogen, and let the diene give $q_2$ for both of its bonds. Imagine a second diene in which the two bonds do not feel each other. It would give $2q_1$. Both dienes end in the same alkane, so both falls end at the same height. The diene with the smaller fall started lower, and the difference is
$$ E_\mathrm{conj} = 2q_1 - q_2. $$ {#eq:cjg-extra}

This is Hess's law and nothing more (@law:hea-hess). The only assumption is the imagined diene. Nobody can put it into a bottle, so the number depends on which alkene you take for $q_1$.
:::

::: example ex:cjg-fifteen
**Fifteen kilojoules.** *Buta-1,3-diene has the heat of formation +108.8 kJ/mol, but-1-ene −0.6 and butane −125.6 [@linstrom2026]. How much lower does the diene lie than two separate double bonds?*

*Solution.* The heats of the reactions with hydrogen are
$$ q_1 = \qty{-0.6}{} + \qty{125.6}{} = \qty{125.0}{kJ/mol}, \qquad q_2 = \qty{108.8}{} + \qty{125.6}{} = \qty{234.4}{kJ/mol}. $$
By @eq:cjg-extra,
$$ E_\mathrm{conj} = 2 \times \qty{125.0}{} - \qty{234.4}{} = \qty{15.6}{kJ/mol}. $$

*Check.* The number is positive, so the diene lies lower, as we thought. Compared with the 234 kJ/mol of the whole fall it is small, about 7 %. A comparison that is good to 3 kJ/mol can still see it.
:::

@fig:cjg-diene-heats puts the two falls side by side.

::: figure fig:cjg-diene-heats {fig=o1-11-diene-heats width=1}
The fall of two separate double bonds, and the measured fall of buta-1,3-diene. The diene starts 15.6 kJ/mol lower.
:::

A number that rests on one small difference should be tested in a second way. Take hexadienes. Hexa-1,5-diene has its double bonds at the two ends, far apart. In hexa-2,4-diene they are conjugated, and both of them are inside the chain. The measured heats of formation are 85 and 44 kJ/mol, each good to 2 [@linstrom2026]. The conjugated one lies 41 kJ/mol lower. Is that only conjugation? No, for a double bond inside a chain always lies lower than one at the end. For the butenes this is 10.2 kJ/mol, and here it counts twice. So you expect $2 \times 10.2 + 15.6 = 36$ kJ/mol. The measured 41 with its uncertainty of about 3 is a little more, but the picture holds.

## One long cloud {#sec:cjg-cloud}

Where do the 15.6 kJ/mol come from? In buta-1,3-diene each of the four carbon atoms has a p orbital. All four stand across the plane of the molecule, side by side. The second and the third one are neighbours as well, though you draw only a single bond between them. So the electron pairs are not shut in between two atoms (@fig:cjg-one-long-cloud).

::: figure fig:cjg-one-long-cloud {fig=o1-11-one-long-cloud width=1}
The two full levels of the pi electrons in buta-1,3-diene, drawn with a simple model. In the lowest one, a single cloud lies over all four carbon atoms. In the next one it is broken in the middle.
:::

@fig:cjg-one-long-cloud shows the two levels that hold the four electrons. In the lower one the cloud covers all four atoms without a break. An electron with more room lies lower, and here two electrons have more room than in ethene. That is the gain. In the upper level there is a break in the middle, and this level makes up for a part of the gain. So the middle bond is a little more than a single bond, and still much less than a double bond.

You can see this in the lengths. The middle bond is 147.6 pm long, and the single bond in ethane 153.6 pm. The outer bonds are double bonds like that of ethene [@nistgeometry2022]. In @fig:cjg-middle-bond you see how far the middle bond has moved. It is a small part of the way. Another part of the shortening has nothing to do with the cloud: atoms with three partners hold each of them nearer than atoms with four.

::: figure fig:cjg-middle-bond {fig=o1-11-middle-bond-shorter width=1}
Measured lengths of bonds between carbon atoms, in picometres.
:::

The overlap has a price. The p orbitals must stay side by side, so the flat molecule has the lowest energy. Turn the middle bond in @fig:cjg-diene-turns and watch the cloud. At 180° and at 0° it is whole. At 90° the two halves stand crossed, and you have two alkenes, each with its own cloud.

::: figure fig:cjg-diene-turns {fig=o1-11-diene-turns width=1 interactive=diene-turns}
The middle bond of buta-1,3-diene at three angles. At 180° the chain is a flat zigzag, and at 0° a flat hook. At 90° the long cloud is broken.
:::

## A charge in two places {#sec:cjg-two-places}

Now a hydrogen ion comes to buta-1,3-diene, from hydrogen bromide. To which carbon atom does it go? If it went to one of the two in the middle, the positive charge would be left at the end of the chain, with only one carbon neighbour. The other double bond could not help. If it goes to the end, the charge is on the atom beside the other double bond. The pair of this double bond can lean over, and then the charge is at the far end. @fig:cjg-two-places has both drawings.

::: figure fig:cjg-two-places {fig=o1-11-charge-in-two-places width=1}
Buta-1,3-diene takes a hydrogen ion at its end. The cation that forms has two drawings. In one the plus sign is at the second carbon atom, and in the other at the fourth.
:::

::: definition def:cjg-allylic (Allylic) {lean="none: a definition, with nothing to prove"}
A place beside a double bond, on a carbon atom that is itself not part of the double bond, is **allylic**. An allylic cation has its positive charge spread over the two ends of a row of three carbon atoms.
:::

The arrow between the two drawings is $\leftrightarrow$ (@def:arr-resonance-arrow). It does not say that the charge jumps to and fro. There is one ion with one cloud over three atoms, and each of the two ends lacks a part of an electron pair. One drawing cannot show this, so we make two.

And now you can see trouble coming. A bromide ion is near, and it looks for a place that is poor in electrons. This cation has two of them.

::: check chk:cjg-dienes
1. Order the three hexadienes in @fig:cjg-check-dienes from the highest to the lowest.
2. In penta-1,2-diene the two double bonds share one carbon atom. Think of @fig:cjg-two-clouds. Do their two clouds make one long cloud?
3. Hexa-1,3,5-triene takes up three molecules of hydrogen. Will the heat be more or less than $3 \times 125.0 = 375$ kJ/mol?
4. A hydrogen ion comes to the second carbon atom of hexa-2,4-diene. On which two carbon atoms is the positive charge then?
:::

::: figure fig:cjg-check-dienes {fig=o1-11-check-more-stable-diene width=1}
Three hexadienes for question 1.
:::
