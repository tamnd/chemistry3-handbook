---
title: Summary
---

What does nothing look like? Like a hill of readings. You draw a line at its upper end, and then you ask how much must be there so that you hardly ever miss it. @fig:det-summary has both heights in one picture.

::: figure fig:det-summary {fig=a3-03-summary-two-lines width=1}
The line and the limit. Left the hill of the blanks, right the hill of a sample at the detection limit. Each of them loses 5 percent at the line. A model.
:::

- *A blank does not read zero.* Its readings scatter about a mean, and the highest of many looks like a trace (@sec:det-twenty-nothing).
- *The critical level* is the line for a reading. At 1.645 standard deviations above the blank it gives 5 percent of false alarms (@law:det-critical-level).
- *Many questions make many alarms.* Twenty blanks give at least one false alarm in 64 of 100 cases (@ex:det-one-false-alarm).
- *Moving the line trades one mistake for the other.* Only less noise or more signal makes both smaller (@sec:det-move-line).
- *A sample on the line is missed in half of the cases* (@ex:det-half-at-the-line).
- *The detection limit* stands twice as high as the line, at 3.29 standard deviations. It is a promise: as much as this we would have seen (@law:det-limit).
- *A limit from seven blanks* can be wrong by half of its size. Few blanks need a larger factor, too (@sec:det-few-blanks, @sec:det-limit-error).
- *The limit of quantification* is ten times the scatter. There one reading is good to 10 percent (@def:det-quantification).
- *"Not detected" needs a "less than"* and a number. A zero is no result (@sec:det-five-sentences).
- *The largest part of the scatter sets the limit.* Look for it before you buy something, and look into the blank first (@sec:det-which-box, @sec:det-dirty-blank).
- *Low enough* is a limit about ten times below the value at which you must decide (@sec:det-low-enough).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------ | ------------ | ------------------------------ |
| $y_\mathrm{C} = \bar y_\mathrm{B} + 1.645\,s_\mathrm{B}$ | @eq:det-critical-level | the scatter is well known, and the blanks follow a bell curve |
| signal $3.29\,s_\mathrm{B}$ | @eq:det-limit | as above, and a trace scatters as much as a blank |
| $x_\mathrm{LOD} = 3.29\,s_\mathrm{B}/b_1$ | @eq:det-lod | the calibration is a straight line near zero |
| $x_\mathrm{LOQ} = 10\,s_\mathrm{B}/b_1$ | @eq:det-loq | as above; ten is a habit |

With few blanks the factor of Student takes the place of 1.645: 2.13 for five blanks, 1.94 for seven, 1.83 for ten, 1.73 for twenty.

## What goes wrong, and what helps

| You read or do | The trap | What helps |
| --- | --- | --- |
| "Not detected." | nobody knows how hard they looked | "less than", and the limit |
| "Copper: 0." | no instrument measures zero | the same |
| "1.1 is below the limit of 1.6, so nothing." | a reading was compared with the promise | compare a reading with the line |
| "Our limit is 2.514 µg/L." | seven blanks do not give four digits | one digit, or two |
| "This laboratory has a lower limit." | a line was compared with a promise | ask how each limit was made |
| "We subtracted the blank." | the scatter of the blank is still there | clean what falls into it |
| "Traces were found." | the limit fell, and not the water got worse | give the amount and both limits |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\bar y_\mathrm{B}$ | mean reading of the blanks, here in counts | @eq:det-critical-level |
| $s_\mathrm{B}$ | standard deviation of the blanks, in the unit of the reading | @eq:det-critical-level |
| $y_\mathrm{C}$ | critical level, in the unit of the reading | @eq:det-critical-level |
| $b_1$ | slope of the calibration line, here in counts for each µg/L | @eq:det-lod |
| $x_\mathrm{LOD}$ | detection limit, an amount or a concentration | @eq:det-lod |
| $x_\mathrm{LOQ}$ | limit of quantification, an amount or a concentration | @eq:det-loq |

## Six questions for tomorrow

Close the book and answer them a day from now. The section in brackets has the answer.

1. You draw a line at 5 percent and measure twenty blanks. What do you expect? (@sec:det-many-tests)
2. Which mistake grows when you put the line higher? (@sec:det-move-line)
3. A sample stands exactly on the line. How often do you find it? (@sec:det-on-the-line)
4. Why is the limit twice the line? (@sec:det-twice)
5. How do you write down a reading of −0.4 µg/L? (@sec:det-five-sentences)
6. Your blank gets a grain of rust now and then. Does a quieter instrument help? (@sec:det-dirty-blank)
