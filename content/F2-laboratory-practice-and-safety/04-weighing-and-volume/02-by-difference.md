---
title: By difference
---

A cake needs 20 g of honey. You could weigh the honey into a spoon and tip the spoon over the bowl. But a good part of it would never leave the spoon, and nobody knows how much.

Bakers know a better way. Put the open jar on the scale with the spoon in it, and press the button for zero. Take honey out, let it run into the bowl for as long as you have patience, and put the spoon back into the jar. In @fig:wei-honey the display now says −19 g. There are 19 g in the bowl. One more dip, and you are there.

::: figure fig:wei-honey {fig=f2-04-honey-by-difference width=1}
Honey, weighed in its own jar. The film on the spoon in the last picture does no harm: it is back on the scale.
:::

What about the honey that sticks to the spoon? At the end it is on the scale, or it is in the bowl. There is no third place. That is the whole trick, and it works in the laboratory as it does in the kitchen.

## What stays in the boat {#sec:wei-left-over}

A powder is not as bad as honey, and it is bad enough. You weigh 5.02 g into a boat and tip it into a flask. Some grains hang in the corners, as in @fig:wei-boat-left-over. Write 5.02 g into the notebook, and you have written down grains that never arrived.

::: figure fig:wei-boat-left-over {fig=f2-04-boat-left-over width=1}
A boat with 5.02 g of powder, the pour, and the boat on the scale again. The tare was not touched in between.
:::

You could rinse the boat, if there is going to be water in the flask anyway. Or you put the boat back on the scale. It says 0.06 g. So 5.02 − 0.06 = 4.96 g went into the flask, and you know it without catching a single grain.

