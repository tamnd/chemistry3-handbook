---
title: What the Leaf Takes
---

A leaf lies in white light. It looks green. What has it done with the light?

## Look behind the leaf {#sec:cfl-behind-the-leaf}

::: figure fig:cfl-missing {fig=p5-09-what-is-missing-makes-the-colour width=1}
A leaf in three views. Left, white light goes in and the rest comes out. In the middle, what a dye does: it takes a photon and gives nothing back. Right, two jumps of a green dye of the leaf, one for blue light and one for red. For green light there is no level at the right height.
:::

Put the leaf between a white lamp and a prism. The light that has passed is spread out into a strip. The strip is not green from one end to the other. It has two dark pieces. The blue is gone, and most of the red is gone. Green, yellow and a dark red are still there.

So the leaf has not added anything. It has taken two pieces away, and what you call green is the rest. The green light is the light with which the leaf does *least*.

Let us say it as a rule, because we shall use it on each page.

::: law law:cfl-missing-light (A dye gives the colour of the light that it leaves) {lean="none: a statement about lamps and eyes, seen with many spectra"}
A thing that only takes light has the colour of the light that is *left*. Its spectrum of absorption is a list of what is missing.
:::

The rule has two limits, and both come back later. Some things send out light of their own, such as ruby. And some things take nothing and have a colour in spite of it, such as the sky.

Which light can be missing? A photon of 700 nm has 1.77 eV, and one of 400 nm has 3.10 eV. If a molecule has a jump between these two, something is missing for our eye. If its first jump needs more than 3.1 eV, it takes ultraviolet light only, and we see nothing of that. Such a substance looks white or clear. It is not a substance without absorption. Its missing light is light that our eye cannot miss.

## Three dyes in one leaf {#sec:cfl-three-dyes}

The leaf has more than one dye. Two of them are green and are called chlorophyll a and chlorophyll b. Others are yellow and orange, and one of these is beta-carotene, the dye of the carrot. Their spectra have been measured for each dye by itself, in a clear solution. They are open to everybody [@omlcchlorophylla2026; @omlcchlorophyllb2026; @omlccarotene2026].

::: figure fig:cfl-leaf-spectrum {fig=p5-09-spectrum-of-a-leaf width=1}
Three dyes of a leaf, each one by itself in a solution. The height is the absorbance of one mole in a litre in a layer of 1 cm, divided by 1000. Measured [@omlcchlorophylla2026; @omlcchlorophyllb2026; @omlccarotene2026]. The strip below shows which light the wavelengths are.
:::

@fig:cfl-leaf-spectrum answers the question of the leaf. Each green dye has *two* bands, one in the blue and one in the red. Chlorophyll a takes most at 428 nm and at 662 nm, chlorophyll b at 453 and at 643 nm. Beta-carotene has its only visible band in the blue. Between 520 and 580 nm all three leave a gap, and there the green light passes.

One band can never make a green. It can take away one end of the rainbow, but not both. A good green needs two bites, and this is the reason why you never meet a green substance with one single hump in the middle of its spectrum.

::: example ex:cfl-leaf (The two jumps of the green dye)
*How much energy do the two bands of chlorophyll a stand for?*

The wavenumber is $10^7$ divided by the wavelength in nm. For 428 nm this is 23,400 cm⁻¹, and for 662 nm it is 15,100 cm⁻¹. With 8066 cm⁻¹ for each eV, the jumps have 2.90 eV and 1.87 eV.

*Look back.* Green light of 550 nm has 2.25 eV. It lies between the two jumps. A photon cannot use a part of its energy for the lower jump and keep the rest, so it goes on (Chapter 1 of this volume).
:::

## From a spectrum to a colour {#sec:cfl-to-a-colour}

Can we compute the green? Let us build a leaf on paper. This is a *model*: we mix the three spectra, three parts of chlorophyll a, one part of chlorophyll b and one part of beta-carotene. The parts are invented. We choose the amount so that one layer has an absorbance of 1.5 at the strongest place.

From the absorbance $A$ we get the part of the light that passes. We call it $T$:
$$ T = 10^{-A}. $$ {#eq:cfl-passes}

An absorbance of 0.3 lets one half pass, an absorbance of 1 a tenth, and an absorbance of 2 a hundredth. So the curve of $A$ is *not* the curve of the missing light. A hill of 2 and a hill of 4 look different on paper, and behind both it is dark.

Then we give the rest to an eye. The eye has three kinds of receivers for colours. Each adds up all the light that it can take, with its own weights, and reports one number. The weights are known from many people who compared lights [@wyman2013]. Three sums give the colour in @fig:cfl-layers.

::: figure fig:cfl-layers {fig=p5-09-layers-of-a-model-leaf width=1}
The model leaf in 1, 2, 4 and 10 layers. Each strip shows the light that passes, and the square has the computed colour of this light on white paper. Computed from the measured spectra. The mixture is invented.
:::

Now stack the leaves. Two layers have twice the absorbance, so the parts multiply: what the first one leaves, the second one meets.

| Layers | 450 nm | 550 nm | 660 nm | 690 nm |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0.13 | 0.89 | 0.16 | 0.97 |
| 2 | 0.02 | 0.79 | 0.03 | 0.95 |
| 4 | 0.0003 | 0.63 | 0.0007 | 0.90 |
| 10 | 0 | 0.31 | 0 | 0.76 |

The numbers are the parts that pass. Two things are worth a look. Two leaves are not twice as dark. The first one has taken nearly all the blue, and the second one finds little left to take. And look at the last column. The deep red beyond 680 nm passes better than the green. Behind ten layers it is the strongest light that is left. Our eye hardly sees this light, so the thick leaf is still green for us. For an eye that sees 690 nm as well as 550 nm, a thick leaf would be red.

A real leaf is more than a dye in water. It is full of small walls and air, and the light goes to and fro in it. So more of the green is taken than in our model. The lab @lab:cfl-through-the-leaf shows you a real one.

## No way back {#sec:cfl-no-way-back}

From a spectrum we got a colour. Now somebody shows you a yellow light. Which spectrum does it have?

::: figure fig:cfl-two-yellows {fig=p5-09-eye-has-three-answers width=1}
Two invented lights with the same computed colour. Left, a single band at 578 nm. Right, a band in the green at 545 nm and one in the red at 650 nm, and nothing between them. The bars below are the three answers of the eye.
:::

@fig:cfl-two-yellows has two lights that share no wavelength worth speaking of. The left one is yellow light. The right one is green light with red light, and nothing yellow is in it. The three answers of the eye are the same, and so is the colour. The screen of a phone uses this each time it shows you a lemon.

The reason is simple counting. A spectrum with one number for each nanometre has 300 numbers between 400 and 700 nm. The eye reports three. Nobody can get 300 numbers back from three. So many spectra belong to one colour, and only one colour belongs to a spectrum, for one lamp and one eye.

This is why a chemist does not write "yellow" and stop. A colour is a hint. The spectrum is the witness.

::: check chk:cfl-which-colour
@fig:cfl-check-colour shows what four invented solutions take away.

1. Which one is yellow, which one is purple, which one is green, and which one has no colour?
2. The dye of the yellow one is made ten times as strong. Does the hill move to other wavelengths?
3. Somebody says about the yellow glass: "It takes yellow light." What do you show him?
:::

::: figure fig:cfl-check-colour {fig=p5-09-check-which-colour width=1}
For the question. The four spectra are invented. The height is the absorbance.
:::
