---
title: Fitting
---

::: figure fig:cur-opening {fig=f5-05-opening-two-outputs width=1}
One program, the same 21 points, and two starts. Both runs end without a message.
:::

A dye fades in the light, and a program is asked for its constant. It gets 21 readings, from the start to four minutes. It also needs a first guess for the constant $k$, because it must begin somewhere. With the guess 0.3 it works for a moment and prints 1.000 per minute. A friend runs the same program on the same readings, and his first guess is 6. His program works for a moment as well, and it prints 67,084.103 per minute.

No warning. No red line. Both numbers have three decimals, and the second one even has more digits in front. Which of the two would you have believed, if you had seen only one?

Plot them, and the question is over. The first curve goes through all the points. The second one falls to zero before the second reading, and then it lies on the floor while the dye is still there.

::: figure fig:cur-plot-shows-it {fig=f5-05-plot-shows-it width=1}
The two answers as curves. The points are computed from $\mathrm{e}^{-t}$, so here we know that $k = 1$ per minute is right.
:::

How can a program that looks for the best curve give such a thing? It did what its rules say. A fit does not look over the whole country for the lowest place. It stands where you put it, feels the slope of the ground under its feet, and takes a step downhill. When it feels no slope any more, it stops and tells you where it stands. It may be in the valley. It may also be on a high plain, far from everything.

::: figure fig:cur-three-views {fig=f5-05-three-views-fit width=1}
A dye that fades, in three views. The glass gets paler, single molecules change at moments that nobody can foretell, and the plot has points with a curve. The program sees only the points.
:::

In this chapter you do two steps of a fit with a pencil. Then a program of a few lines does the same steps, and we send it out from good places and from bad ones. After that come two questions that no program answers for you: which model may I use, and how far can I trust the number after the ±? At the end there is a cup of warm water, an hour long, and a table of 1921 that is waiting for your first constant.

## Goals

After this chapter you can:

- say what a program does when it fits a curve, and do two steps of it by hand;
- read good starting values from a plot;
- notice a walk that went wrong, and find a false answer by starting from ten places;
- compare two models without $r^2$, and say what the data cannot tell you;
- give an uncertainty that also holds the scatter from run to run.

## Are you ready?

1. A line passes a point at a height of 0.60, and the point lies at 0.55. How large is the residual, and what does least squares do with it?
2. How fast does $\mathrm{e}^{-kt}$ change when $k$ grows a little?
3. Newton's method looks for a place where a curve is zero. What does it do in one step?
4. The half-life of a decay of the first order is 7.7 minutes. How large is $k$?

Here are the answers. In question 1 the residual is $0.55 - 0.60 = -0.05$ (@def:fit-residual), and least squares squares it and adds it to the squares of all other points (@def:fit-best-line). In question 2 the slope is $-t\,\mathrm{e}^{-kt}$, by the rules of @def:slo-derivative and @der:slo-exp: the larger $k$, the lower the curve. In question 3 it follows the tangent down to zero and looks again from there (@der:num-newton). In question 4 it is $k = \ln 2/\qty{7.7}{min} = \qty{0.090}{1/min}$.

## Predict

Somebody measures a dye that fades from 1 to almost nothing, and each reading has an error of about 0.02, at the start as well as at the end. She finds $k$ in two ways. First she takes the logarithm of each reading and draws the best straight line. Then she fits the curve itself. Do the two constants agree? If not, which of them would you trust more? Write down your guess with one reason. @sec:cur-equal-errors has 4000 runs of this kind.
