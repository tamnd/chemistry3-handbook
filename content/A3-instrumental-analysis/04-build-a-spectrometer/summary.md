---
title: Summary
---

What did the money buy? Narrow slits with enough light behind them, darkness, and a scale that somebody checks. The rule that sorts the light is the same in the box and in the machine. @fig:grt-summary has the four parts that decide.

::: figure fig:grt-summary {fig=a3-04-summary-what-money-buys width=1}
Four parts of a spectrometer, what each of them decides, and what it does in the box of this chapter.
:::

- *A grating* sends each wavelength in its own directions, where the waves from all slits are in step (@law:grt-orders).
- *The largest order* is the largest whole number in $d/\lambda$. From the second order on the fans lie on each other for a film with 500 slits in a millimetre (@ex:grt-four-orders).
- *Many slits make a line narrow.* The smallest difference is $\lambda/(mN)$ for $N$ slits in the light (@law:grt-slits-in-light).
- *A place on the ruler becomes a wavelength* through three lengths. Each has an error, and the largest one decides (@ex:grt-own-error).
- *One known line* takes the errors of the film and of the length out of the scale (@sec:grt-known-line).
- *A line is a picture of the slit.* Its width in nanometres is the bandwidth (@def:grt-bandwidth).
- *A tenth:* the bandwidth should not be more than a tenth of the width of the band (@sec:grt-band-through-slit).
- *A narrow slit costs light*, and in a machine with two slits it costs twice (@sec:grt-price).
- *Stray light builds a roof* over the absorbance at $-\log_{10} s$, and it makes everything below the roof too low (@eq:grt-stray).
- *Light of half the wavelength* comes to the same place in the second order. A filter stops it (@ex:grt-second-order).
- *A monochromator* lets one narrow band out, and a turning grating chooses it (@def:grt-monochromator). A row of detectors reads all colours at once.
- *The step between two points is not the error of the scale.* An open instrument with steps of 0.02 nm was wrong by 0.1 nm (@ex:grt-hanoi).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------ | ------------ | ------------------------------ |
| $d\sin\theta = m\lambda$ | @eq:grt-orders | the light falls straight on the grating |
| $\Delta\lambda = \lambda/(mN)$ | @eq:grt-smallest | the slits decide, and not the gap at the entrance |
| $\lambda = d\,x/\sqrt{x^2+L^2}$ | @eq:grt-scale | first order, and the zero of the scale is at the slit |
| $A_\text{read} = -\log_{10}\left((1-s)10^{-A}+s\right)$ | @eq:grt-stray | the same share $s$ always arrives |

## What goes wrong, and what helps

| You see | The reason | What helps |
| --- | --- | --- |
| all wavelengths too high or too low by about the same share | the spacing of the film or the length of the box | one known line |
| a line as wide as a finger | the slit | close it, or build a longer box |
| the top of a sharp band is too low | the bandwidth is too large | a slit of a tenth of the band |
| the numbers tremble | too little light | open the slit, if the band allows it |
| a flat top, always at the same absorbance | stray light | black paper, tape, a thinner sample |
| a band where the substance has none | a guest from the second order | a filter |
| a fine drawing of a broad line | many points, wide slit | nothing; look at the bandwidth |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $d$ | spacing of the grating, in nm | @def:grt-grating |
| $\theta$ | angle from the straight way | @eq:grt-orders |
| $m$ | order, a whole number | @eq:grt-orders |
| $N$ | number of slits in the light | @eq:grt-smallest |
| $L$ | length from the scale to the film, in mm | @eq:grt-scale |
| $x$ | place on the scale, in mm | @eq:grt-scale |
| $s$ | share of stray light, no unit | @eq:grt-stray |

## Six questions for tomorrow

Close the book and answer them a day from now. The section in brackets has the answer.

1. Why is the lamp in the middle still white? (@sec:grt-two-slits)
2. How many orders has light of 700 nm behind a film with 1,000 slits in a millimetre? (@sec:grt-how-many-orders)
3. Which of the three errors of the box is the largest? (@sec:grt-own-error)
4. What does a line in a spectrum look like if the slit is a round hole? (@sec:grt-wrong-ideas)
5. An instrument never shows more than 1.7. How large is its stray light? (@sec:grt-find-stray)
6. A picture has 0.2 nm for each pixel. What do you know about the bandwidth? (@sec:grt-more-pixels)
