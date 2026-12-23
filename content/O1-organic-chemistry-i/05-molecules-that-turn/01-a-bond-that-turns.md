---
title: A Bond That Turns
---

A door turns on its hinge, and no angle costs more than another. The knob of an old stove is different: it rests at some angles, and between them your hand feels a small hill. Which of the two is a C-C bond?

Chemists first thought of the door, and they had good reason. Nobody had ever found two kinds of ethane, one with its halves turned and one without. Today we can measure the turn, and it is the knob. But the hills are low.

## One turn of ethane {#sec:trn-ethane}

@fig:trn-ethane-turns shows ethane, $\ce{CH3CH3}$. The left half stands still, and the right half turns with the clock, as you see it from the left end. All bonds keep their lengths, and all angles between bonds keep their size. Only the turn angle $\varphi$ of @sec:dep-staggered changes.

::: figure fig:trn-ethane-turns {fig=o1-05-ethane-turns width=1}
Ethane during a third of a turn. Below each model is Newman's drawing of the same moment. Atoms that hide each other are drawn a little to the side, so that you can see both.
:::

At 0° each hydrogen atom of the back stands behind one of the front, and at 60° each one stands in a gap. At 120° you see the first picture again. A full turn has three hidden shapes and three free ones.

::: definition def:trn-conformer (Conformation and conformer) {lean="none: a name for shapes that turn into each other"}
Two shapes of a molecule that turn into each other by turns about single bonds, with no bond broken, are two **conformations** of the molecule. A conformation that lies in a valley of the energy, so that each small turn costs energy, is a **conformer**.
:::

Ethane has endless conformations, one for each angle. It has three valleys, but no measurement can tell them apart, for all hydrogen atoms are the same. We say that it has one conformer, the staggered one.

What does the turn cost? @fig:trn-ethane-curve gives the energy for a full turn.

::: figure fig:trn-ethane-curve {fig=o1-05-ethane-curve width=0.8}
The energy of ethane against its turn angle, counted from the lowest shape. The line has the round height 12.5 kJ/mol of the textbooks. The points are from the curve that chemists fitted to measurements on the gas [@cccbdbrotation2022]. They took the same form of curve, so only the height is a test of our line, and it is 12.25 kJ/mol.
:::

::: definition def:trn-torsional-strain (Torsional strain) {lean="none: a name for a part of a measured energy"}
The energy that a molecule has more because groups on two neighbouring atoms hide each other, or nearly do, is **torsional strain**.
:::

The hill is 12.5 kJ/mol high. To break a C-C bond costs about 331 kJ/mol (@sec:bon-mean-energies), so a third of a turn costs a 26th of that. It is still more than the 2.48 kJ/mol that $RT$ is at 25 °C. By @eq:gas-tail one hit in 155 is hard enough for it, and a molecule in a gas has billions of hits in a second. So the halves of ethane do not turn freely, and they do not stand still either. They rest in a valley, get a kick, and jump to the next one.

## A price for each hidden pair {#sec:trn-prices}

On the hill of ethane three pairs of hydrogen atoms hide each other. The three pairs are the same, so each of them must have the same part in the hill.

::: example ex:trn-ethane-prices (Ethane pays three times)
**The first price.** *What does one hidden pair of hydrogen atoms cost?*

*Solution.* Three equal pairs cost 12.5 kJ/mol together. One pair costs
$$ \frac{\qty{12.5}{kJ/mol}}{3} = \qty{4.17}{kJ/mol}. $$

*Check.* At 60° no pair hides, and the sum is zero. That is the valley of the curve.
:::

This looks like a trick, for we got one number out of one number. Its use comes with the next molecule. When a methyl group takes the place of a hydrogen atom, one hidden pair is $\ce{CH3}$ and H, and it is dearer. When two methyl groups hide each other, the price is higher still. @fig:trn-three-prices is the whole list. You see in @sec:trn-butane where the second and the third price come from.

::: figure fig:trn-three-prices {fig=o1-05-three-prices width=0.8}
What a hidden pair costs. The front group is black, and the back group is red.
:::

With the list you can foretell a hill that you have never seen. Propane is ethane with one methyl group in place of a hydrogen atom. On its hill one pair is $\ce{CH3}$ over H, and two pairs are H over H. The sum is $5.9 + 4.2 + 4.2 = \qty{14.3}{kJ/mol}$, as in @fig:trn-propane. All three hills are the same, for a full turn brings the methyl group over each of the three hydrogen atoms.

::: figure fig:trn-propane {fig=o1-05-prices-of-propane width=0.8}
The hills of ethane and the hills that the price list foretells for propane. The curve of propane is a sum and not a measurement.
:::

::: model mod:trn-price-list (The price list) {lean="none: a rule that agrees with measurements within a few kJ/mol"}
The energy of an eclipsed shape is the sum of the prices of its three hidden pairs. H over H costs 4.2 kJ/mol, $\ce{CH3}$ over H costs 5.9, and $\ce{CH3}$ over $\ce{CH3}$ costs 10.7. Each pair pays as if the other two were not there.
:::

It is a model, and the last sentence is its weak place. Pairs do notice each other. The list is made from round textbook numbers, and in @sec:trn-butane you see that the hills of real butane gas lie one or two kJ/mol lower. Expect errors of this size, and larger ones when the groups are large.

## Why is there a hill at all? {#sec:trn-why}

You may have an answer ready: the hydrogen atoms are in each other's way. For ethane this is less certain than it sounds. @fig:trn-why shows three effects, and each of them is real.

::: figure fig:trn-why {fig=o1-05-why-a-barrier width=1}
Three effects that make the hidden shape dearer or the free shape cheaper. The red spheres in the third picture have the radius 1.20 Å, and they overlap by 0.14 Å.
:::

In the first, the electron clouds of two hidden bonds push each other. In the second, the *free* shape gets a discount. There a C-H bond stands opposite to another one, and its cloud can reach a little into the empty level behind that bond. In the third, the atoms themselves have too little space. But look how little is missing: the spheres overlap by 0.14 Å only. That is one reason why the part of the crowding is in doubt.

Nobody can switch off one effect in a real molecule and measure the rest. It can only be done in a computation, and the answer depends on how you cut the energy into parts. One group found in 2001 that the discount decides, and that the crowding does not [@pophristic2001]. Another group cut in a different way in 2007 and found that the crowding makes the largest part [@mo2007]. We read only the short summaries of both papers. For this book the question is open.

Notice what is *not* open. The height of the hill is measured, and no party of this dispute doubts it. You can use the price list without knowing who is right.

::: check chk:trn-turns
1. In a full turn, how often does ethane stand on a hill, and how often in a valley?
2. How many kJ/mol lie between ethane at 120° and ethane at 180°?
3. @fig:trn-check-price has three circles, A, B and C. The sums, before rounding, are 14.3, 17.8 and 20.8 kJ/mol. Which sum belongs to which circle?
4. A friend says: "At 25 °C ethane has no energy for the turn, because 12.5 is more than 2.48." What is wrong?
:::

::: figure fig:trn-check-price {fig=o1-05-check-price-of-a-circle width=0.8}
Three hidden shapes. The groups at the back are drawn a little to the side.
:::
