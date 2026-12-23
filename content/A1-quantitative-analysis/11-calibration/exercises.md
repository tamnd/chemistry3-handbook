---
title: Problems
---

One star is a first step, and two stars need two ideas. Three stars can take an evening, and each of these problems has a hint in the solutions. A calculator is enough for all of them, and for some of them a spreadsheet saves you half an hour. The numbers are invented, if nothing else is said.

## First steps

::: exercise exr:cal-read-one {level=1 kind=computation}
A calibration gives $A = 0.0020 + 0.0480\,c$, with $c$ in mg/L, for standards from 0 to 10 mg/L. A drink was thinned ten times and then gave $A = 0.314$.

(a) How much dye is in the drink?

(b) Without the thinning the instrument showed 1.9. Why did nobody use this reading?

(c) A friend forgets the 0.0020. By how many percent is his result wrong? And how many percent would it be if $A$ were 0.014?
:::

::: exercise exr:cal-ten-blanks {level=1 kind=computation}
Ten readings of a blank, in thousandths: 2.1, 3.5, 0.9, 2.8, 1.4, 3.1, 1.7, 4.0, 2.2, 1.3. The slope of the line is 0.025 L/mg.

(a) Find the mean and the scatter of the blank.

(b) Find the detection limit with the factor three, and the smallest concentration for which this laboratory should give a number.

(c) The mean of the blank is not zero. Does this make the limit worse?
:::

::: exercise exr:cal-name-the-pattern {level=1 kind=data}
Four calibrations have the same standards. The table has what is left of each point after the best line, in thousandths.

| $c$ in mg/L | 0 | 2 | 4 | 6 | 8 | 10 |
| --- | --: | --: | --: | --: | --: | --: |
| A | $-4.2$ | 0.6 | 3.9 | 2.8 | 1.3 | $-4.4$ |
| B | 0.2 | $-0.4$ | 0.6 | $-3.8$ | 6.4 | $-3.0$ |
| C | $-0.7$ | 0.9 | 0.5 | $-1.2$ | 0.8 | $-0.3$ |
| D | $-2.3$ | 3.4 | 1.1 | $-5.1$ | 4.6 | $-1.7$ |

The glasses of D were read in the order 6, 0, 10, 4, 2, 8.

(a) Which one is an arch, which one a funnel, and which one has no pattern?

(b) What is the matter with D? Draw what is left against the order of the readings.

(c) What do you do in each case?
:::

::: exercise exr:cal-two-laboratories {level=1 kind=data}
Two laboratories measure the same dye with the same slope, 0.050 L/mg. The blank of the first one scatters with 0.0012, and the blank of the second one with 0.0030. One sample goes to both. The first laboratory writes "0.10 mg/L found, no number given". The second one writes "below 0.18 mg/L".

(a) Compute both detection limits with the factor three.

(b) Do the two reports contradict each other?

(c) The customer asks: "Which one is right?" Answer in two sentences.
:::

## Two ideas at once

::: exercise exr:cal-iron-in-wine {level=2 kind=data}
Iron in a white wine is measured with a red colour that it gives with a reagent. Four flasks get the same volume of wine and additions of 0, 1, 2 and 3 mg/L of iron. All are filled up to the same volume. @fig:cal-problem-additions shows the readings: 0.152, 0.213, 0.270 and 0.333.

(a) Find the best line and the iron in the flask.

(b) Each flask holds 20 mL of wine in 50 mL. How much iron is in the wine?

(c) Find the bar of the result in the flask.

(d) A flask without the reagent reads 0.012, because the wine has a colour of its own. What do you do with this number?
:::

::: figure fig:cal-problem-additions {fig=a1-11-problem-additions width=1}
For @exr:cal-iron-in-wine. Four flasks with the same wine and more and more iron.
:::

