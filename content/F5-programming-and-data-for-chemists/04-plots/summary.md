---
title: Summary
---

Two bars had the numbers 102 and 100, and one was twice as high. Nobody had written a wrong number. @fig:plt-summary has what to ask before a plot leaves your desk.

::: figure fig:plt-summary {fig=f5-04-summary-plots width=1}
Eight lines to go through before you send a plot. A program can help with the first seven, and only a person with the last.
:::

1. *A plot is a rule.* A number goes the same share of the way on the page as on its axis (@der:plt-scale). The rule has four ends, and somebody chose them.
2. *Ticks are for counting.* Take steps of 1, 2 or 5 times a power of ten, and say quantity and unit in words (@alg:plt-ticks).
3. *A bar is a length, and a point is a place.* The bar must begin at zero (@law:plt-bar-from-zero). The point need not. When there are few readings, show each of them.
4. *A little line needs its sentence.* It can be the scatter, the uncertainty of the mean or an interval. Say which one, and how many readings there are (@sec:plt-three-bars).
5. *Colours must differ in lightness.* Then they survive other eyes and a printer without colour (@def:plt-lightness). Say each thing twice: with a colour, and with a letter or a pattern.

## Formulas

| Formula | What it is good for | When it fails |
| ------------------------ | ------------------------ | ------------------------ |
| $p = a + \dfrac{v - \text{lo}}{\text{hi} - \text{lo}}(b - a)$ | from a number to its place on the page | when $\text{lo} = \text{hi}$; on a logarithmic axis take the logarithms |
| $v = \text{lo} + \dfrac{p - a}{b - a}(\text{hi} - \text{lo})$ | from a place back to the number, to read an old plot | finer than one pixel it says nothing |
| $\dfrac{h - f}{l - f}$ | how many times longer the bar of $h$ is, when the axis begins at $f$ | it is the true ratio only for $f = 0$ |
| $s$, $\ s/\sqrt{n}$, $\ t\,s/\sqrt{n}$ | the three lines at a mean of $n$ readings | with two or three readings; then show the points |
| $116\sqrt[3]{Y} - 16$ | the lightness, from the share $Y$ of the full light | near black, for $Y < 0.009$ |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------- | ------------ |
| $\text{lo}$, $\text{hi}$ | the numbers at the two ends of an axis, in the unit of the quantity | @sec:plt-share |
| $a$, $b$ | the places of these ends on the page, in pixels | @sec:plt-share |
| $s$ | standard deviation of the readings, in their unit | @sec:plt-three-bars |
| $t$ | the factor for an interval of 95 percent, 2.26 for ten readings | @sec:plt-three-bars |
| $Y$ | the share of the full light that a colour gives, without a unit | @sec:plt-lightness |
| `func(float64) float64` | a function that takes a number and gives one | @sec:plt-scale-go |
| `io.Writer` | something that takes what is written: a screen, a file, a test | @sec:plt-picture |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Where does 24 s stand on an axis from 0 to 60 s, between the pixels 60 and 460? (@sec:plt-share)
2. Why are ticks at 1, 2 and 5 better than ticks at 3? (@sec:plt-ticks-two)
3. Which plots need the zero, and which do not? (@sec:plt-bar)
4. Which three things can a little line at a mean be? (@sec:plt-three-bars)
5. What does a rainbow do to a smooth hill? (@sec:plt-rainbow)
6. How do you find out if a plot can be understood? (@sec:plt-second-person)
