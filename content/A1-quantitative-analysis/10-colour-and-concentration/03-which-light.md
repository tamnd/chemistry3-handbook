---
title: Which Light?
---

An eye that says "equal" may look at all colours at once. An instrument that says "0.413" may not, because each colour has its own $\varepsilon$. So somebody has to choose one light. Which one is the best, and how pure must it be?

## A dye draws its own picture {#sec:bee-spectrum}

Send light of one colour after the other through the same blue liquid, and write down the absorbance each time. The curve that you get is a **spectrum**, and @fig:bee-spectrum has a real one. The dye is methylene blue, which laboratories use to stain cells and which hospitals use as a medicine. Scott Prahl measured it in water, and he put a value for every second nanometre on the web, for everybody to use [@prahlmb].

::: figure fig:bee-spectrum {fig=a1-10-spectrum-and-colour width=1}
Methylene blue in water, 10 µmol/L in a cell of 1 cm. The dye takes red light, with a top near 664 nm. Blue light, near 450 nm, comes through almost untouched, and this is the light that you see. The small tooth at 656 nm is in the table of the source too; a dye in water has no band as narrow as this, so it probably comes from the measurement. The colours below the axis are near to real ones. Data from [@prahlmb].
:::

Read the figure from right to left. At 760 nm the dye does nothing. At 664 nm it takes four fifths of the light. At 450 nm it lets 97 parts in a hundred through. White light without its red looks blue. So if you want to measure a *blue* dye, you must look with *red* light. Beginners often choose the colour that they see. That is the light the dye does not touch: at 450 nm twice the dye changes the light from 97 to 95 parts.

This gives the first reason for the top of the curve. There each molecule catches most, and the smallest amount makes the largest change.

## The top or the flank {#sec:bee-top}

There is a second reason, and it is the better one. A knob on an instrument is never exactly where it says. Suppose that it is wrong by 1 nm. What does this do?

At the top the curve is flat. Between 660 and 670 nm, which is a whole 10 nm, the coefficient of methylene blue stays within 4 percent. On the flank, at 685 nm, it falls by 8 percent for *each* nanometre. @fig:bee-top-or-flank shows the same small mistake at both places.

::: figure fig:bee-top-or-flank {fig=a1-10-top-or-flank width=1}
The same mistake of 2 nm at the top and on the flank of methylene blue. At the top the reading hardly moves. On the flank it changes by 15 percent. Data from [@prahlmb], with straight lines between the points.
:::

So the usual advice is: *measure at the top of a broad band.* It is good advice and not a law. If a second dye takes the same light, leave the top and go to a place where the neighbour is quiet. If the liquid is far too dark at the top, a lower band may be the better choice. When you leave the top, you pay with a more careful knob, and with the subject of the next part.

## No light has one colour {#sec:bee-slit}

An instrument makes one colour out of white light with a prism or a grating, which spread the light into a fan, and with a **slit**, which cuts a small piece out of the fan. A narrow slit lets a narrow band of colours pass. But never a single colour: a slit of no width gives no light. The width of the band, in nanometres, is called the *bandwidth*. Good instruments reach 0.2 to 3 nm [@harveyac21spec]. A phone with a coloured filter has something like 100.

Why does it matter? Because the detector adds up *lights*, and only absorbances are proportional to the dye. Think of a band with two colours in it, equally strong. For one of them the liquid has $A = 1$ and for the other $A = 0.5$. The lights are 10 and 31.6 parts in a hundred, the mean is 20.8, and this is an absorbance of 0.68. The mean of the two absorbances would be 0.75. The light that comes through easily has the louder voice, and the reading is too low.

Now make the liquid twice as strong. The two absorbances are 2 and 1, the lights are 1 and 10, their mean is 5.5, and $A = 1.26$. Twice 0.68 would be 1.36. So the reading does not only sit too low. It *falls behind*, more and more, and the straight line bends.

::: figure fig:bee-slit {fig=a1-10-slit-wide-slit-narrow width=1}
Three bands of light on the spectrum of methylene blue, and what they do to the line. A band of 20 nm at the top reads 4 to 5 percent too low, and its line is nearly straight. The same band on the flank bends the line. A band of 2 nm on the flank is good. Computed from the data of [@prahlmb]; the light is taken as equally strong in the whole band.
:::

The table has the numbers of @fig:bee-slit. In its head stands the absorbance that light of one colour, at the middle of the band, would give. Look at the last column. At the top the reading is 4.6 percent too low for the strongest solution and 4.1 percent for the weakest. That is a slope which is a little smaller, and nobody minds: you measure your slope yourself. On the flank the same slit begins 1 percent too high and ends 28 percent too low.

