---
title: Approximation
---

::: figure fig:apx-first-month {fig=f1-12-first-month width=1}
What is left of the polonium in the first 30 days. Two people have computed it. One used a straight line and the other the exponential. How will the two go on?
:::

A small source of polonium-210 lies in a locked box of steel. It loses half a percent of its atoms each day, for they turn into lead. Somebody must order a new source in time. When is this one gone?

One person takes a ruler. Half a percent a day is one part in 200, so after $t$ days the part $1 - t/200$ is left. The other takes the exponential of @sec:slo-exp. @fig:apx-first-month has both answers for the first month. After 30 days the first says 85.0 percent and the second 86.0 percent. For ordering a source this is the same number, and the ruler was quicker.

So use the ruler, and ask it for 200 days. How much is left then? Take a vote before you read on:

1. Nothing. Two hundred times half a percent is all of it, and the ruler says so.
2. About a quarter. The half-life is 138 days, and 200 days are nearly two of them.
3. More than a third. Two half-lives leave a quarter, and 200 days are less than two.
4. More than a half. A half percent is so little that it hardly matters.

The third answer is right: 37 percent is still there. The straight line says zero. Nobody made a mistake with the numbers, and the line did not turn bad on one day. It was a little wrong from the first hour, and the little grew.

An approximation is a tool with a range. Chemists use dozens of them, and most have a short name: "neglect $x$ because it is small", "for dilute solutions", "a bond is a spring". The names do not say how far the range goes. Small against what? How wrong is the answer then? This chapter gives you ways to find out, on paper, before you trust the number.

## Goals

After this chapter you can:

- replace a curve by its tangent, and say how far you may go;
- add the next term when the tangent is not good enough;
- give a bound for the error, without knowing the exact answer;
- decide which term of a sum may go, and test it afterwards;
- say why a calculator can lose all its digits in one subtraction, and write the formula in a form that keeps them.

## Are you ready?

1. What is the slope of $\mathrm{e}^{-kt}$ at $t = 0$? @sec:slo-exp has it.
2. What is the slope of $x^2/2$? @sec:slo-square has it.
3. A number should be 0.80, and you find 0.76. By how many percent of the right value are you wrong?
4. A solution has $1.0\times10^{-3}$ mol/L of $\ce{H3O+}$. What is its pH?
5. An acid has $\mathrm{p}K_\mathrm{a} = 4.76$. What is $K_\mathrm{a}$?

The answers are $-k$; $x$; 5 percent; 3.0; $1.7\times10^{-5}$.

## Predict

In @sec:pro-short you met a short formula for a weak acid, $h \approx \sqrt{K_\mathrm{a}c}$. It leaves out that some of the acid has split. You have two glasses of ethanoic acid. One is concentrated, with 1 mol/L, and one is dilute, with 0.0001 mol/L. In which glass does the short formula come nearer to the truth? Many people say "in the dilute one, because there everything is small". Write down your choice and one sentence with your reason. Section 12.3 comes back to it.
