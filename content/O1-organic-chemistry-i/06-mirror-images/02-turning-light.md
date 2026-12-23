---
title: Turning Light
---

Sugar turned "something about the light". What was it? You cannot see it with the naked eye, and yet your sunglasses can. We need to know what a polarising film does.

## Light through a fence {#sec:mir-fence}

A rope is tied to a tree, and a child shakes the other end. She can shake it up and down or from side to side, and the wave runs along the rope in both cases. Now the rope passes between two boards of a fence, as in @fig:mir-rope. A wave that swings up and down goes through the slot. A wave that swings from side to side does not.

::: figure fig:mir-rope {fig=o1-06-rope-in-a-fence width=1}
A rope through a fence with upright slots. The upright wave passes. The level wave stops at the boards.
:::

Light is a wave too, and it swings across the direction in which it travels. The light of a lamp or of the sun swings in all these directions at once. A *polarising film* works like the fence: behind it the light swings in one direction only. Such light is called *plane-polarised*, or here *plane light* for short. We call the direction that the film lets through the *slot* of the film.

A second film behind the first tells you about the light that comes. With the slots side by side the light passes. With the slots crossed at a right angle, nothing passes, and you see black. Between these two it gets darker step by step.

The screen of a computer or a television with liquid crystals has a film of this kind on its surface [@wikipedialcd2026], so its light is plane light when it leaves the screen. Polarising sunglasses are the second film. (Look at a screen or at the sky far from the sun, never at the sun: the glasses do not protect an eye from it.) That is all you need for the opening of this chapter: black means "the slot of the glasses is across the swing of the light".

## An angle on a scale {#sec:mir-angle}

The second film stands at black. Then sugar water comes between the two films, and the field is light. So the swing of the light is not across the slot any more. It has turned on its way. If you now turn the second film after it, the field gets black again. The angle by which you had to turn the film is the angle by which the sugar turned the light.

An instrument that does this is a *polarimeter*. @fig:mir-polarimeter shows its parts. F4 used the same picture to explain the signs (+) and (−) on a label (@sec:han-light). Here we read the scale.

::: figure fig:mir-polarimeter {fig=o1-06-polarimeter-parts width=1}
The parts of a polarimeter. The two arrows on the dials show the swing of the light before and behind the tube.
:::

The person at the eyepiece looks *into* the light, toward the lamp. If the film must be turned in the direction of the hands of a clock, the angle $\alpha$ is positive, and the substance gets the sign (+). Against the clock, $\alpha$ is negative and the sign is (−). A mirror image turns the light by the same angle the other way.

::: figure fig:mir-old-polarimeter {fig=o1-06-old-polarimeter width=0.75}
A polarimeter in the Museum of Science and Technology in Belgrade. The solution has its place in the middle, between the two brass tubes, and the scale is on the round disc at the right. Photograph by Miloš Jurišić, CC BY-SA 3.0, unchanged.
:::

## Why does a crowd of molecules turn light? {#sec:mir-crowd}

The molecules of sugar in water lie in all directions and tumble all the time. You would expect that what one molecule does, another undoes. For many substances that is what happens, and it is worth a closer look.

::: figure fig:mir-crowd {fig=o1-06-why-a-crowd-turns width=1}
Left, molecules without a hand: for each position there is another molecule in the mirrored position. Right, molecules of one hand: the mirrored position is empty, because no molecule of this kind can take it.
:::

::: derivation der:mir-crowd (Molecules without a hand do not turn light) {lean="none: an argument in words with a mirror"}
Take one molecule, lying in some direction in the beam. Let it turn the swing of the light by a tiny angle $\varepsilon$ to the right.

Now hold a mirror along the beam, so that the beam runs in the plane of the mirror. In the mirror you see the mirror image of the molecule, in the mirrored position, and the swing of the light turns by $\varepsilon$ to the *left*. What happens in a mirror could also happen on this side of it. So the mirror image of the molecule, lying in that position, turns the light by $-\varepsilon$.

