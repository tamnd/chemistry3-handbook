---
title: Light as a meter
---

Fill a glass with pale blue water and look at a red lamp through it. Say that the glass takes away half of the red light. Now put a second glass of the same water behind the first. How much of the red light comes through both?

"Nothing" is a tempting answer: half is gone, and then the other half. It is wrong, and the reason turns a glass of blue water into a measuring instrument.

## Half of a half {#sec:sol-half-of-a-half}

The second glass does not know what the first one did. It gets the light that is left, and it takes half of that. A quarter comes through. A third glass leaves an eighth, as @fig:sol-light-through-glass shows.

::: figure fig:sol-light-through-glass {fig=p2-02-light-through-glass width=1}
Red light goes through four equal glasses of blue water. Each takes the same part of what it gets, here one half. The light halves, and the absorbance grows in equal steps.
:::

You know this pattern from the row of dilutions, where each step divided by the same factor. There the number of steps was in the exponent. Here it is again, so take the logarithm to bring it down.

::: definition def:sol-absorbance (Absorbance) {lean="none: a logarithm of a ratio, with nothing to prove"}
Light of the intensity $I_0$ enters a liquid, and the intensity $I$ comes out. The **absorbance** is
$$ A = \log_{10} \frac{I_0}{I}. $$ {#eq:sol-absorbance}
:::

An absorbance of 1 means that one tenth comes through, and 2 means one hundredth. One of our glasses has $\log_{10} 2 = 0.30$, and two of them have 0.60. The absorbances add, and the intensities do not.

Why does each layer take the same part? The light is taken away by the dye molecules, one at a time. A red ray that enters the liquid has some chance to meet a molecule that swallows it, and the chance is the same in each equal layer. It does not matter if you put more molecules in its way with a second glass or by twice the concentration in one glass.

::: derivation der:sol-absorbance (The absorbance counts molecules) {lean="none: the logarithm of a product of equal factors"}
Let a layer of the liquid let the part $10^{-a}$ through. After $n$ layers it is $10^{-na}$, so the absorbance is $na$: it is proportional to the length $l$ of the way through the liquid. Twice the concentration $c$ puts twice as many molecules into each layer, which is the same as two layers. So the absorbance is proportional to $c$ too, and
$$ A = \varepsilon c l. $$ {#eq:sol-beer-lambert}
The factor $\varepsilon$ belongs to the kind of molecule and to the colour of the light. It is the [molar absorption coefficient]{.idx}.
:::

This is the [[beer-lambert-law>|law of Beer and Lambert]]. We have derived it from two assumptions: each molecule acts by itself, and all of the light has one colour. Volume A1 tests it with an instrument.

::: example ex:sol-ink (Why the first glass looks like ink)
The first glass of the opening has $c = \qty{6.31e-6}{mol/L}$ of the blue dye. For red light of 630 nm its coefficient is $\varepsilon = \qty{1.30e5}{L/(mol cm)}$ [@vernier2025], and the glass is $l = \qty{6.0}{cm}$ wide. Then
$$ A = \varepsilon c l = \qty{4.92}{}, \qquad \frac{I}{I_0} = 10^{-\qty{4.92}{}} = \qty{1.2}{} \times 10^{-5}. $$
Of 83,000 parts of red light one comes through. The third glass has a hundredth of the dye and a hundredth of the absorbance, 0.049, and 89 percent of the light passes. In the fourth glass 1.1 percent is missing, and no eye sees that. This is the line in @sec:sol-two-ends where the colour ends.
:::

## A phone counts red light {#sec:sol-phone}

The eye is good at "darker" and bad at "how much darker". The camera of a phone gives a number. Each point of its picture has three of them, for red, green and blue, from 0 to 255. Our dye takes red light, so read the red one. The blue number hardly changes, and that is why the water looks blue. @fig:sol-phone-colorimeter shows the setup.

::: figure fig:sol-phone-colorimeter {fig=p2-02-phone-colorimeter width=1}
(a) The meter from above. (b) What the phone sees, with the red numbers for a glass that has 10 percent of the ink of glass one. Computed for a dye that obeys @eq:sol-beer-lambert.
:::

In the picture of the phone the red number is 231 for plain water and 139 for the blue water. Is the light then $139/231 = 60$ percent? No, and the mistake is easy to make.

::: pitfall pit:sol-pixel-is-not-light (Half the number is not half the light)
The number in a picture file is made for the eye and the screen, and not for counting. In the common format, called sRGB, a number $v$ between 0 and 255 stands for the part
$$ \left( \frac{v/255 + \qty{0.055}{}}{\qty{1.055}{}} \right)^{\qty{2.4}{}} $$
of the greatest light, if $v$ is above 10 [@css2026]. So 128 stands for 22 percent and not for 50. For 231 the rule gives 0.80, and for 139 it gives 0.26. The blue glass lets through $0.26/0.80 = 32$ percent, and its absorbance is 0.49.
:::

Many phones change the picture on top of this, to make it look better, and you cannot see how. Put both glasses into one picture, so that each change hits both. And do not trust the phone: test it with glasses that you know.

## Seven glasses that you know {#sec:sol-known-glasses}

You do not know how much dye is in your bottle, or how the phone treats red. You need neither. Call the first glass the stock, and make glasses with 0, 2, 4 and up to 12 percent of it, as in the section on dilution. Measure the absorbance of each, and draw it against the share. This is a [[calibration-line>|calibration line]]. @fig:sol-calibration-line has one, made by a computer.

::: figure fig:sol-calibration-line {fig=p2-02-calibration-line width=1}
Simulated, not measured. Above: seven known glasses, the line through them, and an unknown glass that is read with the line. Below: how far each point lies from the line. The program put 7.0 percent into the unknown glass.
:::

A second person now mixes a glass and does not tell you what is in it. Its absorbance is 0.347. Go from there across to the line and down to the axis, and you find 7.2 percent. The points lie 0.007 above or below the line, and on the axis this is an uncertainty of 0.15 percent. So the answer is $7.2 \pm 0.2$ percent. The program had put in 7.0. A miss of a little more than one uncertainty is no fault: about one set in five misses by as much or more.

Look at the lower part of the figure before you believe any line. When the distances go up and down with no order, the line fits. A bow in them says that it does not.

## Too dark to count {#sec:sol-too-dark}

Why not use the stock itself? It has the most dye, so it should give the best number. @fig:sol-line-bends shows what happens.

::: figure fig:sol-line-bends {fig=p2-02-line-bends width=1}
Computed for a phone that gets 1 percent of its red light from the side. The dashed line is @eq:sol-beer-lambert. The squares have the computed colours of the glasses.
:::

Some light reaches the phone without going through the dye. It comes round the glass, or from its rim, and is called [stray light]{.idx}. Say that it is 1 percent. For a pale glass this is nothing. But in the stock only one part in 83,000 comes through, and the phone sees the 1 percent of stray light and nothing else. It reports an absorbance of 2.0 for each dark glass, and 60 percent and 100 percent look the same.

The red number of a phone has a second fault. It takes in a broad band of colours, and the dye swallows some of them well and others badly. The badly swallowed ones come through and act like stray light.

The rule for the work is short. Keep the absorbance between 0.1 and 1. When a glass is too dark, dilute it by a known factor and measure again. That costs one more use of @eq:sol-dilution.

And the liquid must be clear. In a cloudy one the grains throw the light to the side, and the meter counts it as swallowed. The white cloud of magnesium carbonate would have a large absorbance and no colour at all.

::: check chk:light-as-a-meter
1. A glass has an absorbance of 0.70 for red light. You put two of them in a row. What is the absorbance of both, and what part of the light comes through?
2. You look through a glass from the side, where it is 6 cm wide, and then from above through 12 cm of the same liquid. What happens to $A$?
3. Which of the three numbers of a pixel do you use for a yellow dye, which takes blue light?
4. Your calibration line has the points 0, 0.30, 0.58, 0.81, 0.98 for 0, 6, 12, 18, 24 percent. What do you see, and what do you do?
5. A titration needs a reaction, and a colour meter needs a dye. Which one would you take for the vinegar, and which one for a blue sports drink?
:::
