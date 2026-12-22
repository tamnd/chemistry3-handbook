---
title: Rate Equations
---

::: figure fig:req-generator {fig=f1-07-generator width=1}
A technetium generator, cut open. The molybdenum holds on to the grains of the column. When salt water runs through, the technetium comes along into the empty bottle. Schematic and not to scale, after the description in [@dailymed2026b].
:::

At eight in the morning a pharmacist in a hospital washes a small column with salt water. The column sits in a heavy pot of lead, as in @fig:req-generator, because it holds molybdenum-99, which is radioactive. The molybdenum stays where it is. What comes out with the water is technetium-99m, which forms from the molybdenum all the time. The hospital needs it for the scans of the day. One wash a day, always at the same hour, suits such a column, says a guide for the people who do this work [@eanm2019, page 68].

Today one scan was forgotten. It is two in the afternoon, and the technetium of the morning is used up. The column has had six hours to fill again. How much technetium is in it now, compared with the most that it will ever hold after this wash?

Two half-lives are all that you know. Molybdenum-99 has one of 65.9 hours, and technetium-99m has one of 6.0 hours [@lnhb]. Take a vote before you read on:

1. About a quarter. Six hours are a quarter of a day, and the column is full after a day.
2. About half. Six hours are one half-life of technetium.
3. More than half, and by a good deal.
4. Nearly nothing. In six hours only 6 percent of the molybdenum has changed.

Each answer has a reason, and three of the reasons lead to a wrong number. The trouble is that two things happen at once. New technetium comes, and technetium that is there goes away again (@fig:req-two-oclock). How fast it goes depends on how much there is, and this is the number that we are looking for.

::: figure fig:req-two-oclock {fig=f1-07-two-oclock width=1}
What the two half-lives tell you, with the amount at eight o'clock as 100. After six hours the column has 94 of its molybdenum, and the bottle has 50 of its technetium. The open bar is the question, and its height tells you nothing yet.
:::

So we have a rule for the *slope*, and we want the *curve*. In Chapter 4 you had the curve and found its slope. In Chapter 5 you had the slope at each time and added it up. Here the slope depends on the curve itself. An equation of this kind is called a differential equation. The name is longer than the idea. You will solve the first one with a ruler.

The same two equations tell how a medicine goes into the blood and out again, and how much of a middle product you can catch in a flask before it reacts further. The column of the hospital is the cleanest case that we know, because nothing disturbs its nuclei.

## Goals

After this chapter you can:

- read a rate equation as a rule for the slope at each point, and find the resting value before you solve anything;
- solve an equation of the first order, step by step, and test the result by putting it back;
- do the same for a reaction of the second order, for a reaction that goes both ways, and for a tank with a flow;
- derive the three curves of A → B → C, and the time at which there is most of B;
- say which of two steps the product waits for, and what a measured curve cannot tell you about them.

## Are you ready?

1. A curve falls by 0.6 mol/L in the first 3 minutes. What is its mean slope, with sign and unit?
2. What is the slope of $c_0\,\mathrm{e}^{-kt}$? @sec:the-rules has it.
3. What is $\int_2^6 \mathrm{d}x/x$? @sec:a-small-table has it.
4. A reaction has the rate law $r = k\,c$. The concentration falls to one half. What happens to the rate?
5. What is $\ln \frac{1}{2}$, to two places?

The answers are $-0.2$ mol/(L min); $-k\,c_0\,\mathrm{e}^{-kt}$; $\ln 3$; it falls to one half too; $-0.69$.

## Predict

Substance A turns into B, and B turns into C. Both steps are of the first order, and the second is a little faster than the first. At the start there is only A. Take a sheet of paper, copy the axes of @fig:req-predict-frame, and draw the three amounts against the time. Mark the place where B is highest. Keep the sheet. Section 7.4 comes back to it.

::: figure fig:req-predict-frame {fig=f1-07-predict-frame width=1}
A frame for your drawing. The three starting points are given. The rest is yours.
:::
