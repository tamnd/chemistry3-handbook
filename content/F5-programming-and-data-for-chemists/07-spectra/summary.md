---
title: Summary
---

Four choices stand between the detector and the page. @fig:fou-summary has them in the order in which they are made.

::: figure fig:fou-summary {fig=f5-07-summary-spectra width=1}
From the light to the page: how long the record is, how often it is read, how softly it ends, and how it is smoothed. Under each choice stands what it buys and what it costs.
:::

1. *A transform asks for each wave: how much of you is in here?* It multiplies the readings with a wave and adds. The waves that do not fit cancel (@def:fou-dft). Nothing is lost, and the way back gives the readings again (@law:fou-there-and-back).
2. *The detector never saw the spectrum.* It saw all colours at once, for one path difference after the other (@def:fou-interferogram). A program made the rest (@mis:fou-what-the-detector-saw).
3. *The length parts the lines, and the step sets the fastest wave.* A record up to $L$ gives a width of about $1/L$ (@der:fou-length-and-line). A wave faster than half the rate of reading appears at a false place, and nothing warns you (@law:fou-half-the-rate). Zeros at the end help neither (@mis:fou-zeros-sharpen).
4. *Feet, noise and width can be exchanged for each other.* A soft end takes away the feet and makes the line wider (@ex:fou-windows). Smoothing takes away noise and height, and it leaves the area (@ex:fou-smooth). Only more light brings something new (@law:fou-many-scans).

So when you see a spectrum, ask for its four numbers before you ask what the lines mean. An honest page has them written under the axis.

## Formulas

| Formula | What it is good for | When it fails |
| ------------------------ | ------------------------ | ------------------------ |
| $Y_j = \sum_n y_n\,\mathrm{e}^{-\mathrm{i}2\pi jn/N}$ | how much of the wave with $j$ turns is in $N$ readings | for unequal steps; another program may use another factor |
| $\text{half rate} = 1/(2\Delta x)$ | the fastest wave that keeps its place | faster waves are there and nobody took them away before |
| $\text{width} = 0.603/L$, hard end | the narrowest line that a record can show | the lines are wider by themselves |
| $\text{width} = 1.000/L$, window of Hann | the same with a soft end | as above |
| $s_n = s_1/\sqrt n$ | the noise after $n$ scans | the instrument drifts |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------- | ------------ |
| $N$, $n$ | how many readings; the place of one, from 0 | @sec:fou-multiply-and-add |
| $j$ | full turns in the whole record | @sec:fou-multiply-and-add |
| $Y_j$ | the arrow for $j$ turns, in the unit of the readings | @sec:fou-clock-hands |
| $x$, $\Delta x$ | path difference; step from one reading to the next, cm | @sec:fou-two-ways |
| $L$ | the largest path difference in the record, cm | @sec:fou-burst |
| $\tilde\nu$ | waves in one centimetre, cm⁻¹ | @sec:fou-two-ways |
| $w(x)$ | the weight of a window, from 0 to 1 | @sec:fou-three-windows |
| $s_n$ | the noise after $n$ scans | @sec:fou-many-scans |
| `complex128` | a box with two decimal numbers, an arrow | @sec:fou-forward |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Why do the products cancel if you ask for a wave that is not there? (@sec:fou-multiply-and-add)
2. Why is there a burst in the middle of the record? (@sec:fou-burst)
3. Two lines will not part. What do you change, the length or the step? (@sec:fou-plan)
4. A wave of 90 turns is read 100 times in a second. What do you see, and why does no program notice? (@sec:fou-step)
5. What does a soft end buy, and what does it cost? (@sec:fou-three-windows)
6. What does a mean over five neighbours leave as it was? (@sec:fou-cost)