| Band | $A = 0.25$ | $A = 0.5$ | $A = 1$ | $A = 1.5$ | $A = 2$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 nm at 665 nm | 0.250 | 0.500 | 1.000 | 1.500 | 2.000 |
| 20 nm at 665 nm | 0.240 | 0.479 | 0.957 | 1.434 | 1.909 |
| 2 nm at 685 nm | 0.250 | 0.499 | 0.998 | 1.494 | 1.990 |
| 20 nm at 685 nm | 0.253 | 0.474 | 0.848 | 1.164 | 1.447 |

::: figure fig:bee-slit-slider {fig=a1-10-slit-slider interactive=slit-slider width=1}
Open the slit and watch the line. In print you see bands of 2, 10, 20 and 40 nm at 685 nm. In the web edition you choose the width of the band and its place on the spectrum of methylene blue.
:::

How narrow is narrow enough? Compare the band of the light with the band of the *dye*. The textbook of Harvey says that a tenth is good enough [@harveyac21spec]. The people at the National Bureau of Standards in the United States, who make the solutions with which others test their instruments, computed it for a band of the usual bell shape [@nbs26054]. With a tenth, the top reads 0.5 percent too low, and with a twentieth 0.1 percent. For most dyes in water, whose bands are 50 nm wide or more, a slit of 2 to 5 nm is fine. For the sharp lines of atoms in a flame it is hopeless, and they need another kind of lamp (Volume A3).

A slit is a bargain, too. Narrow gives a straight line, and it gives little light, so that the last digits begin to jump. Wide gives much light and a bend. You open it as far as the dye allows, and not further.

## What the empty cell takes {#sec:bee-blank}

The liquid stands in a small box with two clear walls, a *cell* or cuvette. It is usually 1 cm wide inside. The walls send some light back, the water takes a little, and so do all the other things that you added. All this has nothing to do with the dye. So you measure a cell first that has everything in it except the dye, and call its light 100 percent. This cell is the **blank**.

::: figure fig:bee-blank {fig=a1-10-cuvette-and-blank width=1}
The blank goes first. What it loses, at the walls and in the water, the sample loses too. The quotient of the two lights belongs to the dye.
:::

::: example ex:bee-blank (What happens without a blank)
In 1977 the National Bureau of Standards measured solutions of potassium dichromate at 235 nm, against air [@nbs26054, p. 16]. The cell with the solvent let 88.925 percent through. The weakest solution let 50.060 percent through, and the strongest 4.958 percent.

*With the blank*, the weakest has $T = 50.060/88.925 = 56.295$ percent, so $A = 0.2495$. *Without it*, $A = -\log_{10} 0.50060 = 0.3005$. That is 20 percent too much.

The strongest has $A = 1.2537$ with the blank and 1.3047 without it, 4 percent too much.

In both cases the difference is 0.051, the absorbance of the empty cell. Absorbances add, so a forgotten blank adds the same amount to each, and it hurts the pale ones most.
:::

Now you see how a cell should be treated. A fingerprint on the wall is an absorbance that only one of the two measurements has. So hold a cell at its rough sides, wipe the clear ones with soft paper, and put it in with the same side to the lamp each time. Ordinary glass and plastic take light below about 300 nm, and there the cell must be quartz [@harveyac21spec].

A blank takes away what *adds*. It cannot repair what a soup does to the dye itself, and it cannot take away a colour that only the sample has. Chapter 11 is about both.

## One dye, two spectra? {#sec:bee-two-spectra}

In @fig:bee-two-spectra you see two pictures, each with two curves. One pair is the same dye twice, at two concentrations. The other pair is two dyes. Which is which?

::: figure fig:bee-two-spectra {fig=a1-10-one-dye-two-spectra width=1}
Left and right: two solutions each. Below: the same curves, each divided by its own highest value. One pair becomes one curve, and that pair is one dye. The dyes are invented.
:::

Height is not a sign of a substance, because height is how much there is. Shape is. If one curve is the other one times a number *at each wavelength*, it can be the same dye. Divide the two curves, point by point: one dye gives a flat line. In a study at Valencia, 25 to 40 percent of the students did not see that two such curves can be one dye at two concentrations [@domenech2010]. The mistake is easy to make in one more way. If the picture shows $T$ and not $A$, the curves of one dye do *not* differ by a factor, and then nothing fits.

::: check chk:bee-choose-a-light
@fig:bee-check-light has the spectra of two invented dyes, P and Q, for 1 mg/L of each.

1. You want to measure P in a solution that has only P in it. Which wavelength do you take, and why?
2. You want to measure P beside Q, with one single reading. Which wavelength now?
3. You want both, with two readings. Which two?
4. A friend wants to measure Q at 480 nm, "because the curve goes up so steeply there, so it is sensitive". What do you say?
:::

::: figure fig:bee-check-light {fig=a1-10-check-choose-a-light width=1}
For the check. P has its top at 520 nm and a second, lower one at 600 nm. Q has its top at 510 nm and takes nothing beyond 580 nm.
:::
