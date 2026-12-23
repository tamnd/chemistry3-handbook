---
title: The Sample That Never Changes
---

All six tests are done and the method is good. This was in January. How do you ask the same question again each morning, without doing the six tests again each morning?

## A friend in the rack {#sec:qua-control-sample}

You need something whose answer you know already. Imagine a large can of juice that you mix well, fill into two hundred small bottles and freeze. Each morning you take one bottle out of the cold and treat it like every other sample: the same dish, the same solvent, the same burette, the same person. If the method is what it was in January, the number is what it was in January.

::: definition def:qua-quality-control-sample (Quality control sample) {lean="none: a definition of a word, with nothing to prove"}
A **quality control sample** is one of many equal portions of a material that stays the same. It goes through the whole method together with the unknown samples, day after day.
:::

What must such a sample be? It must be *even*, so that bottle 7 and bottle 170 hold the same. It must *last*, longer than the time for which you want to watch. And it should be *like the real samples*, with their matrix, because pure water with a little vitamin in it would forgive mistakes that a juice does not.

Look at what is missing in this list. Nobody asked for the true value. A reference material has a certified value and costs money, and it tells you if you are right. A control sample can be home-made and tells you if you are *the same as before*. The two questions differ, and a laboratory needs both. It takes the costly bottle a few times a year and the cheap one each morning.

::: figure fig:qua-three-views {fig=a1-14-three-views-control-sample width=1}
The control sample in three views. You see a rack of small bottles, all alike. Each one holds the same mixture with the same share of the analyte. In the notebook each bottle becomes one point.
:::

## A middle and two lines {#sec:qua-chart}

In the 1920s Walter Shewhart had the idea to draw such numbers in the order of time, with a line for the middle and one limit on each side [@nistcontrol2012]. He thought of the products of a factory [@harveyac21]. A laboratory is a factory too, and its product is numbers.

::: definition def:qua-control-chart (Control chart) {lean="none: a definition of a word, with nothing to prove"}
A **control chart** shows the results of a control sample in the order of time. It has a middle and two limits, and they come from earlier results, from a time when the method was known to be good.
:::

::: figure fig:qua-chart {fig=a1-14-three-lines-and-a-point width=1}
The parts of a control chart: the middle, the two limits at three standard deviations, and a point outside. The two dotted lines at two standard deviations are a warning. The numbers are invented.
:::

