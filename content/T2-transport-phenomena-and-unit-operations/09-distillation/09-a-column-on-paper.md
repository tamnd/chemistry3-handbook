---
title: A column on paper
---

This is the page to which the last two chapters have led. You get four sentences and an empty square. At the end you have a column. *Nobody has done this page yet with a clock beside it.* So we cannot tell you how long it takes. If you do it, you are the first.

It is a lab with pencil and paper. Nobody boils anything. The two substances A and B are the pair of the whole chapter, and here they are only numbers.

::: lab lab:dst-a-column-on-paper (A column on one sheet) {kind=activity materials=none}

You need squared paper, a sharp pencil, a ruler and a pocket calculator. Close the book on all pages but this one.

**The task.** A boiling liquid with equal amounts of A and B comes in, 100 mol each minute. The top product shall have 95 percent of A and the bottom product 5 percent. On each stage the vapour is 2.5 times richer, in the sense of the relative volatility. To boil one mole takes 32 kJ, for both substances.

**What we want to know.** The list does not stand in the order of the work.

- How much heat does the boiler need each minute, and how much is this in kilowatts?
- What is the smallest number of stages that can do it?
- How many moles leave at the top, and how many at the bottom?
- Which reflux ratio is too small, however high the tower is?
- The column runs with one and a half times this ratio. How many stages does it have, and on which one does the feed come in?
- A tray does 60 percent of a stage. How many trays do you order?

**What to hand in.** One drawing of the tower with its five streams, one diagram, and six numbers with their units. Then one sentence that answers this question: *which of your numbers would you have to buy, and which ones are walls?*

::: figure fig:dst-milestone-sheet {fig=t2-09-milestone-sheet width=1}
The empty sheet, with two scales and the diagonal. Copy it with a side of 20 cm, because on this small square the steps near the corners are too narrow.
:::

:::

## Stop: a check {#sec:dst-stop}

If your first three corners on the curve do not lie near $x$ = 0.88, 0.80 and 0.70, look for the fault now. Most likely the upper line starts in the wrong place. If they do, go on. The other nine you must find without help.

## Your points {#sec:dst-points}

Compare with @sec:dst-solved only when your sheet is full.

| What | Points |
| --- | ---: |
| drawing of the tower with five streams | 2 |
| the curve | 2 |
| first edge | 3 |
| second edge | 3 |
| the steps, with a clean corner on each line | 4 |
| heat | 2 |
| trays | 1 |
| the second case (@lab:dst-second-pair) | 2 |
| the two sentences | 1 |

*20 points.* You can sit down with an engineer, and you both speak the same language.

*15 points or more.* Look where the missing ones are. For the two edges read @sec:dst-all-back and @sec:dst-least-reflux again.

*10 points or more.* The balances are right, and the steps are not yet. Go back to @fig:dst-one-corner-one-tray and say aloud what each corner is.

*Fewer than 10.* The page came too early. Begin again with @sec:eqs-steps and with the first three floors. The column will wait.

## The second case has real numbers {#sec:dst-second}

Nobody has measured the first case. The factor 2.5 on each stage is a model. So take two liquids that Jan von Zawidzki measured in 1900 at 85.05 °C: dibromoethane (A) and dibromopropane (B) [@zawidzki1900]. In Chapter 8 you computed $\alpha$ from this table (@lab:eqs-zawidzki). Now you build a column on it. You only use his numbers, and nobody handles the liquids, because they are harmful.

::: lab lab:dst-second-pair (The same sheet with measured points) {kind=data data=zawidzki-1900}

You need what you had before, and a new sheet. Zawidzki gives the share of dibromopropane, the *less* volatile one. We have taken each of his numbers from 100, so that A is the more volatile substance, as everywhere in this chapter. The whole table stands in the data of this book under the name `table-30`.

| $x_\mathrm{A}$, percent | $y_\mathrm{A}$, percent |
| ---: | ---: |
| 14.04 | 17.55 |
| 19.95 | 25.06 |
| 27.97 | 34.14 |
| 37.97 | 44.65 |
| 47.37 | 54.72 |
| 58.20 | 65.49 |
| 69.52 | 76.04 |
| 77.79 | 81.78 |
| 85.25 | 87.91 |

The feed is half and half and boils. The products shall have 80 and 20 percent. Take the flows as the same on all floors.

1. Draw the points and join them with straight lines or with a smooth curve.
2. Lay the ruler against it and find the least reflux.
3. Count the fewest stages. You do not have to draw a second diagram for this. Which line do you use?
4. Draw the lines for one and a half times the least reflux, and count.
5. Now do 2, 3 and 4 once more with $\alpha = 1.30$ in place of the table. For the first two the formulas are enough.

Then write two sentences. Why do the two columns of numbers differ? And which of them would you trust near the corner of the diagram, at 98 percent?

The table is for one *temperature*. A real column has one pressure, and its temperature changes from floor to floor. So this is an exercise with measured numbers, and it is no design.
:::

## Solved: the first case {#sec:dst-solved}

*Cover this part until your sheet is full.*

::: figure fig:dst-milestone-solution {fig=t2-09-milestone-solution width=1}
The full sheet of the first case, with $R = 1.65$, twelve corners and the feed on stage 6. Computed.
:::

*The two products.* 50 mol each minute at the top and 50 mol at the bottom.

*First edge.* $\ln 361/\ln 2.5 = 6.43$ stages. On paper these are seven corners.

*Second edge.* $R_\mathrm{min} = (0.950 - 0.714)/(0.714 - 0.500) = 1.10$.

*Between the edges.* $R = 1.65$. There are twelve corners, or 11.7 stages, and the feed comes in on number 6. If you found 12 corners and the feed on 6, that is right. If you found 11 or 13, look at the corners near the feed.

*Heat.* $50\times2.65 = 132.5$ mol of vapour each minute take 4240 kJ. That is 71 kW.

*Trays.* $10.7/0.60 = 17.8$, so 18, and the boiler comes on top of that. If you had 20, you forgot that the boiler is one of the stages.

*The sentence.* Something like this: "I buy trays and heat, and I may take more of the one and less of the other. The 6.4 stages and the reflux of 1.10 are walls, because they come from the curve and from what the customer wants." At the second wall the heat would be $50\times2.10\times32 = 3360$ kJ each minute, with a tower that never ends. So even there the bill is not small. Chapter 12 asks for the lowest bill of all.

## Solved: the second case {#sec:dst-solved-second}

| | from $\alpha = 1.30$ | from the measured points |
| --- | ---: | ---: |
| fewest stages | 10.6 | 9.6 |
| least reflux | 3.60 | 3.09 |
| stages at one and a half times the least reflux | 18.4 | 17.0 |

These are computed with straight lines between all points of `table-30`. With the nine rows printed above, the last column has 9.5, 3.09 and 16.7. On your paper the numbers in the last column may differ by half a stage. That is no fault.

*Why do they differ?* In the middle of the table $\alpha$ is about 1.33 and not 1.30. That looks like nothing. But a stage does $\ln\alpha$, and $\ln1.33$ is 9 percent larger than $\ln1.30$. *With close pairs each hundredth of $\alpha$ counts.*

*Which one would you trust near the corner?* Neither without a second look. Near the corner the measured $\alpha$ falls to 0.34, because there one divides by a tiny share (@sec:eqs-zaw-answers). The round number does not know the liquids at all. But for two such alike liquids it is the better guess there.

::: check chk:dst-milestone
Compare your sheet with the two solutions. Which of your numbers was farthest off, and why?
:::
