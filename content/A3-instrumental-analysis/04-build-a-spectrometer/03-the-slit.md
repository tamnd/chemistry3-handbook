---
title: The Slit
---

## A line is a picture of the slit {#sec:grt-slit-makes-line}

You look at a lamp whose gas sends out one sharp green line. In your box it is not a thin stroke. It is an upright band with a width of its own. Why?

Is the light of the lamp so broad? No. The green light of a thin gas covers far less than a tenth of a nanometre, and your band covers three. Is it the film? No, it could show 0.4 nm or better (@ex:grt-ten-thousand). Look at the other end of the box. There is the gap between the cards, the **slit**, half a millimetre wide, and light comes from every part of it. The left edge of the gap sends its green light, and so does the right edge. The camera sees the whole gap, in green, moved to the side.

So *a line in a spectrum is a picture of the slit.* Each colour in the light makes one picture. Red makes a red gap, green a green one, and in white light there are so many that they lie on each other without an end.

This answers the question of the first page. Make the slit half as wide, and the picture gets half as wide (@fig:grt-slit-line).

::: figure fig:grt-slit-line {fig=a3-04-slit-makes-the-line width=1}
The green line at 546 nm in a box of 300 mm, through three slits. The line is a picture of the slit, so its width in nanometres follows the slit. The height is the light in one step of 1 nm. A model with a film that is without fault.
:::

How wide is that in nanometres? You have the number already. One millimetre of the scale is worth 5.9 nm near the green, so a slit of 0.5 mm gives $0.5 \times 5.9 = 3.0$ nm.

::: definition def:grt-bandwidth (Spectral bandwidth) {lean="none: a definition of a width, with nothing to prove"}
The **spectral bandwidth** of an instrument is the width, in nanometres, of the band that it shows when light of one single wavelength comes in. It is measured at half of the height.
:::

Do not mix it up with the *width of a band of a substance*. A dye has its own band, 50 or 100 nm wide, and no slit makes that narrower. The bandwidth belongs to the instrument.

| Slit, mm | 0.1 | 0.2 | 0.3 | 0.5 | 1 | 2 |
| --- | --: | --: | --: | --: | --: | --: |
| Bandwidth at 546 nm, nm | 0.6 | 1.2 | 1.8 | 3.0 | 5.9 | 12 |

::: example ex:grt-half-a-slit (Less than half of the light)
Your slit is 0.5 mm wide. You replace it by one of 0.2 mm. What do you win and what do you pay, for a lamp with sharp lines and for a white lamp?

*The width.* The band goes from 3.0 to $0.2 \times 5.9 = 1.2$ nm.

*The light of a sharp line.* All of it comes through the gap. The gap is now two fifths as wide, so two fifths of the light are left.

*The light of a white lamp.* Again two fifths come through the gap. If you now ask how bright one place on the scale is, the answer is two fifths as well.

*The noise.* If the shot noise decides, the signal-to-noise ratio falls with the root of the light (@sec:noi-root), to $\sqrt{0.4} = 0.63$ of what it was.

*Is it sensible?* You pay with light and get detail. For a sharp line that is a good bargain. For a dye with a band 80 nm wide the 3.0 nm were already fine, and you only make the picture darker.
:::

## Two lines or one? {#sec:grt-two-lines-or-one}

Mercury sends out two yellow lines, 2.1 nm from each other. **A broken lamp with mercury lets out a poisonous metal vapour, so nobody opens such a lamp, and none is used in this chapter.** We take them from a table and from the file of a laboratory.

Can your box show them as two? With a slit of 0.5 mm each line is a picture 2.9 nm wide in the yellow, and their middles are only 2.1 nm apart. The pictures lie on each other, and you see one broad yellow band. With a slit of 0.3 mm the pictures are 1.8 nm wide, and there is a dark gap between them (@fig:grt-how-wide).

::: figure fig:grt-how-wide {fig=a3-04-how-wide-a-slit interactive=how-wide-a-slit width=1}
Two yellow lines, 2.1 nm apart, in a box of 300 mm. In print you see slits of 0.2, 0.4 and 0.8 mm. In the web edition you open the slit yourself and watch when the two lines melt into one, and how much light you win.
:::