*The molecule has no hand.* Then its mirror image is the same kind of molecule. In a drop there are a huge number of molecules in every position, so there are as many in the mirrored position as in the first one. For each $\varepsilon$ there is a $-\varepsilon$. The sum is zero.

*The molecule has a hand.* Then the partner that would undo its work is a molecule of the other hand, and in a solution of one hand there is none. The tiny angles need not cancel, and in general they do not.
:::

This argument does not say how large the angle is, or in which direction it goes. It says when the angle must be zero. For the size and the sign you need a measurement, or a long calculation with quantum mechanics.

A single molecule turns the light by almost nothing. But in the syrup of this chapter, 100 g of sugar in 200 mL, there are about $9 \times 10^{17}$ molecules in each cubic millimetre, and they all are of the same hand.

## Longer way, more sugar {#sec:mir-more}

What does the angle depend on? Think of two equal glasses of sugar water, one on top of the other. The lower one turns the light by some angle. What comes out is again plane light, and the upper glass turns it by the same angle once more. Two glasses turn it twice as far. So the angle grows in step with the length of the way.

Now keep the length and put twice as much sugar into each millilitre. The light meets twice as many molecules on its way, and as long as they do not disturb each other, the angle doubles again. @fig:mir-tube lets you try both.

::: figure fig:mir-tube {fig=o1-06-light-turns-in-the-tube width=1 interactive=light-turns-in-the-tube}
The swing of the light on its way through three tubes with the same solution of sugar. Each dial shows it behind the tube.
:::