::: exercise exr:cal-find-the-lie {level=2 kind=data}
@fig:cal-problem-lie is a page from a report. The standards gave the readings of the table, and the report draws a line through zero, "because no dye gives no signal". One sentence of the report is false.

(a) Compute the best line that is free to choose its constant.

(b) Two samples read 0.060 and 0.440. What do they hold by the report, and what by the free line?

(c) Which sentence of the report is false? What does the blank say about it?

(d) The report defends itself with $r^2 = 0.995$. What is your answer?
:::

::: figure fig:cal-problem-lie {fig=a1-11-problem-lie-eleven width=1}
For @exr:cal-find-the-lie. A page from a report. One of the four sentences is false on purpose.
:::

::: exercise exr:cal-friend-with-you {level=2 kind=computation}
A flask with 5.0 mg/L of a medicine and 5.0 mg/L of a second substance gives the signals 0.310 and 0.620. A blood sample gets 5.0 mg/L of the second substance and goes through a long preparation, three times.

| Run | signal of the medicine | signal of the second substance |
| --- | --: | --: |
| 1 | 0.247 | 0.589 |
| 2 | 0.209 | 0.496 |
| 3 | 0.155 | 0.372 |

(a) Compute the concentration in each run from the signal of the medicine only.

(b) Compute it from the ratio.

(c) Which share of the sample was lost in each run?

(d) In a fourth run somebody forgets the second substance and adds it after the preparation. Which losses does the ratio see now?
:::

::: exercise exr:cal-molecules-to-tilt {level=2 kind=context views=true}
In a juice, one third of the dye molecules are held by a partner, and a held molecule gives no signal. In water the dye gives a signal of 0.060 for each mg/L.

(a) Draw a small box of water with 6 dye molecules, and a box of juice with 6. Then draw both with 12.

(b) Give the signals for 0, 1, 2 and 3 mg/L in water and in the juice, and draw both lines.

(c) What does a glass of each look like, next to the other?

(d) Now somebody adds so much dye that the partner is used up. Draw the molecules, and draw how the line of the juice goes on. Does it ever meet the line of the water?
:::

::: exercise exr:cal-ends-or-spread {level=2 kind=context views=true}
You can read six glasses between 0 and 10 mg/L. Plan E takes 0, 0, 0, 10, 10, 10. Plan S takes 0, 2, 4, 6, 8, 10.

(a) Compute $S_{cc}$ for both, and the uncertainty of the slope, $s/\sqrt{S_{cc}}$, for $s = 0.0012$. Which plan is better?

(b) In truth, strong glasses have pairs of dye molecules that stick together, and a pair takes less light than two single ones. Draw the molecules in the glasses with 0, 5 and 10 mg/L. What do you see when you look at the glasses?

(c) The true signal is $A = 0.0525\,c - 0.00025\,c^2$. What does each plan show? How far is the line of plan E from the truth at 5 mg/L, compared with $s$?

(d) When would you take plan E in spite of this?
:::

::: exercise exr:cal-good-enough {level=2 kind=context}
A swimming pool may have at most 0.10 mg/L of a certain substance. The laboratory has a detection limit of 0.08 mg/L with the factor three. The reading of the water is 0.06.

(a) What does the report say?

(b) The owner writes on the door: "Our water is free of this substance." May he? Give him a better sentence.

(c) A pool with exactly 0.10 mg/L is tested once. In how many of 100 cases is the reading below 0.08? Use the scatter $s_0/B$ that belongs to the limit. For a hill, 23 percent of the readings lie more than 0.75 widths below the middle.

(d) How low should the limit of a method be for this question? Give a rule with a reason.
:::

## An evening each

::: exercise exr:cal-volume-grows {level=3 kind=derivation}
Somebody puts 50 mL of a sample with $c_0 = 2.0$ mg/L into a beaker and reads it. Then he adds 1 mL of a standard with 100 mg/L, stirs and reads again, four times in all. He never fills up to an equal volume. The slope is $k = 0.040$ L/mg.