::: definition def:wei-by-difference (Weighing by difference) {lean="none: a definition, with nothing to prove"}
In **weighing by difference** you weigh the vessel with the sample before you take the portion out, and again afterwards. The mass of the portion is
$$ m = m_\mathrm{before} - m_\mathrm{after}. $$ {#eq:wei-by-difference}
You weigh what the sample leaves, and not the place where it goes.
:::

With an analytical balance people do this with a [weighing bottle]{.idx}, a small glass with a lid. @fig:wei-bottle-twice has the three steps.

::: figure fig:wei-bottle-twice {fig=f2-04-bottle-twice width=1}
A portion of powder by difference. The bottle is closed whenever it stands on the pan. The numbers are an example.
:::

::: example ex:wei-bottle-twice (One portion from a bottle)
The closed bottle weighs 24.8613 g. Powder is tapped into a beaker, and the closed bottle weighs 22.7245 g. How much powder is in the beaker?
$$ m = \qty{24.8613}{g} - \qty{22.7245}{g} = \qty{2.1368}{g}. $$
Nobody has weighed the empty bottle, and nobody needs to. For a second portion you tap again and weigh once more: the last reading of the first portion is the first reading of the second. Three portions take four weighings and not six.
:::

Now ask what the difference forgives. Suppose that the balance shows everything 0.0020 g too high. Both readings are too high by that, and the difference does not notice. A fingerprint that was on the bottle before the first weighing is there in the second one too, and it goes out as well.

It forgives nothing that happens between the two readings. A new fingerprint counts as powder that did not leave. Grains that fall beside the beaker count as powder that arrived, and that is the worst case, because no number will ever tell you. So a chemist holds the bottle with a strip of paper, tilts it over the mouth of the beaker, and looks at the bench afterwards.

## A small mass on a coarse scale {#sec:wei-share-of-the-step}

The difference has a price. There are two readings, and each of them has its own step.

A display with steps of $d$ hides where you are between two steps. F3, Chapter 1, turns this into a standard uncertainty: $d/\sqrt{12}$, a little less than a third of a step. For a difference the squares of two of them add, so
$$ u = \sqrt{\frac{d^2}{12} + \frac{d^2}{12}} = \frac{d}{\sqrt{6}} = \qty{0.41}{}\,d. $$ {#eq:wei-two-steps}

This is the same number of grams, whether you weigh a spoon of salt or a bag of flour. As a share of the mass it is not the same at all.

::: example ex:wei-kitchen-scale (Three spoons on a kitchen scale)
A kitchen scale has steps of 1 g. What share of the mass does the step hide, when you weigh 5 g, 50 g and 250 g by difference?
$$ u = \frac{\qty{1.0}{g}}{\sqrt{6}} = \qty{0.41}{g}. $$
For 5 g that is $0.408/5 = 8.2$ percent. For 50 g it is 0.82 percent, and for 250 g it is 0.16 percent. A pocket scale with steps of 0.01 g hides a hundred times less: at 5 g it is 0.08 percent.
:::

@fig:wei-share-of-the-step draws this for all masses. Every line falls in the same way: ten times the mass has a tenth of the share. Each of them crosses the dashed line at 41 of its own steps. That is worth keeping. *A mass by difference needs at least 41 steps, if the display is to hide no more than one percent of it.* Any other fault of the scale comes on top.

::: figure fig:wei-share-of-the-step {fig=f2-04-share-of-the-step width=0.8 interactive=step-and-mass}
How much of a mass the step hides, as one standard uncertainty in percent, for three scales. The mass is weighed by difference. Each mark on an axis is ten times the one before. The dot is the 5 g on a kitchen scale.
:::

There are two ways out when a mass is too small. Take a finer scale, or take more of the sample. A chemist who can choose takes the second one first, because it costs nothing.

A pocket scale with steps of 0.01 g costs little, and it is good enough for all home labs of this volume. Many of these scales run on a button cell. Keep the scale and its cell away from small children: a child who swallows a button cell needs a hospital at once.

## A solid that drinks from the air {#sec:wei-drinks-air}

Salt in a shaker sticks together on a damp day. The grains have taken water from the air. With table salt it is only a nuisance, but some solids do it so fast that you can watch it on the display. You put the solid down, and the number climbs, as on the upper curve of @fig:wei-drinks-air. Sodium hydroxide is one of them, the white solid that burns skin and eyes and that only a trained person takes from its bottle.

::: figure fig:wei-drinks-air {fig=f2-04-solid-that-drinks-air width=0.8}
A solid that takes up water, in an open boat and in a closed bottle. This is a sketch of the form of the two curves. How fast the upper one climbs depends on the solid, its grains and the air, so the axes have no numbers.
:::

Which of the climbing numbers is the right one? None of them. By the time you have read it, it is history. Do not wait for the display to stand still, as you did with the warm flask. It will not.

The closed bottle ends the race. The water of the room stays outside, and both readings stand still. The solid meets the air only while it falls. What it had taken up earlier is still in it, and no way of weighing takes that out again. So the lid of the stock bottle goes on at once, and not when the work is done.

## The last grains {#sec:wei-last-grains}

The instruction says 5 g. You have 4.93 g in the boat. How do you get the rest in without a landslide?

Hold a little powder on the spatula above the boat, nearly level, and tap its handle with a finger, as in @fig:wei-spoon-and-tap. A tap lets a few grains go. A turn of the wrist lets the whole heap go.

::: figure fig:wei-spoon-and-tap {fig=f2-04-spoon-and-tap width=1}
(a) Single grains, with a finger that taps the spatula. (b) Too much in the boat: the surplus goes to the waste for this substance, and never back into the bottle.
:::

And if it is too much? Take some out with a clean spatula, and do not put it back into the bottle. The grains have been on a spatula, in a boat and in the air. If they carry something, a gram saved spoils a whole bottle, and nobody who uses the bottle after you will know. So take small portions, and there is little to throw away.

But does it have to be 5.00 g? Nearly never. Beginners spend ten minutes on the last hundredth of a gram. Someone with practice stops at 4.97 g, writes 4.97 g, and computes with it. The mass has to be known. It does not have to be round.

::: pitfall pit:wei-target-and-reading (The number that was wanted)
"Weigh about 5 g, exactly" sounds like a joke, and it is a clear order. "About 5 g" says how much to take. "Exactly" says how well to know what you took. The number in the notebook is the one on the display, and never the one in the instruction.
:::

::: check chk:by-difference
1. A bottle weighs 31.4163 g before and 30.9021 g after a portion was tapped out. How large is the portion?
2. While the powder was tapped out, a few grains fell on the bench. Is the mass from question 1 too large or too small for what is in the beaker?
3. You need 2 g of yeast, to within 5 percent. Is a kitchen scale with steps of 1 g good enough? Is one with steps of 0.1 g?
4. A pellet of a solid that takes up water lies on an open balance. Your partner says: "Wait until the number is steady." What do you say?
:::

You can now put a known mass of a solid where you want it. For a liquid most people do not weigh at all. They look at a line on a glass, and the water does not lie flat there.
