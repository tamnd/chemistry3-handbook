---
title: The Same Parts for More Money
---

## Out comes one colour {#sec:grt-monochromator}

An instrument that sorts light and gives a number for each wavelength is a **spectrometer**. Your box is one, since it has a scale. Now we open the machine, on paper. The first part is a gap, and behind it is a grating. You know both. Then comes something new: a second gap (@fig:grt-slit-grating-slit).

::: figure fig:grt-slit-grating-slit {fig=a3-04-slit-grating-slit width=1}
A monochromator from above. White light comes in through the first slit. A curved mirror makes its rays run side by side, the grating sorts them, and a second mirror throws the colours on a wall with the second slit. Only one colour goes out. When the grating turns, another colour meets the slit.
:::

In your box all colours land beside each other, and the camera takes them all at once. Here there is a wall where the camera would be, and a gap in the wall. One small piece of the spectrum goes out through it. Everything else hits the wall, which is black.

::: definition def:grt-monochromator (Monochromator) {lean="none: a definition of a device, with nothing to prove"}
A **monochromator** is a box with a slit, a grating and a second slit. White light goes in, and a narrow band of wavelengths that you can choose goes out.
:::

How do you choose? The two slits stand still. You turn the grating. It is a mirror with lines on it, and the light comes to it at an angle $\alpha$ and leaves it at an angle $\beta$. Then both sides have an extra piece of the way, and the rule becomes $d(\sin\alpha + \sin\beta) = m\lambda$. For your film the light came in straight, so $\alpha$ was zero.

::: figure fig:grt-turn {fig=a3-04-turn-the-grating interactive=turn-the-grating width=1}
Turn the grating. In print you see three positions and the colour that meets the slit in each. In the web edition you turn it yourself, and you see which guest from the second order comes through as well.
:::

A small motor turns the grating in tiny steps, and at each step the detector reads the light. So the machine walks through the spectrum (@fig:grt-turn). This is slow, a minute or more for a spectrum. But the sample gets only one colour at a time, and the detector can be the best that there is, because you need only one.

## All colours at once {#sec:grt-row-of-detectors}

The other way is the one of your box. Leave out the second slit, let the grating stand still, and put a row of small detectors where the colours land (@fig:grt-row). There may be a thousand or more of them side by side, on a chip a few centimetres long. Each one reads its own colour, all at the same time.

::: figure fig:grt-row {fig=a3-04-row-of-detectors width=1}
No second slit. The colours fall on a row of detectors, and each of them reads one piece of the spectrum at the same moment. The row is drawn with 16 detectors; a real one has a thousand or more.
:::

Which is better? It depends on what you want.

| | One slit after the other | A row of detectors |
| --- | --- | --- |
| Time for a spectrum | about a minute | less than a second |
| Moving parts | the grating turns | none |
| Stray light | low, because the wall stops the rest | higher, because all colours are in the box at once |
| What it is good for | dark samples, exact values | things that change quickly, many samples |

With the row the sample stands *before* the grating, in the white light. In the slow machine it stands behind the second slit, in light of one colour. That is kinder to a sample that light can harm.

## Your box and the machine {#sec:grt-cardboard}

Now put the two side by side (@fig:grt-cardboard). The five boxes of this volume are in both of them.

::: figure fig:grt-cardboard {fig=a3-04-cardboard-beside-machine width=1}
The cardboard box and a machine for a laboratory. Equal parts have equal colours: source, sample, selector, detector, number. The machine sends half of the light through a blank.
:::

| Part | Your box | A machine | What the money buys |
| --- | --- | --- | --- |
| Light | a lamp behind paper | a lamp with a steady supply, and a second one for the ultraviolet | light that stays, and more colours |
| Slit | two cards, 0.5 mm | cut metal, down to 0.02 mm | a narrow band |
| Selector | a film with 500 lines in 1 mm | a mirror with 1,200 lines in 1 mm, in a longer path | more light left at a narrow band |
| Darkness | tape and black paper | black metal walls, filters, often two monochromators | a high roof |
| Blank | a second picture | a second beam, at the same time | no drift (@sec:noi-two-beams) |
| Detector | the chip of a phone, which bends the values | a chip or a tube whose reading follows the light | numbers without a curve |
| Scale | a ruler | a motor, checked with a lamp of known lines | a tenth of a nanometre |

The numbers in the third column are typical for a model machine and not for a certain one.

So what did the money buy? Not a new idea. The rule is the same, and your film is not bad. It bought narrow slits with enough light behind them, darkness, and a scale that somebody checks. And a second beam, so that nobody has to change the cup by hand.

It did not buy more pixels. @sec:grt-more-pixels says why this would not have helped.