(a) Show that after a volume $v$ of the standard the signal is
$$ S = k\,\frac{c_0 V_0 + c_\mathrm{s} v}{V_0 + v} , $$
with the volume $V_0$ of the sample and the concentration $c_\mathrm{s}$ of the standard.

(b) Compute the five signals. He takes 2, 4, 6 and 8 mg/L for the additions and draws a line. What does he find?

(c) Find a quantity that you can compute from $S$ and that lies exactly on a line in $v$. Where does this line meet the axis?

(d) Do it with the five numbers.
:::

::: exercise exr:cal-best-place {level=3 kind=derivation}
@eq:cal-read-back gives the bar $u(c)$ of a result.

(a) Show that $u(c)$ is smallest at $c = \bar{c}$.

(b) Show that the bar in percent of the result, $u(c)/c$, is smallest at
$$ c = \bar{c} + \frac{S_{cc}}{\bar{c}}\left(\frac{1}{M} + \frac{1}{N}\right) . $$

(c) Compute this place for the example of the chapter, with $\bar{c} = 5$, $S_{cc} = 70$ and $N = 6$, for one reading, for three, and for so many that $1/M$ is zero.

(d) Two of the three places lie beyond the last glass. What does this mean for your work, and what does it not mean?
:::

::: exercise exr:cal-molecules-at-the-limit {level=3 kind=estimation}
A good laboratory finds 1 ng/L of a substance in water. A drop has 0.05 mL.

(a) How many molecules of a blue food dye with the molar mass 793 g/mol are in one drop with 1 ng/L? How many atoms of lead would it be, with 207 g/mol?

(b) At which concentration would there be one dye molecule in a drop, on average?

(c) "The substance could not be found, so there is not a single molecule in the glass." Answer with the number from (a).
:::

::: exercise exr:cal-funnel {level=3 kind=data}
A method has the same error in percent at each concentration. @fig:cal-problem-funnel shows its standards:

| $c$ in mg/L | 1 | 2 | 5 | 10 | 20 | 50 |
| --- | --: | --: | --: | --: | --: | --: |
| $A$ | 0.0101 | 0.0197 | 0.0506 | 0.0990 | 0.2030 | 0.4900 |

(a) Fit the best line with equal votes. A sample reads 0.0150. What does it hold?

(b) Now give each point the weight $w = 1/c^2$. Compute $\bar{c}_w = \sum w c / \sum w$ and $\bar{A}_w = \sum w A / \sum w$, then
$$ B = \frac{\sum w\,(c - \bar{c}_w)(A - \bar{A}_w)}{\sum w\,(c - \bar{c}_w)^2} , \qquad A_0 = \bar{A}_w - B\,\bar{c}_w . $$
What does the sample hold now?

(c) Compute $A/c$ for each standard. Which of the two results do you believe, and why?

(d) Does the choice matter for a sample with $A = 0.400$?
:::

::: figure fig:cal-problem-funnel {fig=a1-11-problem-funnel width=1}
For @exr:cal-funnel. Left, the six standards. Right, what is left of them after the line with equal votes. The point on the far right has pulled the line to itself.
:::

::: exercise exr:cal-plan-lead {level=3 kind=context}
This is a plan on paper. A museum has eight bottles of old wine and asks if there is lead in it, and how much. The laboratory has an instrument that gives a signal for lead. Its blank scatters by 0.0004, and its slope in water is 0.020 L/µg. Salts and sugar in the wine lower the slope, and nobody knows how much. The museum gives 20 mL of each bottle and not more. Each reading needs 2 mL.

(a) How low does the instrument come in water? And in a wine that halves the slope?

(b) Plan the work for one bottle. Which glasses do you make, in which order do you read them, and what is each one for? Count the millilitres.

(c) How do you save glasses if all eight wines turn out to have the same slope?

(d) Write the sentence for a bottle in which nothing was found.
:::