Where do the lines come from? Turn the bell of Volume F3 on its side (@fig:qua-bell). When a method is at peace, its control results make such a bell around the middle $\bar{x}$, with the standard deviation $s$. Three $s$ away from the middle nearly nothing of the bell is left. So the usual limits are
$$ \bar{x} - 3s \quad\text{and}\quad \bar{x} + 3s. $$ {#eq:qua-limits}

::: figure fig:qua-bell {fig=a1-14-chart-from-a-bell width=1}
A bell on its side becomes a chart. Between the dotted lines lie 95.4 percent of all results, and between the limits 99.7 percent. The points are drawn by lot.
:::

Which $s$ is it? It is not the scatter of five readings in a row. The control sample of tomorrow will meet another temperature, another solution and perhaps another hand. So $s$ must come from results of different days (@def:tru-conditions). If you take the small scatter of one morning, the limits are too narrow and the chart rings all the time.

And how many days do you need? David Harvey names 7 to 15 results as the least, and says that 30 are not unusual [@harveyac21]. A standard deviation from 20 results is itself uncertain by about 16 percent, and one from 10 results by 24 percent. So start with 20, and compute the lines. Then *do not touch them again*. This is the point where people go wrong (@fig:qua-limits-first). If you compute the limits again each week with the new points in them, a drift pulls the lines along, and the chart never rings.

::: figure fig:qua-limits-first {fig=a1-14-limits-before-points width=1}
First twenty results, then the lines, then the watch begins. The lines stay where they are until something in the method has changed for a known reason.
:::

## One in 370 {#sec:qua-one-in-370}

Now back to the prediction. The method is at peace, and the alarm is set at three standard deviations. Does it ring?

::: law law:qua-one-in-370 (One in 370) {evidence=lab:qua-twenty-mornings lean="none: a rule for results that follow a bell"}
If the results of a method follow a normal distribution and do not depend on each other, 0.27 percent of them lie more than three standard deviations from the middle. This is one in 370.
:::

::: example ex:qua-false-alarm (A month without a fault)
What is the chance of at least one false alarm in 20 working days?

*One day.* The chance to stay inside is $1 - 0.0027 = 0.9973$.

*Twenty days.* All twenty must stay inside: $0.9973^{20} = 0.947$. So in 5.3 percent of such months the alarm rings at least once. This is about once in 19 months.

*And with narrow limits?* At two standard deviations 4.55 percent lie outside, or 1 in 22. In 20 days this gives $1 - 0.9545^{20} = 0.61$. In six months out of ten somebody would look for a fault that is not there.
:::

So "about once in 20 such months" was right. @fig:qua-370 has a year and a half of it. The law has two conditions, and you should not forget them. Real results have more far points than a bell, and results of neighbouring days are often alike. We come back to the second one with the kilogram.

::: figure fig:qua-370 {fig=a1-14-false-alarm-count width=1}
370 working days of a method without a fault. On average, one day in this time rings. In this row, which we picked from many that were drawn by lot, it is day 283.
:::

Why not set the limits still wider, at four or five standard deviations? Then the false alarms are gone. But the true ones are gone as well. Each limit is a trade, and you can feel it with your hand in @fig:qua-ring. A smoke detector over a stove has the same trouble.

::: figure fig:qua-ring {fig=a1-14-ring-or-sleep interactive=ring-or-sleep width=1}
Two prices of one limit. The grey line is the mean number of days until a false alarm. The red one is the mean number of days until the chart rings after a true shift. In the web edition you move the limit and the shift.
:::

::: pitfall pit:qua-two-limits (The limits are yours, not those of the customer)
The lines of the chart say what your method usually does. The maker of the tablets has other lines, 5 percent up or down, and they say what the *tablets* may do. A method can lie inside its own limits and be much too poor for the maker. It can also ring because of 0.3 percent, which no customer would notice. And the middle is not the truth. It is what your method finds, with its bias in it.
:::

## The alarm rings. What now? {#sec:qua-what-now}

The point of this morning lies outside. There are two easy ways to go wrong. One is to say "bad luck", measure once more, get a point inside, and go on. The other one is to say "outlier" and take the point away. Both have the same result: nobody will ever find out.

::: figure fig:qua-what-now {fig=a1-14-what-to-do-now width=1}
What to do with a point outside. The last field is the important one: the point stays on the chart, with its story beside it.
:::

@fig:qua-what-now has a better way.

1. **Stop.** No result of this morning leaves the laboratory.
2. **Look.** Is it a slip? A wrong flask, a wrong number, a bubble in the burette? What is new since yesterday?
3. **Repeat.** Take a fresh control bottle. If it lies inside, and if you found the slip, go on. If it lies outside, the method has changed. Then you look for the cause with the tests of @sec:qua-six-tests.
4. **Write.** Date, value, cause, what was done. If you found no cause, write that.

And you never erase. Take the kilogram. Two of the 217 values lay outside, and both calibrations were thrown away and done again [@nistcontrol2012]. But the two points are still in the public file, after more than thirty years. So you can look at them today, and ask if they were bad luck.

::: check chk:qua-read-the-chart
@fig:qua-check-charts has four short charts of the same method, each with ten days.

1. Which chart is at peace?
2. In which one do you stop the work today, and why?
3. One chart has all points close to the middle, much closer than the lines would let you expect. Is this good news?
:::

::: figure fig:qua-check-charts {fig=a1-14-check-read-the-chart width=1}
For the check. Four charts of ten days, with the middle and the limits at three standard deviations. The numbers are invented.
:::