The rule is simple. Two sharp lines stand apart if the bandwidth is smaller than their distance. If you want to see them apart, you can close the slit or build a longer box. A longer box needs no smaller slit, because each millimetre is worth less.

::: check chk:grt-which-slit
@fig:grt-check-lines shows the same two lines, through three slits: 0.15, 0.5 and 1 mm. The box is 300 mm long. Which picture belongs to which slit, and in which of them would you say that the lamp has *one* line?
:::

::: figure fig:grt-check-lines {fig=a3-04-check-one-line-or-two width=1}
For @chk:grt-which-slit. The three curves are drawn with the same height. A model.
:::

## A band through a slit {#sec:grt-band-through-slit}

Lines are one kind of question. The more common one in a laboratory is a cup of something coloured. Its spectrum has no lines. It has a band, a broad hill of absorbance.

What does a wide slit do to a hill? At each place the detector adds up the light of a piece of the spectrum. At the top of the hill it also gets light from the two sides, where more comes through. So the top reads too low. In the valley it is the other way round. The slit smooths the hill, as the mean of many points smooths a curve in @sec:noi-smooth.

::: figure fig:grt-band {fig=a3-04-band-through-a-slit width=1}
A band with an absorbance of 1 and a width of 20 nm at half of its height, seen with a bandwidth of 1, 5 and 20 nm. The wide slit makes the top low and the feet broad. Computed for a slit whose band of light is a triangle, with equal light at each wavelength. The band is a model.
:::

Here is how much of an absorbance of 1.000 is left at the top (@fig:grt-band). The first column is the width of the band of the substance, at half of its height.

| Band of the substance | 1 nm | 2 nm | 5 nm | 10 nm | 20 nm |
| --- | --: | --: | --: | --: | --: |
| 10 nm | 0.995 | 0.981 | 0.883 | 0.614 | 0.306 |
| 20 nm | 0.999 | 0.995 | 0.971 | 0.883 | 0.614 |
| 100 nm | 1.000 | 1.000 | 0.999 | 0.995 | 0.981 |

Look along the diagonals. The same numbers come again. A band of 20 nm with a slit of 5 nm would be the same question as a band of 100 nm with a slit of 25. Only the ratio of the two widths counts. With a ratio of one tenth the top loses half a percent, and this is the rule of thumb from A1 (@sec:bee-slit): *the bandwidth should not be more than a tenth of the width of the band.*

So you can choose a slit for a band. Food colours have bands of 50 to 100 nm. A tenth is 5 to 10 nm, and your box with 3 nm is good enough. The gas of a flame, with its atoms, has lines a thousand times narrower than that. No slit of this chapter is of any use there, and Chapter 6 needs another idea.

## The price in light {#sec:grt-price}

Then why not close the slit as far as you can, to be on the safe side?

Because you pay in light, and in a machine you pay twice. A machine has a slit in front of the grating and a second one behind it (@sec:grt-monochromator). Half of the width lets half of the light into the machine. Out of the spread colours the second slit then cuts half as many nanometres. So a quarter of the light of a white lamp reaches the detector, and a tenth of the width leaves a hundredth.

::: figure fig:grt-light-or-detail {fig=a3-04-light-or-detail width=1}
What a slit gives and what it costs. The absorbance at the top of a band 20 nm wide falls when the slit opens. The error from too little light falls, too. Between them lies a bandwidth at which the two are equally large. A model instrument with two slits and shot noise.
:::

With less light the number trembles more. So there are two errors, and they go in opposite directions (@fig:grt-light-or-detail). A narrow slit gives a true value that jumps. A wide slit gives a calm value that is wrong. The calm wrong value is the more dangerous one, because nothing on the display warns you.

The rule for work is short. Take the widest slit that does not change the top of your band. Test it: measure once, close the slit to half, and measure again. If the absorbance stays, the first slit was narrow enough. If it goes up, close the slit again and repeat.

::: check chk:grt-choose-a-slit
A dye has a band 60 nm wide. The instrument lets you choose bandwidths of 0.5, 1, 2, 5 and 10 nm. Which one do you take first, and how do you test your choice?
:::