## A real instrument with a wrong scale {#sec:grt-open-instrument}

Is a machine with a finer slit always right? Here is one that you can look into, because its builders opened everything.

A group of astronomers, most of them in Vietnam, built a spectrometer for a small telescope [@phanthanh2025]. Its walls come out of a 3D printer. It has a slit of 0.025 mm, a grating with 1,200 lines in a millimetre, lenses, and a camera. The builders published the drawings, and they published the pictures and the files, too [@nguyenlamp2025]. One of the files is the spectrum of a fluorescent lamp in front of the telescope. We redraw it in @fig:grt-mercury.

::: figure fig:grt-mercury {fig=a3-04-spectrum-of-mercury width=1}
The spectrum of a fluorescent lamp in the open file, from 409.6 to 646.7 nm. The marks show where four lines of mercury should stand [@barreto2019]. The coat of the lamp makes the broad hills. The small line near 615 nm is not in our table, and we do not name it. The builders joined the pictures by hand, with one seam near 475 nm, and they fitted the brightness of each piece to its neighbour by eye. So places can be compared here, but not the heights of lines that stand far apart. The last point of the file, a jump at its edge, is left out. Data of [@nguyenlamp2025], redrawn.
:::

There is mercury in such a lamp, and its lines have been measured so well that they are used as marks. So nobody has to believe the scale of the instrument. The lamp tests it.

::: example ex:grt-hanoi (Four lines and four errors)
Where does the file put the four lines, and how far off is that? We read each line in one way: the middle between the two places where it has half of its height, measured from the light beside it.

| Line in the table, nm | Place in the file, nm | Difference, nm | Width in the file, nm |
| --: | --: | --: | --: |
| 435.83 | 435.79 | −0.04 | 1.35 |
| 546.07 | 545.94 | −0.13 | 1.81 |
| 576.96 | 576.87 | −0.09 | 0.46 |
| 579.07 | 579.10 | +0.03 | 0.44 |

So the scale is right to about a tenth of a nanometre (@fig:grt-four-errors).

*Is it sensible?* A tenth of a nanometre is seventy times better than your box. And it is still larger than what the file seems to promise: its points are only 0.02 nm apart. *The step between two points is not the error of the scale.*
:::

::: figure fig:grt-four-errors {fig=a3-04-four-lines-four-errors width=1}
The differences of @ex:grt-hanoi, with a bar for the width of each line at half height. Three lines are read too low and one too high, so no single shift repairs the scale.
:::

Now look at the signs. Three lines stand too low and one stands too high. Two of them are neighbours, the yellow pair, and even these two have opposite errors. If you move the whole scale by 0.1 nm, one line gets better and another one worse. Where can that come from?

The builders tell us how they made the scale. They compared the lines in the light of the sun with an atlas and set the marks by hand. A mark set by hand is good to a part of the width of a line. Between two marks the scale is a guess. This is honest work, and because the file is open, everybody can find the tenth of a nanometre. In @lab:grt-four-mercury-lines you do it yourself.

There is a second lesson in the green line. It is not even: it leans to one side. If you read its highest point and not its middle, you get 546.16 nm, and the difference is +0.09 instead of −0.13. The same line in the same file is too high or too low, depending on your rule. So say which rule you used.

## A page of data {#sec:grt-page-of-data}

You cannot open every machine, and you do not have to. Its maker prints a page of data. After this chapter you can read it.

| Line on the page | What it means | Ask |
| --- | --- | --- |
| Range | the wavelengths that it reaches | is my band inside? |
| Bandwidth | the picture of the slit (@def:grt-bandwidth) | is it a tenth of my band? |
| Error of the wavelength | how wrong the scale may be | does it matter for my question? |
| Stray light, at a stated wavelength | the roof (@sec:grt-lost-light) | is my darkest sample well below it? |
| Range of the display | the numbers that it can print | is it higher than the roof? Then the top part is empty. |
| Points in a nanometre | how fine the drawing is | nearly nothing |

::: check chk:grt-page
@fig:grt-check-page is the page of a model instrument. You want to measure a band that is 20 nm wide, and your strongest sample has an absorbance of about 2.3. Which two lines on the page tell you that this instrument is the wrong one?
:::

::: figure fig:grt-check-page {fig=a3-04-check-page-of-data width=0.9}
For @chk:grt-page. An invented page, as a maker would print it.
:::

You now know what a slit, a grating and darkness can do. They give one narrow band of light. In Chapter 5 the detector moves to the side of the beam and looks for light that the sample itself sends out. Chapter 6 needs light that is narrower than any slit can make it. And Chapter 7 does something that sounds mad: it takes the slit away, lets all colours in at once, and sorts them afterwards with a sum.
