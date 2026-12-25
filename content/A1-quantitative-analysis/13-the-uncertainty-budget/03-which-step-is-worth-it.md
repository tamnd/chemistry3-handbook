---
title: Which Step Is Worth It
---

Four numbers are on the table: 0.30 percent for the iodine, 0.60 for the end point, 0.10 for the glass and 0.40 for the repeats. The next step takes a minute, and it decides what happens to 1,000 dollars.

## Areas {#sec:ubg-areas}

::: example ex:ubg-four-sources (Four sources, one total)
The result is a product of its inputs, and no source knows of another. So the squares add:
$$ u = \sqrt{\qty{0.30}{}^2 + \qty{0.60}{}^2 + \qty{0.10}{}^2 + \qty{0.40}{}^2} = \sqrt{\qty{0.62}{}} = \qty{0.79}{} \text{ percent.} $$

| Source | $u_i$, percent | $u_i^2$ | Share |
| --- | --- | --- | --- |
| end point | 0.60 | 0.36 | 58 % |
| repeats | 0.40 | 0.16 | 26 % |
| iodine | 0.30 | 0.09 | 14.5 % |
| glass | 0.10 | 0.01 | 1.6 % |
| **together** | **0.79** | **0.62** | |

*Is it sensible?* The total is a little larger than the largest source, and much smaller than the sum of all four, which is 1.4. That is how it has to be.
:::

@fig:ubg-squares draws the four numbers as squares. The square of the total has the same area as the four together. Now you see what the salesman had to sell. His balance works on the smallest square, and this one has 1.6 percent of the area. Even if it disappeared, who would notice?

::: figure fig:ubg-squares {fig=a1-13-squares-under-the-root width=1}
The four sources as squares, and the square of the total with the same area. The numbers inside are shares in percent.
:::

There is a second drawing, for people who like to build. Put the sources as sides at right angles, one after the other, as in @fig:ubg-long-side. The way from the start to the end is the total. A short side at a right angle to a long way hardly makes the way longer.

::: figure fig:ubg-long-side {fig=a1-13-long-side width=1}
The four sources, each at a right angle to the way so far. The way grows from 0.60 to 0.72, to 0.78 and to 0.79 percent.
:::

::: law law:ubg-largest-rules (The largest source rules) {evidence=lab:ubg-one-tablet}
When the sources do not know of each other, the total is never smaller than the largest source. A single source that is less than a third of the largest one adds less than 6 percent to the total. So work on the largest source first. When another one has become the largest, work on that one.
:::

::: lean law:ubg-largest-rules
**A computer checked this.** Lean checked the first two sentences of this law, for any number of sources. The total is never smaller than the largest source, and never larger than all sources added up. One more source of at most a third of the largest one adds less than 6 percent. That the total is the root of the sum of squares went in as it is, and this needs sources that do not know of each other. Which source you should work on first is advice, and no computer checked it.
:::

You will show the number in it yourself (@exr:ubg-a-third). The guide of the European laboratories has the same third in it: a source below it need not be studied in detail, unless there are many of them [@ellison2012]. Ten small sources together are not small.

## Should it buy? {#sec:ubg-salesman}

::: example ex:ubg-the-salesman (Four offers)
What does each change do to the total of 0.79 percent? For the balance we are kind and let the whole line of the glass become ten times better.

- *The balance:* 0.10 becomes 0.01. The total is $\sqrt{0.30^2 + 0.60^2 + 0.01^2 + 0.40^2} = 0.78$ percent.
- *A fresh standard solution each morning, six times better:* 0.30 becomes 0.05. The total is 0.73.
- *Twenty tablets and not five:* 0.40 becomes 0.20. The total is 0.71.
- *An end point that is twice as good:* 0.60 becomes 0.30. The total is 0.59.
:::

Here is the answer to the question from the beginning of the chapter. If you halve the largest source, the total falls from 0.79 to 0.59, by a quarter. It does not fall by half, because the three others are still there. And a smallest source that is ten times better gives one hundredth of a percent.

@fig:ubg-price puts prices beside the gains. We invented the prices, and a real laboratory has its own. For the end point it is a light with a sensor, which looks through the cloudy liquid and does not get tired. The drawing has a corner where you want to be: low, and at the left.

::: figure fig:ubg-price {fig=a1-13-price-and-gain interactive=choose-what-to-buy width=1}
Four offers: what they cost, and the total that is left. The dashed line is the total of today. The prices are invented. In the web edition you make one source better, step by step, and watch the total run into its floor.
:::

So the salesman goes home, and the laboratory buys the sensor. Has it finished? No. The end point has 0.30 percent now, and the largest source is the scatter of the tablets with 0.40. The same page tells you the next step, and it costs no money at all, only more tablets.

What if somebody makes the end point still better, down to nothing? @fig:ubg-total-largest follows it. The total falls, and then the curve gets flat, because the other three make a floor of 0.51 percent. When you reach the flat part of a curve, stop and look for another one.

::: figure fig:ubg-total-largest {fig=a1-13-total-against-largest width=1}
The total when only the end point gets better. The curve starts at the right with 0.60. On the left it runs into the floor of the three other sources.
:::

