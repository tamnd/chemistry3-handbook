---
title: When Is a Bump a Signal?
---

## Twenty times nothing {#sec:det-twenty-nothing}

We build a model instrument and keep it for the whole chapter. It counts light, and it is made for manganese in water. We give it twenty glasses of pure water. Here is what it says:

| Glasses | Counts |
| --- | --- |
| 1 to 10 | 37.8, 40.4, 42.5, 36.9, 38.7, 38.5, 40.2, 40.3, 37.5, 40.5 |
| 11 to 20 | 41.4, 43.7, 39.8, 42.3, 39.5, 37.4, 41.1, 37.2, 41.1, 41.0 |

There is no manganese in any of these glasses, and still nobody would guess it from the list. The number is never zero. It is about 40, because the detector has a dark current and the glass scatters a little light (@sec:noi-dark). And it is not the same twice.

::: figure fig:det-twenty {fig=a3-03-twenty-blank-readings width=1}
The twenty blanks in the order in which they were read. The filled one is the highest. Simulated, with a mean of 40 counts and a standard deviation of 2.
:::

Look at the highest one in @fig:det-twenty. It has 43.7 counts. Suppose this had not been a blank. Suppose it was the water from the kitchen tap. Would you say "there is something in it"?

The honest answer is that you cannot know. A reading of 43.7 can come from a trace of manganese. It can also come from nothing at all, and the proof stands before you. So we ask another question, one that has an answer: *how often does nothing look like this?*

## The hill of nothing {#sec:det-hill}

For this you need the blanks. Read many of them, and sort them by size. They make a hill (@fig:det-hill). Its middle is the mean of the blanks, $\bar y_\mathrm{B}$. Its width is their standard deviation, $s_\mathrm{B}$. In our model these are 40 and 2.

::: figure fig:det-hill {fig=a3-03-blank-as-a-hill width=1}
Two thousand blanks of the model, sorted by size, and the bell curve that fits them. The marks stand one, two and three standard deviations above the mean.
:::

The hill is the full answer to the question what nothing looks like. It says that nothing often looks like 39 or 41. Sometimes it looks like 44. About once in 740 readings it looks like 46 or more.

You see also what the hill does *not* say. It has no edge. There is no number above which nothing can never climb. Whoever waits for a proof that a reading is no blank will wait for ever.

## You draw a line {#sec:det-draw-a-line}

So somebody has to decide. You choose a height and make a rule: *readings above this line are called a signal.* The rule is yours. The hill then tells you what the rule costs.

Take the line that cuts off the upper 5 percent of the hill. For a bell curve it stands 1.645 standard deviations above the mean:

::: law law:det-critical-level (The critical level) {evidence=fig:det-false-alarms lean="none: a rule that people chose; the factor is a number from the bell curve"}
Let the readings of blanks have the mean $\bar y_\mathrm{B}$ and the well known standard deviation $s_\mathrm{B}$, and let them follow a bell curve. A line at
$$ y_\mathrm{C} = \bar y_\mathrm{B} + 1.645\,s_\mathrm{B} $$ {#eq:det-critical-level}
gives a false alarm for 5 percent of all blanks.
:::

This height is called the *critical level*. In our model it is $40 + 1.645 \times 2 = 43.3$ counts. In most of this chapter we call it *the line*.

Why 5 percent and not 1, or 10? There is no reason in nature. It is a habit, and many laboratories have chosen it. If you want fewer false alarms, put the line higher (@fig:det-false-alarms). At three standard deviations only 0.135 percent of the blanks cross it.

::: figure fig:det-false-alarms {fig=a3-03-line-and-false-alarms width=1}
The same hill and two lines. The hatched part of the hill lies above the line and gives false alarms: 5 percent on the left, 0.135 percent on the right, where it is too small to see. A model.
:::

| Line above the mean, in $s_\mathrm{B}$ | 1 | 1.645 | 2 | 2.326 | 3 |
| --- | --: | --: | --: | --: | --: |
| False alarms, percent of the blanks | 16 | 5 | 2.3 | 1 | 0.135 |

::: check
Our instrument has a mean blank of 40 and a scatter of 2. You read a glass of water and get 42.9. Is this a signal? Now your colleague uses the factor 1 in place of 1.645. What does she say about the same number?

::: answer
Your line is at 43.3, and 42.9 lies below it. By your rule it is no signal. Her line is at 42, so for her it is one. She will also call every sixth blank a signal. A sentence such as "we found something" has no meaning without the rule that made it.
:::
:::

## Ask often enough {#sec:det-many-tests}

Five percent does not sound like much. Now go back to the question from the start of the chapter. You measure twenty blanks with this rule. How likely is at least one false alarm?

::: example ex:det-one-false-alarm (Twenty chances to be wrong)
The line lets one blank pass quietly with a chance of 0.95. What is the chance that twenty blanks *all* pass quietly?

The blanks do not know of each other, so the chances multiply:
$$ 0.95 \times 0.95 \times \dots \times 0.95 = 0.95^{20} = 0.36 . $$
In 36 of 100 days nothing happens. On all other days, 64 of 100, there is at least one alarm.

*Is it sensible?* On average $20 \times 0.05 = 1$ blank of the twenty crosses the line. So an alarm is what you should expect. It would be strange if there were almost never one.
:::

The answer is 64 percent. If you chose 5 percent, you are in good company: this is the chance for *one* blank. In @fig:det-many-tests you see how it grows. After 14 blanks it is more likely than not that the instrument has cried once for nothing.

::: figure fig:det-many-tests {fig=a3-03-many-tests-many-alarms width=1}
The chance of at least one false alarm against the number of clean samples. The upper points belong to the line at 1.645 standard deviations, the lower ones to the line at 3.
:::

Look again at our list. One of the twenty blanks, the one with 43.7 counts, lies above 43.3. Nothing was wrong with it. We did look for a list in which this happens. Among such lists nearly two of three are like that.

This is not a small matter. A modern instrument does not look for one element. It looks for forty in the same drop, and for each of them somebody draws a line at 5 percent. Then even the purest water in the world gives a report with about two "findings". The same holds when a person reads a long record and picks out each bump. *Who asks many questions needs a higher line.*

What do you do with a single alarm? You do not call the newspaper. You measure again. If the alarm was a chance, then the second reading of the same glass will cross the line only once in twenty times. Two alarms in a row from a blank happen with a chance of $0.05 \times 0.05 = 0.0025$, once in 400.

::: check
Four records of the same instrument stand in @fig:det-check-line. The line is at 1.645 standard deviations above the blank. In which record would you say that there is something in the water? In which one would you measure again?

::: figure fig:det-check-line {fig=a3-03-check-over-the-line width=1}
Eight readings of each of four samples. The broken line is the mean of the blanks, and the full line is the critical level. A model.
:::

::: answer
In A no reading crosses the line, and this fits plain water. In B one of eight does. With eight blanks this happens on every third day ($1 - 0.95^8 = 0.34$), so measure again. In C seven of eight readings cross the line, and there is something. D is the interesting one. Only three readings cross the line, but three of eight are far too many for a chance of 5 percent each, and all eight lie above the mean of the blanks. There is something in D, too, only less.
:::
:::

Record D has a lesson for the next section. There *is* something in the water. And still five of its eight readings, taken one by one, would have been called "nothing".
