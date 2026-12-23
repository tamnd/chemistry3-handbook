---
title: Digits that die
---

An acid of middle strength has $K_\mathrm{a} = 0.012$. There is little of it in the water, $c = 1.0\times10^{-6}$ mol/L. How much of it has *not* split?

A dilute acid splits nearly completely, so you expect a small number. No short formula this time. You take the exact solution of @eq:apx-quadratic and a calculator with eight digits:
<!-- chb:allow U003 pure numbers of mol/L, and R is a root and not the gas constant -->
$$ h = \frac{-K_\mathrm{a} + \sqrt{K_\mathrm{a}^2 + 4K_\mathrm{a}c}}{2}. $$ {#eq:apx-bad-form}
It gives $h = 0.0000010000000$. Then $c - h$ is the acid that is still whole. The display shows 0.

Not one molecule? The true value is $8.3\times10^{-11}$ mol/L. That is fifty million million molecules in each litre. The formula was exact, every step was typed in correctly, and the answer lost them all.

## A crucible on the balance {#sec:apx-lost}

The same thing happens on a balance. A chemist must find the mass of a little white solid that was dried in a crucible. She weighs the crucible empty and then with the solid:
$$ \qty{18.2573}{g} - \qty{18.2406}{g} = \qty{0.0167}{g}. $$
Both readings have six digits. The difference has three. The first three digits were the same, 18.2, and they told only about the crucible. They went away in the subtraction, as in @fig:apx-crucible.

::: figure fig:apx-crucible {fig=f1-12-crucible width=1}
Two weighings and their difference. Each reading is uncertain by 0.0001 g, and the difference by up to twice that. Beside 18 g this is nothing, and beside 0.0167 g it is something.
:::

Nothing false has been *added*. The last digit is uncertain by one or two units, as it was before. But first this stood beside 18 g, and now it stands beside 0.0167 g. It is the question of @sec:apx-compare again: small beside what?

::: derivation der:apx-lost (How much a difference loses) {lean="none: an estimate of a size, where two uncertainties add in the worst case"}
Let $a$ and $b$ be two numbers that are nearly equal, and let each be uncertain by the small share $\delta$ of itself. Then each may be off by about $a\delta$. In the worst case one is too high and the other too low, and $a - b$ is off by $2a\delta$. As a share of the difference this is
$$ \frac{2a\,\delta}{a - b} = 2\delta \times \frac{a}{a - b}. $$ {#eq:apx-lost}
:::

The factor $a/(a-b)$ says how much is lost. For the crucible it is $18.26/0.0167 = 1090$. Each reading was good to 0.00055 percent, and the difference is good to 1.2 percent. Each power of ten in the factor costs you one digit. This is called the [loss of digits]{.idx} by [cancellation]{.idx}.

Now look into the calculator, in @fig:apx-bad-difference. The root is 0.012002000 with eight digits. It loses four of them against 0.012000000. The four digits that are left are still good for a pH. But then comes a second subtraction, $c - h$. It needs the digits that died one line before.

::: figure fig:apx-bad-difference {fig=f1-12-bad-difference width=1}
Two subtractions with eight digits. The grey digits are equal above and below, and they vanish. After the second line nothing is left. The true digits are given on the right.
:::

## The same formula in other clothes {#sec:apx-other-form}

Must you buy a better calculator? With twelve digits it gives $8.33\times10^{-11}$, right to three digits. For ten times less acid it gives $8.5\times10^{-13}$ and not $8.33\times10^{-13}$, and the trouble is back. It is better to remove the subtraction.

::: derivation der:apx-conjugate (A quadratic formula without the subtraction)
<!-- chb:allow U003 pure numbers of mol/L, and R is a root and not the gas constant -->
Call the root $R = \sqrt{K_\mathrm{a}^2 + 4K_\mathrm{a}c}$. The dangerous part is $R - K_\mathrm{a}$. Multiply it by $R + K_\mathrm{a}$, where nothing can cancel:
<!-- chb:allow U003 pure numbers of mol/L, and R is a root and not the gas constant -->
$$ (R - K_\mathrm{a})(R + K_\mathrm{a}) = R^2 - K_\mathrm{a}^2 = 4K_\mathrm{a}c. $$
On paper the two squares $K_\mathrm{a}^2$ cancel exactly, before any digit is rounded. Divide by $2(R + K_\mathrm{a})$:
<!-- chb:allow U003 pure numbers of mol/L, and R is a root and not the gas constant -->
$$ h = \frac{R - K_\mathrm{a}}{2} = \frac{2K_\mathrm{a}c}{K_\mathrm{a} + \sqrt{K_\mathrm{a}^2 + 4K_\mathrm{a}c}}. $$ {#eq:apx-good-form}
:::

::: lean der:apx-conjugate
<!-- chb:allow U003 pure numbers, and not the quantities with these letters elsewhere -->
**A computer checked this.** Lean checked that the two forms are equal when $K_\mathrm{a}$ is above zero and $c$ is not below zero. It also checked that this $h$ solves @eq:apx-quadratic, and that no other number does so without being negative. Lean works here with exact numbers. So the proof says nothing about the digits that a calculator loses.
:::

@eq:apx-bad-form and @eq:apx-good-form are equal for every $K_\mathrm{a}$ and $c$. In algebra they are one formula. In a calculator they are two. The new one has only a sum in it, and a sum of two positive numbers loses nothing.

And the whole acid? The law of mass action has it without any subtraction. From $K_\mathrm{a} = h^2/(c - h)$ comes $c - h = h^2/K_\mathrm{a}$.

::: example ex:apx-digits (Eight digits, two ways)
Take $K_\mathrm{a} = 0.012$ and use only eight digits in every step. The first way is @eq:apx-bad-form and then $c - h$. The second is @eq:apx-good-form and then $h^2/K_\mathrm{a}$. The last column was computed with forty digits. All numbers are mol/L.

| $c$ | Whole acid, first way | Second way | True |
| --- | --- | --- | --- |
| $10^{-2}$ | $3.510004\times10^{-3}$ | $3.510004\times10^{-3}$ | $3.510004\times10^{-3}$ |
| $10^{-4}$ | $8.195\times10^{-7}$ | $8.1972718\times10^{-7}$ | $8.1972718\times10^{-7}$ |
| $10^{-5}$ | $8.5\times10^{-9}$ | $8.3194736\times10^{-9}$ | $8.3194736\times10^{-9}$ |
| $10^{-6}$ | 0 | $8.3319446\times10^{-11}$ | $8.3319447\times10^{-11}$ |

The first way gets worse from line to line. The second one keeps seven digits or more to the end, with the same calculator. @fig:apx-two-forms counts them. (We left the oxonium of the water out in both ways. In the last line it changes the true value by about one percent.)
:::

::: figure fig:apx-two-forms {fig=f1-12-two-forms width=1}
The digits that survive in the amount of whole acid, for the two forms, with a calculator of eight digits. The number of good digits is counted against the true value.
:::

The figure also shows when you need not care: at $10^{-2}$ mol/L both forms are fine, because $R$ and $K_\mathrm{a}$ are far apart.

## A series can save the digits {#sec:apx-save}

How many atoms of the milligram of polonium decay in one second? By @sec:slo-exp the share that is left after one second is $\mathrm{e}^{-u}$ with $u = kt = 5.798\times10^{-8}$. So the share that has gone is $1 - \mathrm{e}^{-u}$. With eight digits
$$ 1 - \qty{0.99999994}{} = \qty{0.00000006}{} = 6\times10^{-8}. $$
One digit is left, and the answer is 3.5 percent too high.

Here the tangent is better than the exact formula! @sec:one-more-term gives $1 - \mathrm{e}^{-u} \approx u - u^2/2$. The second term is $1.7\times10^{-15}$, so the share is $5.798\times10^{-8}$ with every digit you can want. The one is gone, and nothing can cancel. Of $2.87\times10^{18}$ atoms about $1.66\times10^{11}$ decay in this second.

So an approximation is not always worse than the exact formula. For a small $u$ the exact formula loses more in the calculator than the series loses on paper. Programmers know this. Most languages have an extra function for $\mathrm{e}^x - 1$, often called `expm1`, and it uses a series for small $x$.

## A step can be too small {#sec:apx-valley}

In @sec:slo-zoom a slope came from two points that lie close together, and closer was better. Is this always so? Take a computer that keeps 16 digits. The slope of $\mathrm{e}^x$ at $x = 1$ is $\mathrm{e}$ itself, so you can check it. Compute
$$ \frac{\mathrm{e}^{1+s} - \mathrm{e}^{1}}{s} $$
for smaller and smaller steps $s$. @fig:apx-valley shows the error.

::: figure fig:apx-valley {fig=f1-12-difference-quotient width=1}
The error of a slope from two points, as a share of the true slope, against the step. Both axes are logarithmic. The program that draws this figure has computed each dot with the 16 digits of a usual computer.
:::

On the right the error falls with the step, ten times for each power of ten. This is the bend of the curve, the $s/2$ of the next term. On the left the error grows again. The two heights are nearly equal there, their difference has few good digits, and it is divided by a tiny number. At $s = 10^{-16}$ the computer cannot tell the two heights apart. It says that $\mathrm{e}^x$ is level.

The best step lies in the valley, near $10^{-8}$, and it gives about eight good digits out of sixteen. You cannot have more this way. The same valley waits in the laboratory. If you read a rate from two points of a noisy curve, points far apart miss the bend, and points close together show only the noise.

## How many digits are worth having? {#sec:apx-worth}

Compute the pH of ethanoic acid with 0.10 mol/L once more. A calculator shows 2.88286254. Which of these digits are true? Three things can make them wrong, and @fig:apx-three-errors puts them on one scale.

- *The data.* The $\mathrm{p}K_\mathrm{a}$ is given as 4.76. It could be 4.755 or 4.765. This changes $h$ by 0.6 percent.
- *The formula.* The short formula is 0.66 percent too high. The quadratic has no such error, but it leaves out the water, and it treats the ions as if they did not feel each other.
- *The arithmetic.* Ten digits, in a form where nothing cancels: less than 0.0000001 percent.

::: figure fig:apx-three-errors {fig=f1-12-three-errors width=1}
Three errors of $h$ for ethanoic acid with 0.10 mol/L, on a scale of powers of ten. The largest one decides how many digits you may write.
:::

The largest error rules. The pH is 2.88, and the other six digits on the display are only arithmetic. Look also at the first two: they have nearly the same size. The short formula loses no more than the rounded constant loses anyway. For this acid at this concentration the quadratic is hardly worth the ink.

This is the use of the whole chapter. Do not ask if a formula is exact. Ask how large its error is, and put it beside the error of your data. Then choose the simplest way that stays below.

::: check chk:digits-that-die
1. A flask full of gas has the mass 152.418 g, and the empty flask 152.231 g. Each reading may be wrong by 0.001 g. How well do you know the mass of the gas?
2. Compute $\sqrt{1.0002} - 1$ with six digits after the point. Then multiply and divide by $\sqrt{1.0002} + 1$ and compute it again.
3. For which acids is @eq:apx-bad-form harmless: for those with $K_\mathrm{a}$ far below $c$, or for those with $K_\mathrm{a}$ far above $c$?
4. A program computes a slope with the step $10^{-15}$, "to be as exact as possible". What would you tell its author?
5. Someone gives the pH of a vinegar as 2.4172. The concentration was known to 2 percent. Which digits do you believe?
:::
