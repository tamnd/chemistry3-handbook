---
title: The largest line rules
---

All five places have a number now, so we can add them. But how? If all five errors go the same way at the same time, they pile up to 4.0 percent. That would be bad luck of a rare kind, because no input knows of another one. Some go up, others go down. So their squares add, as in @eq:sca-squares-add. There the errors were in grams, and here they are in percent. This is allowed because the inputs are multiplied in @eq:bud-density, and Chapter 6 shows why.

## The whole table {#sec:bud-table}

| Line | How do we know? | Shape | $u_i$, percent | $u_i^2$ |
| -------------------- | ---------------------------- | --------- | ------ | ------ |
| marks of the syringe | standard, ±4 percent | flat | 2.31 | 5.33 |
| factor of the scale | our guess, ±2 percent | flat | 1.15 | 1.33 |
| hand, five fills | 20 fills, simulated | repeats | 0.43 | 0.18 |
| steps of the display | 0.1 g, two times | flat | 0.08 | 0.007 |
| temperature | our guess, 17 to 23 °C | flat | 0.04 | 0.001 |
| **together** | | | **2.62** | **6.86** |

The last line comes from the squares: $\sqrt{6.86} = 2.62$. Such a table is called an **uncertainty budget**. @fig:bud-budget-syringe draws it.

::: figure fig:bud-budget-syringe {fig=f3-05-budget-syringe width=0.85}
The budget of the water in the cup. The bars are the five lines, and the dark one below is the total. It is hardly longer than the first line.
:::

Now 2.62 percent of 1.015 g/mL is 0.027 g/mL, and the report reads
$$ \rho = \qty{1.015}{g/mL} \pm \qty{0.027}{g/mL}. $$

And the vote from the beginning? The table has 0.998 g/mL, and this is 0.017 below our result. The gap is smaller than one standard uncertainty. A measurement like this one is that far off often, in the best of hands. So the fifth answer was the right one: we have found nothing wrong.

Read this sentence with care. It does not say that the scale is good and that the syringe is good. It says that this measurement cannot tell. A scale that shows 1.5 percent too much would fit into this picture without any trouble, and you know from Chapter 4 that our simulated scale does exactly that.

## Squares forget the small ones {#sec:bud-small-lines}

Look at the total again: 2.62. The first line has 2.31 by itself. Four more doubts have come to it, and together they added only 0.31. How can that be?

Draw each line as a square with the side $u_i$, as in @fig:bud-squares-that-add. What adds is the area. The two last squares are dots.

::: figure fig:bud-squares-that-add {fig=f3-05-squares-that-add width=0.95}
The five lines as squares. Their sides are the uncertainties in percent. Their areas together are the area of the large square, whose side is the total.
:::

::: derivation der:bud-share (The share of a line) {lean="none: rests on the rule that the squares of independent errors add"}
1. The squares add: $u^2 = u_1^2 + u_2^2 + \dots$
2. Divide by $u^2$:
$$ 1 = \frac{u_1^2}{u^2} + \frac{u_2^2}{u^2} + \dots $$ {#eq:bud-shares}
Each term is the [share]{.idx} of one line. All shares together make 1.
3. Take a line that is $q$ times smaller than the largest one. Its square is $q^2$ times smaller, and so is its share.
<!-- chb:allow U003 q is a factor without a unit -->
4. For $q = 3$ its share is a ninth of the largest share. The total of two lines 3 and 1 is $\sqrt{9 + 1} = 3.16$, and this is only 5 percent more than 3.
:::

In our budget the marks have 78 percent of the whole, the scale 19 and the hand 3 (@fig:bud-shares). The steps have one part in a thousand, and the temperature has less.

::: figure fig:bud-shares {fig=f3-05-shares width=0.95}
The shares of the five lines. Above are the uncertainties themselves, laid end to end, and below their squares. In the lower bar the small lines are gone.
:::

So here is the look of ten seconds. Find the largest line. Put your finger on each line that is less than a third of it. You may forget them, unless there are many of them. Nine lines of a third each have as much area as the large one.

## Where a wrong guess hurts {#sec:bud-wrong-guess}

Two of our lines are guesses. What if they are wrong by a factor of two? Try it.

| We change | from | to | the total goes from 2.62 to |
| -------------------- | ------ | ------ | ------ |
| temperature | 0.04 | 0.07 | 2.62 |
| steps of the display | 0.08 | 0.16 | 2.62 |
| hand | 0.43 | 0.86 | 2.72 |
| factor of the scale | 1.15 | 2.31 | 3.30 |
| marks of the syringe | 2.31 | 4.62 | 4.78 |

You can be as sloppy as you like about the temperature. For the marks you need a good reason for your number. So think about a line for as long as it deserves, and the largest one deserves nearly all your time. This also answers the question about the air. Its doubt of 0.002 percent is a thousand times smaller than the marks.

In @fig:bud-drag-a-line you can change three of the lines yourself. Take the hand and pull it to zero. Then do the same with the marks.

::: figure fig:bud-drag-a-line {fig=f3-05-drag-a-line width=0.95 interactive=drag-a-line}
What a shorter line does to the total. (a) The hand is perfect, and the total falls from 2.62 to 2.58. (b) The marks are perfect, and it falls to 1.23.
:::

## A budget from a laboratory {#sec:bud-cadmium}

::: example ex:bud-cadmium (A solution of cadmium)
A laboratory weighs \qty{100.28}{mg} of cadmium metal, dissolves it and fills up to 100 mL. The purity on the certificate is 0.9999. What is the concentration, and how good is it? The case is example A1 of [@ellison2012].

The formula has three inputs:
<!-- chb:allow U003 the concentration in this example is a mass per volume -->
$$ c = \frac{m P}{V} = \frac{\qty{100.28}{mg} \times \qty{0.9999}{}}{\qty{0.1000}{L}} = \qty{1002.7}{mg/L}. $$

The guide gives an uncertainty of 0.05 mg for the mass. The purity is good to ±0.0001, flat. For the volume the guide has three twigs, the maker of the flask, the filling to the line and the temperature of the room, and together they give 0.07 mL.

| Line | $u_i$, percent | share, percent |
| ------------- | ------- | ------ |
| mass | 0.050 | 34 |
| purity | 0.006 | 0.4 |
| volume | 0.070 | 66 |
| **together** | **0.086** | |

The result is $1002.7 \pm 0.9$ mg/L.
:::

The whole budget is thirty times smaller than ours, and it is built in the same way. Here, too, a line on a neck of glass rules. Not even the finest balance could bring the total below 0.07 percent.

The rod has the shortest budget of all. The shift gives 0.0011 percent, the scatter 0.0003, and together they give $\sqrt{0.0011^2 + 0.0003^2} = 0.0011$. All the care of 100 analyses has disappeared behind one shift that nobody can explain.

::: check chk:the-largest-line-rules
1. Three lines have 4, 3 and 0.5 percent. Say the total without a calculator.
2. A budget has the lines 1.0, 0.4, 0.4 and 0.4 percent. May you forget the three small ones?
3. The largest line has a share of 90 percent. By how much does the total fall if this line becomes zero?
4. Your result differs from the table by three times your $u$. What does the budget say now?
:::
