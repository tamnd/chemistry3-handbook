---
title: Summary
---

It is two in the afternoon, and the column has filled for six hours. It holds 61 percent of the most that it will reach after this wash. The third answer was right: more than half, and by a good deal. One half-life of technetium brings only half of what a *steady* supply would give in the end, but the top after a wash is lower than that, because the molybdenum fades as well. To find the number we needed a rule for the slope and a way from the rule to the curve. @fig:req-chapter-map has this way on one page.

::: figure fig:req-chapter-map {fig=f1-07-chapter-map width=1}
The chapter on one page. In the middle is the one idea, a rule for the slope and the curve that follows it. Around it is what comes out of it.
:::

- *The rule.* A rate equation gives a slope at every point. Its solution is a curve, and you test it by putting it back.
- *The resting value.* Set the slope to zero before you solve anything. Then you know where the curve goes.
- *First order.* Separate, add up, put in the start. In equal times equal shares go, so the half-life is always the same.
- *Measure from the rest.* When something comes in steadily, or when a reaction also runs back, the distance from the resting value falls as an exponential.
- *Loss here, gain there.* In a chain each rate appears twice, once with a minus and once with a plus.
- *The top of the middle substance.* There it gets as much as it loses. The first substance is not used up yet.
- *The last substance waits for both steps.* The slow one has the larger share of the wait, wherever it stands.
- *What a curve hides.* The curve of C, or an activity in relative numbers, is the same when the two constants change places. The order needs another experiment.

## The formulas and their limits

| Formula | Number | It holds when |
| -------------------------------- | ------------ | -------------------------- |
| $c = c_0\,\mathrm{e}^{-kt}$ | @eq:req-exp | first order, and $k$ stays the same: fixed temperature, no way back |
| $1/c - 1/c_0 = k_\mathrm{II}\,t$ | @eq:req-second | second order in one substance, with the rate $k_\mathrm{II}c^2$ |
| $y = y_\infty + (y_0 - y_\infty)\,\mathrm{e}^{-bt}$ | @eq:req-approach | the slope is $a - b\,y$, with $a$ and $b$ fixed and $b$ above zero |
| $c_\infty = c_\mathrm{in}/(1 + k\tau)$ | @eq:req-tank-rest | a stirred tank, steady flow, first order, after a long time |
| $[\mathrm{B}] = [\mathrm{A}]_0\,\frac{k_1}{k_2 - k_1}\left(\mathrm{e}^{-k_1t} - \mathrm{e}^{-k_2t}\right)$ | @eq:req-chain | A → B → C, both first order, only A at the start, $k_1 \neq k_2$ |
| $t_\mathrm{max} = \ln(k_2/k_1)/(k_2 - k_1)$ | @eq:req-tmax | the same |
| $[\mathrm{B}] = [\mathrm{A}]_0\,kt\,\mathrm{e}^{-kt}$ | @eq:req-equal | the same chain with $k_1 = k_2 = k$ |
| mean time to C $= 1/k_1 + 1/k_2$ | @eq:req-mean-time | the same chain, no way back |
| $[\mathrm{B}] \approx (k_1/k_2)\,[\mathrm{A}]$ | @eq:req-steady | $k_2$ much larger than $k_1$, and some time after the start |

All of them speak of many molecules. For 64 slips of paper the curve is only the middle of what can happen. The last line is the only approximation in the table. The others are exact, as long as the rules for the slope are true, and only a measurement can tell you that.

## Symbols

| Symbol | Meaning | Unit | Where |
| ------------ | ------------------------------------ | ------------ | ------------------ |
| $k$, $k_1$, $k_2$ | rate constants of first order | 1/s, 1/min, 1/h | @sec:first-order, @sec:two-steps-in-a-row |
| $k_\mathrm{II}$ | rate constant of second order | L/(mol s) | @sec:other-single-equations |
| $k_\mathrm{f}$, $k_\mathrm{r}$ | constants of the way there and of the way back | 1/min | @sec:other-single-equations |
| $c_\infty$, $y_\infty$ | resting value | that of $c$ or $y$ | @sec:other-single-equations |
| $\tau$ | mean time that the liquid stays in a tank | min | @sec:other-single-equations |
| $t_\mathrm{max}$ | time of the top of B | min, h | @sec:two-steps-in-a-row |
| $r$ | ratio $k_2/k_1$ | none | @sec:the-limits |
| $s$ | misfit, the typical distance between readings and curve | that of the readings | @sec:meet-the-data |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. What is the solution of an equation such as $\mathrm{d}c/\mathrm{d}t = -k\,c$, a number or a curve? How do you test it? (@sec:a-rule-for-the-slope)
2. Which one change turns $\mathrm{d}c/c = -k\,\mathrm{d}t$ into a formula with a logarithm, and where does $c_0$ come in? (@sec:first-order)
3. A tank gets a steady supply and loses a fixed share per minute. How do you find its resting value without solving? (@sec:other-single-equations)
4. Why is there still some A when B has its top? (@sec:two-steps-in-a-row)
5. The slow step is the last one. Which of A, B and C piles up? Does C come later than with the slow step first? (@sec:the-limits)
6. A fit gives you two half-lives. What can it not tell you about them? (@sec:meet-the-data)