::: law law:mir-angle (The angle of a solution) {evidence=lab:mir-light-through-sugar lean="none: a rule of measurement"}
For one substance in one solvent, at one temperature and with light of one colour, the angle is in step with two things. One is the length $l$ of the tube, the other the mass $\rho$ of the substance in one millilitre of solution:
$$ \alpha = [\alpha]\, l\, \rho. $$ {#eq:mir-angle}
The rule holds well for dilute solutions.
:::

::: definition def:mir-specific-rotation (Specific rotation) {lean="none: a definition of a measured number"}
The number $[\alpha]$ in @eq:mir-angle is the **specific rotation** of the substance:
$$ [\alpha] = \frac{\alpha}{l\,\rho}. $$ {#eq:mir-specific}
It is the angle for a tube of 10 cm with 1 g in 1 mL. For a pure liquid, $\rho$ is its density.
:::

::: figure fig:mir-depth {fig=o1-06-angle-against-depth width=0.9}
The angle against the length of the tube for three solutions of table sugar, from @eq:mir-angle with $[\alpha] = +66.5$. The way through half as much sugar rises half as steeply.
:::

The units are a matter of habit, and the habit is old. The length is in decimetres, and 1 dm is 10 cm. The mass is in grams per millilitre. So the unit of $[\alpha]$ is degree times millilitre divided by gram and decimetre. Most tables leave it out and print only the number. They add the temperature and the colour of the light as small signs: $[\alpha]_\mathrm{D}^{20}$ means at 20 °C, with the yellow light of a sodium lamp, whose old name is the D line. We leave the unit out too, but never the solvent.

For table sugar in water $[\alpha]_\mathrm{D}^{20}$ is +66.5. The tables of 1918 have this number for solutions from 5 to 25 percent [@nbs1918], and the measurement of 2022 for the standard sugar of the United States agrees with it [@nelson2022]. For thick syrups it gets a little smaller: 66.1 when half of the mass is sugar.

::: example ex:mir-sugar-glass (A glass of syrup)
100 g of sugar are dissolved in water, and more water is added until the volume is 200 mL. The solution stands 10 cm high in a straight glass. By how much does it turn yellow light?

*The data.* $\rho = 100/200 = 0.50$ g/mL, and $l = 10$ cm = 1.0 dm.

*The angle.* $\alpha = 66.5 \times 1.0 \times 0.50 = 33.25$, so about +33°. The film must be turned by a little more than a third of a right angle, with the clock.

*Half the depth.* At 5 cm, $l = 0.50$ dm, and the angle is half as large, about +17°.

*A check.* The solution of the standard has 26.016 g in 100 mL and a tube of 1 dm. The rule gives $66.5 \times 0.26016 = 17.3$. The measured angle is 17.31° [@nelson2022].
:::

## Does the scale tell everything? {#sec:mir-full-turns}

The slot of a film has no front and no back. Turn the film by half a turn, by 180°, and it is the same film. So a black field at 33° is also a black field at 213°, and at 180° less, at −147°. Which of them is the angle?

::: example ex:mir-full-turns (Three angles for one black field)
A solution in a tube of 10 cm gives black at 33.3°. The true angle can be 33.3°, or 213.3°, or −146.7°. How do you find out?

*A short tube.* In a tube of 1.0 cm the angle is a tenth of the true one: 3.3°, or 21.3°, or −14.7°. These three are easy to tell apart. If the scale now says 3.3°, the first answer was right.

*Would half the length do?* The angles would be 16.65°, 106.65° and −73.35°. The last two differ by 180°, so the scale shows them at the same place. Half the length rules out only one of the three.
:::

## The same molecule, another number {#sec:mir-conditions}

@fig:mir-rotations has ten rows from tables. Before you read the caption, look for two rows with the same substance.

::: figure fig:mir-rotations {fig=o1-06-table-of-rotations width=1}
Specific rotations with yellow light, with the solvent in each row. Quinine has two rows, and so has L-alanine. All values from records of PubChem, those of the sugars from the tables of 1918.
:::

Quinine turns the light by −117 in chloroform and by −169 in alcohol of 97 percent. The molecule is the same, but in each solvent it has other neighbours, it bends in another way, and in an acid it takes a proton. L-Alanine in water has +2.4, and in strong hydrochloric acid it has +13.7 [@pubchem2026]. So a specific rotation without its solvent is half a number.

The colour of the light matters as well, and more than the solvent. @fig:mir-colour shows sugar with four colours. In green light it turns more than in yellow, and in red less. With white light, each colour is turned by its own angle. The film can make only one of them black at a time, so you see colours: on a white screen the syrup changes its colour while you turn the film. That is pretty, but it is bad for a measurement. For a number you need one colour.

::: figure fig:mir-colour {fig=o1-06-colour-of-the-lamp width=0.95}
The specific rotation of table sugar for four wavelengths. The points are from the certificate of the standard sugar. The curve $a/(\lambda^2 - \lambda_0^2)$ goes through the points at 546 nm and 589 nm, and the other two were not used for it.
:::

## Three things that are not one {#sec:mir-three-things}

You now have three ways to speak of left and right. They are easy to mix up, so @fig:mir-three-things keeps them apart.

::: figure fig:mir-three-things {fig=o1-06-three-separate-things width=1}
Two pairs of mirror images. In limonene the *R* form turns light to the right, in ibuprofen the *S* form. The hand is in the molecule, the letter is from a rule for names, and the sign is from a measurement.
:::

*The hand* is what the molecule is: this form and not its mirror image. *The letter* *R* or *S* is what a rule for names says about one centre. *The sign* (+) or (−) is what a polarimeter says about a sample. F4 showed that you cannot read the sign from the letter (@law:han-letter-is-not-light). The figure has all four combinations, so there is no rule to look for.

What *is* sure is this. The enantiomer of a molecule has the opposite letter at every centre and the opposite sign.

::: pitfall
This volume writes R in upright letters for any carbon group, as in R-Br. The *R* of a name is in italics and in round brackets. The two have nothing to do with each other: (*S*)-2-bromobutane is an R-Br too.
:::

::: figure fig:mir-check-tubes {fig=o1-06-check-which-tube width=1}
Four tubes with table sugar in water, for the check question.
:::

::: check chk:mir-light
1. Order the four tubes in @fig:mir-check-tubes by the angle, from the smallest to the largest. You need no calculator.
2. A tube of 20 cm with 0.10 g/mL of a substance turns the light by −10.4°. What is its specific rotation?
3. A label says "$[\alpha] = +12$". Which three facts are missing?
4. You look at the film and turn it with the clock to find black. Your friend stands on the other side, at the lamp, and looks at you. In which direction does she see the film turn, and why must everybody look from the same side?
:::
