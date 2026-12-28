---
title: The next best point
---

You have time for six runs. Which six? Most people answer from habit: evenly spaced, from low to high, one after the other. Each of these three words can be wrong. A plan begins with the question that it has to answer.

A handbook of statistics puts the aim in one line. Choose the runs so that you get the most information for a given effort [@nistpri2012]. This section takes four steps toward it.

## Spread them {#sec:rfd-spread}

::: figure fig:rfd-spread-the-points {fig=t6-02-spread-the-points width=1}
Six rates with 5 percent of error each. On the left all six stand close together, on the right they are spread. The fans show which orders agree with them.
:::

::: example ex:rfd-order-from-two (An order from two rates)
Two rates have an error of 5 percent each. The concentrations are 1 and 2, in any unit. How well do you know the order? And with 1 and 10?

*The order* is $n = \ln(r_2/r_1)/\ln(c_2/c_1)$. The upper part has the error $\sqrt2 \times 0.05 = 0.071$.

*From 1 to 2.* $0.071/\ln 2 = 0.10$.

*From 1 to 10.* $0.071/\ln 10 = 0.03$.

*Look back.* The lever is the logarithm of the *ratio* of the concentrations. From 1 to 2 is as long as from 5 to 10. Volume P4 has the same count in @sec:fad-empty-places.
:::

Six points in a heap between 0.45 and 0.55 give the order to 0.30. This is so poor that one half and one look the same. The same six points, spread from 0.1 to 1.0, give it to 0.03. The work was the same.

## Repeat, and repeat the whole run {#sec:rfd-repeat}

Repeats have two uses. They make the mean better, with the root of their number: four runs give half of the error. And they show how large the error *is*. Without a repeat you only know what the maker of the instrument says.

But what is a repeat? Read the same flask four times, and you learn how the instrument trembles. The error of the flask itself, of its weighing and its bath, is the same in all four readings. You will not see it. A repeat begins at the balance, with a new solution. @lab:rfd-eighteen-runs shows with real data how large the gap between the two is.

## Mix the order {#sec:rfd-mix-the-order}

::: figure fig:rfd-order-of-the-day {fig=t6-02-order-of-the-day width=1}
Six runs with a catalyst that loses 4 percent of its force in each run. Above, the concentrations rise during the day. Below, they are mixed. The bars are the measured rates over the true ones.
:::

A catalyst gets tired, a lamp gets weak, and the room gets warm in the afternoon. All this goes on in the background while you change the concentration.

::: example ex:rfd-tired-catalyst (An order made by the clock)
A reaction is of order one. Six runs have the concentrations 0.2, 0.4, 0.6, 0.8, 1.0 and 1.2 mol/L. The catalyst loses 4 percent of its force with each run. Which order do you find when the runs go from low to high?

*What happens.* The lowest concentration meets a fresh catalyst. The highest one meets a catalyst with $0.96^5 = 0.82$ of its force. So the high rates come out too low.

*The line* of $\ln r$ against $\ln c$ through the six points has the slope 0.89. From high to low it is 1.11.

*Mixed.* In the order 0.8, 0.2, 1.2, 0.6, 0.4, 1.0 the slope is 0.98. The points now scatter more round their line, and this is good. The drift shows itself as noise and no longer as chemistry.
:::

Write the runs on slips of paper, mix them and draw. It is what the handbook advises [@nistpri2012]. For a thing that you know and can hold still, there is something better. Do all runs of one question with one batch of the catalyst, or on one day. The handbook has the short form: "Block what you can, randomize what you cannot."

And come back. Do one run at the beginning, once more in the middle and once more at the end, always the same. If the three agree, nothing has drifted. If they fall, you know how fast. Three runs of this kind belong to every plan, and the handbook asks for them too.

::: check chk:rfd-first-run-again
Somebody measures eight rates from low to high concentration. The first run gave 0.0200 mol/(L min). At the end of the day the first run is done again, and it gives 0.0170.

1. The error of one rate is 3 percent. Is this an accident?
2. The eight rates look like order 0.8. What may the true order be: higher or lower?
3. Can you repair the table, or must you do all runs again?
:::

## Go where the laws part {#sec:rfd-where-laws-part}

::: figure fig:rfd-next-point {fig=t6-02-next-point width=1 interactive=rfd-next-point}
The two laws of the opening table, and one more reading. Slide its time. The strip below shows how many errors of a reading lie between the two laws at this time.
:::

Two laws agree with your points, and you may do *one* more reading. Do not take it where your other points are. There both laws say the same, and so the reading cannot choose. Compute both curves, and look for the place where they are furthest apart.

::: example ex:rfd-one-reading (One reading against thirty tables)
The two fits of @sec:rfd-two-lines are $c = \mathrm{e}^{-0.0175t}$ and $c = 1/(1 + 0.0205t)$, in mol/L with $t$ in minutes. When should the next reading be?

| $t$, min | First order | Second order | Gap in errors of 0.01 |
| ---: | ---: | ---: | ---: |
| 24 | 0.657 | 0.670 | 1 |
| 60 | 0.350 | 0.448 | 10 |
| 100 | 0.174 | 0.328 | 15 |
| 150 | 0.072 | 0.245 | 17 |
| 300 | 0.005 | 0.140 | 13 |

*Where?* The gap is largest near 150 min. But it is already ten errors wide at 60 min, and that is enough. Go home early.

*What is it worth?* Every new reading also bends the wrong curve a little toward itself, so the true gain is smaller than the gap. We computed it with new fits. One reading at 100 min speaks against the wrong law as strongly as thirty more tables of the first kind.

*Look back.* This is no trick with numbers. It is a question asked in the right place.
:::

Both parts of the plan are one idea. Points at the ends are good for the slope of a law that you trust. Points where the laws part are good for choosing the law. First choose, then sharpen.

## When you need not choose {#sec:rfd-no-need-to-choose}

Sometimes two laws cannot be told apart anywhere in your range, with any number of points. Then ask a last question: does the vessel care?

If the tank will work inside the range of the readings, both laws give nearly the same rate there. This is what "cannot be told apart" means. Take either, write down the range, and go on. The dye of @lab:rfd-a-dye-that-fades has this case.

If the vessel will work outside, then no computer can help. You need one more run, out there.

::: example ex:rfd-six-runs (Six runs for one question)
A tank shall turn 80 percent of A into B at 50 °C. The feed is always 1.0 mol/L. You have six runs in a small tank. Plan them.

*The question* is the rate at 0.2 mol/L and 50 °C, and not the law of the world.

*The plan.* Two runs with an outlet near 0.2 mol/L: they answer the question. One run near 0.3 and one near 0.1, in case that the large tank does a little worse or better. One run near 0.2 at 45 °C, for you will want to know what a cold day does. And the first run once more at the end.

*The order.* Draw slips for the four in the middle.

*Look back.* We left out the initial rate, though each course begins with it. The tank never sees 1.0 mol/L.
:::
