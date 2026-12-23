---
title: Which term may go?
---

Two people compute the pH of ethanoic acid with 0.10 mol/L. They have the same equation, from @sec:pro-by-hand. With $c$ for the acid that was put in and $h$ for the oxonium, both as pure numbers of mol/L, it is
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
$$ h^2 + K_\mathrm{a}h = K_\mathrm{a}c, \qquad K_\mathrm{a} = \qty{1.74}{}\times10^{-5}. $$ {#eq:apx-quadratic}

The first one says: "$h$ is small. So $K_\mathrm{a}h$ is tiny, and I drop it." What is left is $h^2 = K_\mathrm{a}c$, and $h = 0.00132$.

The second one says: "$h$ is small. So $h^2$ is tiny, and I drop it." What is left is $K_\mathrm{a}h = K_\mathrm{a}c$, and $h = c = 0.10$.

The first answer is right within one percent. The second is 76 times too large. But both gave the same reason! And it was true both times: 0.0000017 is a tiny number, and so is 0.000000023. "It is small" cannot be the reason.

## Small beside what? {#sec:apx-compare}

Put the true value $h = 0.00131$ into the three terms and look at them side by side:

| Term | Value | Part of the right side |
| --- | --- | --- |
| $h^2$ | $1.715\times10^{-6}$ | 98.7 percent |
| $K_\mathrm{a}h$ | $0.023\times10^{-6}$ | 1.3 percent |
| $K_\mathrm{a}c$ | $1.738\times10^{-6}$ | 100 percent |

The last column shows the reason. A term may go when it is small beside *the other terms of the same sum*. Its own size says nothing. All three terms here are millionths, and two of them must still be kept.

This also tells you what may never go. A factor in a product has no neighbour to hide behind. In $K_\mathrm{a}c$ the constant is far smaller than $c$. If you put zero for it, the whole right side is zero, and the acid is gone. So look for plus and minus signs. Only there something can be dropped.

Is it always the middle term? Divide it by the right side, and $K_\mathrm{a}$ cancels:
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
$$ \frac{K_\mathrm{a}h}{K_\mathrm{a}c} = \frac{h}{c} = f. $$ {#eq:apx-share}
This $f$ is the share of the acid that has split. So the part of the term that you drop is a thing that you can see in the glass. @fig:apx-three-terms shows it at three concentrations. In the most dilute one nearly all the acid has split. There the *first* term is the small one, and the second person would have been right.

::: figure fig:apx-three-terms {fig=f1-12-three-terms width=1}
The two sides of @eq:apx-quadratic for ethanoic acid. The right side is drawn with the same length each time. The left side is made of $h^2$ and $K_\mathrm{a}h$, and which one is small depends on the concentration.
:::

## Half of what you dropped {#sec:apx-half}

The short formula drops the share $f$ of one side. How wrong does this make $h$?

::: derivation der:apx-weak-acid (The error of the short formula)
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
Write @eq:apx-quadratic as $h^2 = K_\mathrm{a}(c - h)$. With $h = fc$ the bracket is $c\,(1 - f)$. So the true value is
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
$$ h = \sqrt{K_\mathrm{a}c\,(1 - f)} = \sqrt{K_\mathrm{a}c}\;\sqrt{1 - f}. $$
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
The short formula is $s = \sqrt{K_\mathrm{a}c}$. It leaves the second root out. Since this root is less than 1, $s$ is always too high, and
<!-- chb:allow U003 pure numbers, shares and mol/L, and not the quantities with these letters elsewhere -->
$$ \frac{s}{h} = \frac{1}{\sqrt{1 - f}} \approx 1 + \frac{f}{2}. $$ {#eq:apx-half}
The last step is the tangent at $f = 0$.
:::

You drop 4 percent, and the answer is wrong by 2 percent. The half comes from the root: $h$ stands in the equation as a square, and a square changes by twice the percentage. In @der:pro-short-formula you saw a bound for the same error. There $\varepsilon$ was computed from $K_\mathrm{a}$ and $c$. Here the share $f$ takes its place, and you can guess it from the look of the solution.

::: example ex:apx-acid (Ethanoic acid from strong to thin)
The quadratic gives $h$ and the share $f$, and @eq:apx-half gives the error.

| $c$, mol/L | Split, percent | Short formula too high by | Half of the share |
| --- | --- | --- | --- |
| 1 | 0.42 | 0.21 percent | 0.21 |
| 0.1 | 1.3 | 0.66 percent | 0.65 |
| 0.01 | 4.1 | 2.1 percent | 2.0 |
| 0.001 | 12 | 6.8 percent | 6.2 |
| 0.0001 | 34 | 23 percent | 17 |

The estimate $f/2$ is good as long as $f$ itself is small. In the last row it fails like every tangent far from its point, and it is too low, because the curve bends up.
:::

Here is the answer to the vote at the start of the chapter. The short formula is better in the *concentrated* glass, with 1 mol/L. In the dilute one it is wrong by a quarter. The feeling "there everything is small" looks at $h$, which is small indeed. But $c$ got smaller too, and faster than $h$. What counts is $h$ beside $c$. @fig:apx-acid-bars shows this for five glasses, and @fig:apx-short-too-high shows the error for every share.

::: figure fig:apx-acid-bars {fig=f1-12-acid-bars width=0.95}
Ethanoic acid at five concentrations. The red-brown part of each bar is split. The bars have the same length, although each solution has ten times less acid than the one above it.
:::

::: figure fig:apx-short-too-high {fig=f1-12-short-too-high width=0.85}
How much too high the short formula is, against the share that has split. The dots are the five glasses of @fig:apx-acid-bars. The dashed line is the tangent, $f/2$.
:::

## Drop, solve, test {#sec:apx-test}

You do not know $f$ before you have solved the equation. So do it in this order. Drop the term. Solve the easy equation. Then use the answer to compute the term that you dropped, and look if it was small. @fig:apx-test-after shows the way, with the way back.

::: figure fig:apx-test-after {fig=f1-12-test-after width=1}
Four steps. The test uses the answer of the easy equation, so it costs one division.
:::

Can you trust the test? After all, it uses the wrong answer to judge itself. For 0.10 mol/L the easy equation gives $s/c = 0.0132$. The true share is 0.0131. The short value is always too high, so the share that the test sees is too high as well. If the test passes, the truth passes too. When you design a test of your own, look for this: it should err on the strict side.

::: example ex:apx-rule (Where the rule of 5 percent comes from)
Many books say: "The short formula is good if less than 5 percent is split." What does this mean for $c$ and for the pH?

<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
From $h^2 = K_\mathrm{a}(c - h)$ and $h = fc$ comes $f^2c^2 = K_\mathrm{a}c\,(1 - f)$, and so
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
$$ \frac{c}{K_\mathrm{a}} = \frac{1 - f}{f^2}. $$ {#eq:apx-rule}
For $f = 0.05$ this is $0.95/0.0025 = 380$. The acid must have at least 380 times the concentration $K_\mathrm{a}$. The error of $h$ is then $1/\sqrt{0.95} - 1 = 2.6$ percent. By @ex:apx-percent, 2.3 percent in $h$ are 0.01 in the pH, so the pH is wrong by 0.011.

So the rule keeps you within a hundredth of the pH. No meter in a school sees that. If you want $h$ itself to 1 percent, then $f$ must be below 2 percent, and $c$ above 2450 times $K_\mathrm{a}$.
:::

The same three steps work outside of acids. In @sec:far-shortcut you dropped $\alpha^2$ beside 1 for the brown gas. There the shortcut is too high by the factor $1/\sqrt{1 - \alpha^2}$. The dropped part is $\alpha^2$, and the error is about half of it. At 1 bar $\alpha = 0.19$, so the dropped part is 3.6 percent and the error 1.8. At 0.1 bar $\alpha = 0.52$. The dropped part is 27 percent, and the error is 17.

## Put the answer back in {#sec:apx-back-in}

The test for 0.0010 mol/L gives $s/c = 0.13$. That is too much. Must you go to the quadratic now? Not yet. You have dropped $h$ in $c - h$ because you did not know it. Now you know it, not exactly, but to 7 percent. So do not drop it. Put in what you have:
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
$$ x_\text{new} = \sqrt{K_\mathrm{a}\,(c - x_\text{old})}. $$ {#eq:apx-steps}

::: example ex:apx-iterate (Two steps instead of a quadratic)
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
Take $c = 0.0010$ and $K_\mathrm{a} = 10^{-4.76} = 1.7378\times10^{-5}$, with more digits so that no rounding gets in the way. The short formula gives $x_0 = 1.318\times10^{-4}$. Then
$$ x_1 = \sqrt{\qty{1.7378}{}\times10^{-5}\,(\qty{0.0010}{} - \qty{0.0001318}{})} = \qty{1.228}{}\times10^{-4}. $$
Once more with this value: $x_2 = 1.2346\times10^{-4}$, and then $x_3 = 1.2342\times10^{-4}$. The quadratic gives 1.2342 as well. The first step already had an error of only half a percent.
:::

The values come from both sides: too high, too low, a little too high, as in @fig:apx-from-both-sides. This is the pattern of @sec:apx-between, and it is useful for the same reason. Two steps that follow each other hold the answer between them.

::: figure fig:apx-from-both-sides {fig=f1-12-from-both-sides width=1}
The steps of @eq:apx-steps for three solutions of ethanoic acid. The height is $x$ divided by the true value $h$, so the answer is the line at 1. The more acid has split, the more steps you need.
:::

Why do they jump, and how fast do they close in?

::: derivation der:apx-steps (How an error goes through one step)
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
Let the old value be a little wrong: $x_\text{old} = h\,(1 + e)$ with a small $e$. Put it into @eq:apx-steps and use $K_\mathrm{a}(c - h) = h^2$:
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
$$ x_\text{new} = \sqrt{K_\mathrm{a}(c - h) - K_\mathrm{a}he} = h\,\sqrt{1 - \frac{K_\mathrm{a}}{h}\,e} \approx h\left(1 - \frac{K_\mathrm{a}}{2h}\,e\right). $$
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
From $h^2 = K_\mathrm{a}(c - h)$ comes $K_\mathrm{a}/h = h/(c - h) = f/(1 - f)$. So each step multiplies the error by
$$ -\frac{f}{2\,(1 - f)}. $$ {#eq:apx-factor}
:::

::: lean der:apx-steps
<!-- chb:allow U003 pure numbers, and not the quantities with these letters elsewhere -->
**A computer checked this.** Lean checked that the number in @eq:apx-factor is the slope of one step at the true value. It checked that a value that is too high gives one that is too low, and the other way round. When less than half of the acid has split, the steps come to the true value from every start between 0 and $c$. For @der:apx-weak-acid it checked that $s/h$ is always more than $1 + f/2$, and that it is less than $1 + f$ as long as not more than 60 percent has split. The equation $h^2 = K_\mathrm{a}(c - h)$ went in as it is. It leaves out the few oxonium ions that water makes by itself.
:::

The minus sign is the jump to the other side. The size tells how fast it goes. With 12 percent split the factor is −0.070: an error of 6.8 percent becomes 0.5, and then 0.03. With 34 percent split it is −0.26, and each step still removes three quarters of the error.

But the factor grows with $f$, and at $f = 2/3$ it is −1. There the values jump back and forth and never settle. Beyond this share they run away. Then the other person of the first page has the better start: drop $h^2$, begin with $h = c$, and repair *that*.

::: example ex:apx-hf (When the steps are too slow)
<!-- chb:allow U003 pure numbers of mol/L and shares, and not the quantities with these letters elsewhere -->
Hydrofluoric acid has $\mathrm{p}K_\mathrm{a} = 3.16$ [@iupac2026], so $K_\mathrm{a} = 6.92\times10^{-4}$. Take 0.0010 mol/L. The short formula gives $h = 8.3\times10^{-4}$. The test says $s/c = 0.83$, and it fails. The quadratic gives $5.5\times10^{-4}$, so 55 percent has split. The pH is 3.26, and the short formula says 3.08.

Would the steps help? The factor is $-0.555/(2 \times 0.445) = -0.62$. The errors are 50, −39, 22, −15 and 9 percent, and after nine steps there is still nearly one percent. In this time you have solved the quadratic three times. A method that works is not always the method to take.
:::

@fig:apx-loop shows the steps as a loop. You can use this loop far beyond acids. Whenever you can write an equation as "$x$ = something that depends only a little on $x$", guess, put in, and compare. Chapter 13 goes on from here and gives the method to a computer.

::: figure fig:apx-loop {fig=f1-12-loop-of-steps width=0.95}
The loop. It ends when two values in a row agree in the digits that you need.
:::

## A map of the short formula {#sec:apx-map}

Take all weak acids and all concentrations at once. @fig:apx-where-it-holds has the $\mathrm{p}K_\mathrm{a}$ on one axis and the concentration on the other. Each point is a solution, and the colour says how wrong the short formula is there.

::: figure fig:apx-where-it-holds {fig=f1-12-where-it-holds width=1 interactive=short-formula-map}
Where the short formula is right within 1 and within 5 percent of $h$, computed against the full equation @eq:pro-cubic with the water. The dots are ethanoic acid (4.76), hydrofluoric acid (3.16) and the ammonium ion (9.25), each with 0.001 mol/L [@iupac2026].
:::

The good land has two borders. On the left the acid is too strong for its concentration, and too much of it splits. This border is @eq:apx-rule. It climbs by one power of ten in $c$ for each step in the $\mathrm{p}K_\mathrm{a}$, because only $c/K_\mathrm{a}$ counts.

At the lower right the acid is so weak and so dilute that the water brings its own oxonium. We dropped a term there without a word, the hydroxide. With it, @eq:pro-cubic gives for a weak and thin acid $h^2 \approx K_\mathrm{a}c + K_\mathrm{w}$. So the share that was dropped is about $K_\mathrm{w}/(K_\mathrm{a}c)$, and the error is again half of it. This time the short formula is too *low*. For the ammonium ion with 0.0001 mol/L it is wrong by 8 percent, although only 0.2 percent of the acid has split.

So one test is not enough here. An equation can have more than one term that somebody dropped, sometimes long ago and in another book. Ask for each one: beside what is it small?

::: check chk:which-term-may-go
1. In $x^2 + 0.001x = 4$, which term may go? And in $x^2 + 1000x = 4$, for the positive solution?
2. An acid is 6 percent split. By how many percent is the short formula wrong in $h$, and by how much in the pH?
3. Your short formula gives $s/c = 0.02$. May you be sure that the true share is not larger?
4. Someone says: "$K_\mathrm{a}$ is only 0.0000174, so I can set it to zero." What happens to the pH then?
5. The steps of @eq:apx-steps give 0.0312, 0.0297 and 0.0299. What do you know about the answer?
:::

You solved the quadratic to see how good the short formula is. But the solution of the quadratic has a trap of its own. It is exact on paper, and a calculator can still get it completely wrong.
