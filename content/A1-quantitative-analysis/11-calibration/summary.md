---
title: Summary
---

The two lines of the opening have the same number at the bottom of the page. You know now where to look. Take the line away, and one of them leaves a cloud and the other one an arch. @fig:cal-summary has the questions of this chapter in the order in which you ask them.

::: figure fig:cal-summary {fig=a1-11-summary-choose-a-ruler width=1}
Which ruler? Four questions, and the way that each answer opens. One sample can need more than one of them: after a repair, go on with the next question. A drift is a pattern too, and its cure is a mixed order on another day.
:::

- *A calibration line turns a signal into a concentration.* It comes from standards, and the blank is one of them (@def:cal-calibration-line, @sec:cal-five-and-blank).
- *Mix the order.* A drift that goes along with the concentration hides in the slope (@sec:cal-order).
- *One portion for each glass, and a second stock.* An error of the stock leaves no trace in the points (@sec:cal-dilution).
- *The sample lies between the standards* (@sec:cal-where).
- *Look at what is left.* An arch asks for a curve or a shorter range, a funnel for weights, a drift for another day (@sec:cal-shape-and-cause, @sec:cal-three-ways-out).
- *Repeats say how large a residual may be* (@sec:cal-lack-of-fit).
- *The bar is shortest in the middle, and in percent at the upper end* (@eq:cal-read-back, @sec:cal-waist).
- *The matrix can shift the line or turn it.* A blank finds the shift, and one known addition finds the tilt (@def:cal-matrix-effect, @sec:cal-tilt).
- *Standard additions use the sample as its own ruler.* The line meets the axis at $-c_0$, whatever the slope is (@law:cal-additions-meet-the-axis).
- *An internal standard goes along* and loses the same share (@def:cal-internal-standard).
- *The detection limit is $3 s_0/B$, and it is a promise with a chance to be wrong.* A sample at the limit is found every second time (@def:cal-detection-limit, @sec:cal-promise).
- *Write "below 0.08 mg/L" and never "0"* (@sec:cal-report).

## What goes wrong, and what helps

| What goes wrong | What helps |
| --- | --- |
| $r^2 = 0.999$, so the line is good | draw the residuals |
| The line is nailed to zero | let the blank be a point |
| The sample lies above the last glass | thin it with a known factor |
| The bar is computed from the two bars of slope and constant | use @eq:cal-read-back, which starts from the middle |
| One glass is read three times and called three samples | make the sample three times |
| A clean line in water is used for a soup | one known addition |
| Additions are used against a colour of the sample | additions mend a tilt; take a blank for the shift |
| The volume grows with each addition | fill up to one volume |
| "Not found" is typed in as 0 | write the limit |

## Symbols

| Symbol | Meaning and unit | Where |
| --- | --- | --- |
| $A_0$ | signal of a sample with nothing in it, no unit for an absorbance | @def:cal-calibration-line |
| $B$ | slope of the calibration line, L/mg | @def:cal-calibration-line |
| $s$ | scatter of the points around the line, in units of the signal | @sec:cal-five-and-blank |
| $S_{cc}$ | sum of the squared distances of the standards from their mean, mg²/L² | @sec:cal-where |
| $M$, $N$ | number of readings of the sample, number of points on the line | @sec:cal-where |
| $c_0$ | concentration in the sample before an addition, mg/L | @law:cal-additions-meet-the-axis |
| $x$ | added concentration, mg/L | @law:cal-additions-meet-the-axis |
| $s_0$ | scatter of the blank | @def:cal-detection-limit |
| $c_\mathrm{L}$ | detection limit, mg/L | @def:cal-detection-limit |

## Five questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Six perfect glasses are read from thin to strong while the lamp gets warm. What do you see in the residuals? (@sec:cal-order)
2. How do you know whether an arch is large? (@sec:cal-lack-of-fit)
3. A blank of soup shows nothing. May you use the line from the water? (@sec:cal-tilt)
4. Why does the soup not disturb standard additions, although it dims every glass? (@sec:cal-additions)
5. A glass holds exactly as much as the detection limit. How often is it found? (@sec:cal-promise)
