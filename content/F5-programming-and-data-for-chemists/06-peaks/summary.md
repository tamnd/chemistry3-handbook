---
title: Summary
---

An area under a peak comes from the readings and from choices. @fig:pks-summary has the note that belongs beside each area.

::: figure fig:pks-summary {fig=f5-06-summary-peaks width=1}
One area with its label: the limits, the floor, the cut, the number of readings, and what a second fair floor gives.
:::

1. *The machine adds, you choose.* Strips with slanted tops give the area of a bell almost without error, as long as there is one reading in each $\sigma$ or $2\sigma$ (@alg:pks-trapezoid, @ex:pks-step). The limits and the floor are your part (@mis:pks-area-measured).
2. *The floor is a guess about something that did not happen.* It is what the instrument would have shown without the substance (@def:pks-baseline). A straight line from foot to foot takes part of the peak, and on a tail it can take more than half (@law:pks-floor-foot-to-foot, @ex:pks-floor-on-a-tail). A blank is a floor with a reason.
3. *A cut at the valley costs the small one.* For two bells the small peak gets too little, and on a tail it gets too much (@def:pks-perpendicular-drop, @ex:pks-drop). Without a valley you need to know the shapes, and then two heights can be found (@sec:pks-two-bells).
4. *The area forgives a change of the shape.* A tail moves the top and lowers the height, and the strips still give the same area, if the limits leave room (@def:pks-asymmetry, @ex:pks-tail). The height forgives a near neighbour.

The same four thoughts hold for every bump that you will meet: in a spectrum, in a diffraction pattern, in a curve of heat. Always ask what would be there without it.

## Formulas

| Formula | What it is good for | When it fails |
| ------------------------ | ------------------------ | ------------------------ |
| $A = \sum_i \Delta_i\,\tfrac12(h_{i-1} + h_i)$ | the area from readings, with $h$ above the floor | fewer than about one reading in $2\sigma$ |
| $A = \sqrt{2\pi}\,h\sigma = 1.0645\,h\,w_{1/2}$ | the area of a bell from height and width | a tail: 9 percent too little at $\tau = 2\sigma$ |
| $R_\mathrm{s} = d/(4\sigma)$ | how close two peaks of one width are | peaks with tails or of two widths |
| $A_\mathrm{s} = b/a$ at $0.1\,h$ | how far a peak is from a bell | a neighbour in the tail, a wrong floor |
| $u_\text{strips} = W u/\sqrt{N}$ | the noise of an area with a known floor | the floor is made of few readings |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------- | ------------ |
| $h$ | height above the floor, mV or counts | @sec:pks-seven |
| $\sigma$, $w_{1/2}$ | width of a bell; width at half height, s or min | @sec:pks-limits |
| $\tau$ | time in which a tail falls to $1/\mathrm{e}$, s or min | @sec:pks-tail-numbers |
| $R_\mathrm{s}$ | distance of two tops in units of $4\sigma$, no unit | @sec:pks-cut |
| $A_\mathrm{s}$ | asymmetry, no unit | @sec:pks-halves |
| $\Delta$, $N$, $W$ | step, number of readings, time between the limits | @sec:pks-strip-noise |
| $u$ | standard uncertainty of one reading | @sec:pks-strip-noise |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Which two things does the program not know when it computes an area? (@sec:pks-seven)
2. What does a floor from foot to foot do to a bell, and how do you make the harm small? (@sec:pks-foot)
3. When does an area come out negative? (@sec:pks-on-a-tail)
4. Who loses at the valley, and when is it the other way round? (@sec:pks-cut)
5. Which numbers of a peak change when it gets a tail, and which one stays? (@sec:pks-tail-numbers)
6. Why do ten quiet readings at each foot help more than a hundred on the peak? (@sec:pks-strip-noise)
