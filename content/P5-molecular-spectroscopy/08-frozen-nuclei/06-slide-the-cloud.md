---
title: Slide the Cloud
---

**Not yet tested by a person.** We planned this lab on paper. A program did the counting, and no reader has done it for us yet.

## The question

The weights of the bands come from the overlap of two clouds. An overlap is something that you can see and count. So take the upper valley with six of its states on paper, and slide the old cloud over it with your own hand. When does the row begin to be long?

Write down a forecast first. With no shift the first band has everything. I think that the second band is stronger than the first one from a shift of ______ squares.

::: lab lab:fcp-slide-the-curve (One cloud over six) {kind=activity materials=none}

You need a thin sheet of paper that you can see through, a soft pencil and a ruler. The work takes about 45 minutes. @fig:fcp-lab-clouds has the clouds. Both valleys are springs of the same kind. One square is half as wide as the width $\sigma$ of the lowest cloud, and each cloud covers 40 squares in all.

::: figure fig:fcp-lab-clouds {fig=p5-08-lab-two-curves width=1}
The lab. On top the old cloud, which you trace. Below, the six lowest states of the upper valley, each on its own squares. Teal hills have the sign plus and orange hills the sign minus. The dashed line is the middle of the valley.
:::

1. **Trace** the old cloud from the top of the figure on the thin sheet, with its base line and its middle line. Mark the squares along the base line, too.
2. **No shift.** Lay the sheet on state 0, middle on middle. Count the squares that lie under *both* curves. Count a cut square as a half. Write the number in the sheet of @fig:fcp-lab-table.
3. **Go on to state 1**, still with no shift. Now there are two hills. Count the squares under the teal hill and those under the orange hill, and take the difference. The sign of the result does not matter.
4. **The same for states 2 and 3.**
5. **Two squares.** Move the thin sheet two squares to the left, so that its middle stands two squares left of the dashed line. Do states 0 to 3 again.
6. **Four squares**, states 0 to 3.
7. **Seven squares**, all six states.
8. **Mark** in each row of your sheet the largest number.

::: figure fig:fcp-lab-table {fig=p5-08-lab-table-of-overlaps width=1}
The sheet of the lab. The first line is filled in as far as the first two states.
:::

:::

## Compare

Do your own work first. These numbers were counted by a program. Yours may be off by two squares.

| Shift | State 0 | State 1 | State 2 | State 3 | State 4 | State 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| none | 40 | 0 | 1 | 0 | 4 | 0 |
| 2 squares | 25 | 17 | 3 | 2 | | |
| 4 squares | 13 | 19 | 13 | 8 | | |
| 7 squares | 3 | 8 | 12 | 13 | 10 | 8 |

**What the numbers say.** With no shift only state 0 answers. The others have hills of both signs under the cloud, and the hills cancel. With two squares the row begins, and state 0 is still the largest. With four squares the second band has passed the first. With seven squares nearly nothing goes to state 0, and four bands are about equally strong. You have made a long row with your hand.

**What the lab leaves out.** We counted squares under both *clouds*. The law asks for something else: multiply the two *functions* at each place, add up with the signs, and take the square of the sum. The rule of squares is only a cousin of it. The true weights are these:

| Shift | State 0 | State 1 | State 2 | State 3 | State 4 | State 5 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| none | 1 | 0 | 0 | 0 | 0 | 0 |
| 2 squares | 0.78 | 0.19 | 0.02 | 0.00 | | |
| 4 squares | 0.37 | 0.37 | 0.18 | 0.06 | | |
| 7 squares | 0.05 | 0.14 | 0.22 | 0.22 | 0.17 | 0.10 |

So the true change of places is at *exactly* four squares, two widths of the cloud, where the mean number of steps is one (@ex:fcp-mean-one). Counting finds it a little early. But the count shows what matters: which band is large, how the greatest one moves up, and why a state with many hills gives nothing.

**If your numbers differ.** If state 1 gives 20 with no shift, you have added the two hills and not subtracted them. If state 0 stays the largest at four squares, you have moved the sheet by two.

**Change one thing.** Slide the sheet seven squares to the *right*. Forecast first: does the row change? What does this say about the direction of the shift (@sec:fcp-what-it-did)?