More tablets have a floor, too (@fig:ubg-more-tablets). With one tablet the total is 1.13 percent, with five 0.79, with twenty 0.71. With endless tablets it would be 0.68, because the iodine, the eye and the glass are the same for all of them. The first five tablets bring much. The step from twenty to a thousand brings less than the fourth one did.

::: figure fig:ubg-more-tablets {fig=a1-13-more-tablets width=1}
The total against the number of tablets. The dashed line is the floor of 0.68 percent that no tablet can move.
:::

## Two results, one bottle {#sec:ubg-cancels}

Sometimes a source goes away and nobody pays for it. The laboratory measures two brands of tablets on the same day, with the same iodine. If the number of the iodine is 0.3 percent too high, both results are 0.3 percent too high. The customer wants to know which brand has more. In the *ratio* of the two results the number of the iodine is above and below, and it is gone (@fig:ubg-cancels).

::: figure fig:ubg-cancels {fig=a1-13-same-standard-cancels width=1}
Two results with one bottle of iodine. The bone of the iodine is the same one in both, so it goes out of the ratio. The other bones are two different ones, and both stay.
:::

::: example ex:ubg-standard-cancels (Two tablets against one standard)
Each result has the end point with 0.60, the glass with 0.10 and the repeats with 0.40 percent.

*Without the iodine:* one result has $\sqrt{0.60^2 + 0.10^2 + 0.40^2} = 0.73$ percent. The ratio of two has $\sqrt{2} \times 0.73 = 1.03$ percent.

*With the iodine, as if each result had its own bottle:* $\sqrt{2} \times 0.79 = 1.11$ percent.
:::

You save only a little here, because the iodine was not the largest source. But look at the end point. If the same person stops both times at the same blue, and both liquids are cloudy in the same way, then the eye is in both results as well. Then the ratio has $\sqrt{2} \times \sqrt{0.10^2 + 0.40^2} = 0.58$ percent. The largest source has gone out of the question! In F3 the marks of a syringe went the same way (@sec:bud-cancel), and in @sec:cal-shared the line of a calibration.

It happened inside our budget, too, and we did not tell you. The burette that measured 26.0 mL of thiosulfate against the salt measured 25.0 mL of the same thiosulfate against the iodine. The number of the iodine has one of these volumes above and the other one below. If the marks are wrong by the same part at both places, the error is gone. That is why no burette stands in the table of @sec:ubg-four-numbers.

When does a source cancel? Three things must be true. It is in both results, with the same sign and the same size. The two were done in the same way and close together in time. And your question is about the ratio or the difference, and not about a single one of them. Somebody who asks "how many milligrams?" gets the full bar.

## Throw the dice {#sec:ubg-dice}

"Why squares?" somebody asks in every course. "If four things can go wrong by 0.3, 0.6, 0.1 and 0.4, then the result can be wrong by 1.4." It can. How often is it?

Let us do the analysis a thousand times, without any tablet. A computer throws four dice for each analysis: one error for the iodine, one for the end point, one for the glass and one for the repeats. Each of them follows a bell with its own width. Then the four errors are added, with their signs (@fig:ubg-dice).

::: figure fig:ubg-dice {fig=a1-13-dice-for-a-budget interactive=throw-the-dice width=1}
A thousand analyses made with dice. The heap has a standard deviation of 0.77 percent. The dark curve is a bell with 0.79, from the sum of the squares. The numbers were made by a computer with a fixed start. In the web edition you throw ten, a hundred or a thousand analyses with four sources of your own.
:::

The heap is 0.77 percent wide, and the squares had said 0.79. In 961 of the 1,000 analyses the result is within two of these. Only 67 of them are wrong by more than 1.4 percent, in one direction or the other.

::: example ex:ubg-straight-sum (The straight sum)
Added without squares the four sources give $0.30 + 0.60 + 0.10 + 0.40 = 1.4$ percent. When would this be the right number? All four errors must go the same way, and each of them must be as large as its $u$ or larger.

The first of two signs is free, and each of the other three has one chance in two to agree with it. That is one in eight. Each error is larger than its $u$ in 32 of 100 cases, so all four are in $0.317^4$, or one in a hundred. Together this is about one analysis in 800. A budget that adds straight is made for this one day.
:::

Dice also show where the squares end. They need errors that do not know of each other. If two bones hang on one cause, for example two solutions from one bad flask, their errors always go the same way. Then these two *do* add straight, and only then.

::: check chk:ubg-the-salesman
A laboratory measures nitrate in the soil of a field. @fig:ubg-check-salesman has its four sources: the bags of soil 3.0 percent, the thinning 0.5, the calibration line 1.0, the repeats 1.0.

1. How large is the total, and which share has the largest source?
2. A salesman offers a pipette that is twice as good. What does it bring?
3. The laboratory could take twice as many bags from the field instead. What does that bring?
4. After that, which source is the largest one?
:::

::: figure fig:ubg-check-salesman {fig=a1-13-check-the-salesman width=1}
For the check. The four sources of a method for nitrate in soil. The numbers are invented.
:::
