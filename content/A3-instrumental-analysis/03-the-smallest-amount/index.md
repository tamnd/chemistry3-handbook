---
title: The Smallest Amount
---

::: figure fig:det-opening {fig=a3-03-opening-not-detected width=1}
A line of a report, and the glass that it speaks of. The particles are drawn far too large. The numbers are a model.
:::

A family has its tap water tested. A week later the report lies on the kitchen table. In the line for manganese there are two words: *not detected* (@fig:det-opening).

"Good," says one. "There is none in it."

Is this what the laboratory said? It put a glass of water into an instrument, and the instrument gave a number. It gives a number for every glass, and it gave one for this glass, too. Somebody then looked at the number and decided to write two words in its place. What was the number? Who decided, and by which rule? And how much manganese could still be in the glass?

Here is a second question, and it seems to have nothing to do with the first one. Stand twenty cups of plain tap water in front of your phone, one after the other. Take a picture of each and read the values. You will get twenty different numbers, for twenty times the same water. One of them is the highest. It stands out a little. If you did not know better, you would say that there is a trace of colour in that cup.

The two questions are one. Whoever wants to say "nothing found" must first know what *nothing* looks like. It does not look like zero. It looks like twenty numbers in a heap.

::: figure fig:det-three-views {fig=a3-03-three-views-limit width=1}
Three views of a trace. Left: which cup is not plain water? Middle: a few particles of the trace among many of water, not to scale. Right: the readings of nothing, and the readings of a little.
:::

## Goals

After this chapter you can:

- draw the scatter of the blanks and of a weak sample, and put a line between them;
- say how often a line gives a false alarm and how often it misses something;
- compute a detection limit from blanks and a slope, and say how well you know it;
- write down a result that lies below the limit, without a zero;
- say why ten times the scatter is asked for a number;
- find the box of an instrument that sets its limit, and say if a lower limit is worth the money.

## Are you ready?

You need the bell curve and its shares (@mod:sca-bell), and the slope of a calibration line (@eq:cal-line). You have met a first detection limit in A1 (@def:cal-detection-limit), and noise in @sec:noi-two-roofs.

1. Which share of the readings of a bell lies more than two standard deviations above the mean? Look only at the upper side.
2. A calibration line rises by 4 counts for each µg/L. A reading lies 12 counts above the blank. How much is in the water?
3. Single readings scatter by 2.0. By how much does the mean of four scatter?
4. A coin falls twice. How likely is it that heads comes up at least once?

The answers are: about 2.5 percent, half of the one in twenty; 3 µg/L; 1.0; three quarters, because "never heads" has the chance $\frac12 \times \frac12$.

## Predict

You make a rule. Everything that lies more than 1.645 standard deviations above the mean of the blanks is called a signal. Then you measure twenty more blanks, and there is nothing in any of them. How likely is it that your rule cries "signal" at least once?

- 5 percent.
- 20 percent.
- 64 percent.

Write your answer down, and one sentence with your reason. @sec:det-many-tests tells you.
