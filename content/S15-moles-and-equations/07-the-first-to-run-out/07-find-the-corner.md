---
title: Find the corner
---

**These numbers are invented.** We made them for this page, with a small spread as a scale gives it. We looked for a printed table of such a run with an open source, and found none.

Real points do not lie on a line. They lie near it. So a corner is not a point that you can read from a list. You find it with a ruler.

::: figure fig:run-data-lab-corner {fig=s15-07-data-lab-corner width=1}
Eleven invented cups. Each one has 50 mL of the same vinegar, and nobody has told us how strong it is.
:::

::: lab lab:run-find-the-corner (How strong is this vinegar?) {kind=data data=none}

The table has the points of @fig:run-data-lab-corner. You need a pencil and a ruler.

| Soda, g | Gas, g |
| --- | --- |
| 0.0 | 0.01 |
| 0.5 | 0.28 |
| 1.0 | 0.49 |
| 1.5 | 0.80 |
| 2.0 | 1.08 |
| 2.5 | 1.29 |
| 3.0 | 1.43 |
| 3.5 | 1.49 |
| 4.0 | 1.46 |
| 4.5 | 1.50 |
| 5.0 | 1.45 |

1. Lay a straight line through the first six points, so that about as many lie above it as below. It must go through zero. Why?
2. Lay a flat line through the last five points. Take their mean for the height.
3. Where do the two lines meet? Read off the grams of soda at the corner.
4. Work out the moles of soda at the corner. How many moles of acid were in the cup?
5. How many grams of acetic acid are this? The 50 mL have a mass of 50.2 g. How strong is the vinegar, in percent?
6. Do it once more with only the height of the flat line. Do the two answers agree?

:::

## What we get

The first line goes through zero, because no soda gives no gas. Its slope is 0.525 g of gas for each gram of soda. The sum promises 44.01/84.01 = 0.524. The mean of the last five points is 1.47 g. So the lines meet at 1.47/0.525 = 2.80 g of soda.

This is 0.0333 mol of soda, and so 0.0333 mol of acid. Its mass is 0.0333 mol × 60.05 g/mol = 2.00 g. In 50.2 g of vinegar this is 4.0 percent. The height gives the same: 1.47 g of CO₂ is 0.0334 mol.

Did you get a corner at 2.7 g or at 2.9 g? That is fine. A line that is drawn by eye through points with a spread can be off by 0.1 g. Then your vinegar has between 3.8 and 4.1 percent.

## Why not read it from one cup?

One cup with much soda would do, if you trust it: the height of the flat part tells the acid. But one point can be wrong by 0.04 g, and you would not see it. Five points in a flat row show each other's mistakes. And the row tells you that it *is* flat. With only one cup you cannot know on which side of the corner you are.

This way to find an amount has a future. In Chapter 11 you add a reagent drop by drop, until the other one has just run out.
