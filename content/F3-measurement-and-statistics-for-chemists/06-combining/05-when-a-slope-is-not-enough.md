---
title: When a slope is not enough
---

A medicine leaves the blood, and somebody has measured how fast: the rate constant is $k = 0.10 \pm 0.04$ per hour. After what time is half of it gone? With @eq:req-time the half-life is $t = \ln 2/k$, and that is 6.9 hours. (The numbers are made up.)

And the uncertainty? The formula is a quotient, so we carry the percent. $k$ has 40 percent, so $t$ has 40 percent: $6.9 \pm 2.8$ h, or from 4.2 to 9.7 h.

Now try it by steps, as in @sec:prp-one-step. With $k = 0.14$ per hour, the half-life is 5.0 h. With $k = 0.06$ per hour it is 11.6 h. So one way it is 2.0 hours, and the other way it is 4.6 hours. Which of these is the uncertainty?

## A curve that bends {#sec:prp-bend}

Neither. The number $6.9 \pm 2.8$ says that both sides are alike, and they are not. @fig:prp-one-over shows the reason. On the small piece near one point each smooth curve is a line. But a step of 40 percent is not a small piece, and over it the curve bends.

::: figure fig:prp-one-over {fig=f3-06-one-over width=0.9}
From a rate constant to a half-life. The step on the lower axis is equal on both sides. The range at the side is not. The dashed line is the slope at the middle, and it foretells the wrong range.
:::

All that you learned in the last section stood on step 1 of @der:prp-step: "close to one point". The sheet tells you by itself when this is no longer true. Move the input up, and then down. If both steps have about the same size, all is well. For the pH we had 0.24 one way and 0.23 the other. For the half-life we have 4.6 and 2.0.

A rule for the bench:

- If the two steps differ by less than a fifth, take half of the distance between the ends, and use it as the piece.
- If they differ by more, do not write one ±. Write both ends: *"the half-life is 6.9 h, between 5.0 and 11.6 h."*

With only one input that matters, this is all. The curve carries the ends, however much it bends. @fig:prp-curve-bends shows both cases together.

::: figure fig:prp-curve-bends {fig=f3-06-curve-bends width=0.95}
The same curve with a small step and with a large one. (a) The curve and its slope can hardly be told apart, and one ± is enough. (b) They part, and the range becomes one-sided.
:::

## A bottle with a date {#sec:prp-shelf-life}

What if several inputs matter and the formula bends? Here is a case from the store room, with numbers that we made up. A test solution loses its strength with time. At 25 °C it is good for $30 \pm 2$ days. Kept cold, it lasts longer. A reaction with the energy $E_\mathrm{a} = 80 \pm 10$ kJ/mol makes it weak, and the refrigerator has $5 \pm 2$ °C. Which date do you write on the bottle?

With the law from @sec:prp-arrhenius, the time grows by the factor by which the reaction slows down:
$$ t = \qty{30}{d} \cdot \exp\left[\frac{E_\mathrm{a}}{R}\left(\frac{1}{T} - \frac{1}{\qty{298.15}{K}}\right)\right]. $$ {#eq:prp-shelf-life}
At 5 °C the factor is 10.2, so $t = 305$ days. Now move each input both ways (@fig:prp-both-ends).

::: figure fig:prp-both-ends {fig=f3-06-both-ends width=0.95 interactive=both-ends}
Each input of the bottle, moved down and up by its uncertainty. The bars start at the best value, 305 days. The energy rules, and its bar is much longer on the right side than on the left.
:::

| We move | low end, days | high end, days |
| ----------------------- | ------- | ------- |
| 30 ± 2 days at 25 °C | 285 | 326 |
| $E_\mathrm{a} = 80 \pm 10$ kJ/mol | 229 | 408 |
| 5 ± 2 °C | 239 | 392 |
| **squares added, each side** | **202** | **442** |

For the last line we add the squares of all steps to the left, which gives 104 days, and of all steps to the right, which gives 136 days. It is a rough way, and we want to know how rough.

## Ask ten thousand bottles {#sec:prp-crowd}

You could test it if you had many bottles in many refrigerators. We have a computer. It makes up 10 000 bottles. For each one it draws three numbers from three bells: a time around 30 days, an energy around 80 kJ/mol and a temperature around 5 °C. It puts them into @eq:prp-shelf-life and writes down the answer. Then we look at all the answers together. This is a [Monte Carlo calculation]{.idx}, and @fig:prp-crowd-through shows it.

::: figure fig:prp-crowd-through {fig=f3-06-crowd-through width=1}
Ten thousand simulated bottles. (a) What goes in: three bells. (b) What comes out: a heap that leans to the left and has a long tail to the right. Two thirds of all bottles lie between the dashed lines.
:::

Put the answers in order and count. One sixth of the bottles last less than 206 days, and one sixth last more than 449 days. The one in the middle has 300 days. So two thirds of them lie between 206 and 449 days. Our rough way gave 202 and 442.

No slope was needed, no square and no rule. Each bottle went through the true formula, however much it bends. If two inputs share a cause, one draw serves for both, and that is all. The price is that you get numbers and no insight. The crowd does not tell you which input rules. The bars do.

And the date? If the bottle must be good, the middle does not help you, because half of the bottles are bad before that day. Somebody who writes 200 days on it is right in five of six cases. If this is not enough for the work, make the energy better known, or test the solution before you use it.

## Which way for which formula? {#sec:prp-which-way}

@fig:prp-which-method puts the chapter on one page.

::: figure fig:prp-which-method {fig=f3-06-which-method width=1}
Four questions, and the way that fits.
:::

Do not start with the crowd because it is always right. Start with the rules in your head. They tell you in half a minute that the volume decides and the mass does not. They also tell you if the number that comes out of the computer can be true.

::: check chk:when-a-slope-is-not-enough
1. You know $x = 10 \pm 5$. Find both ends of $1/x$. How would you write the result?
2. Paper strips show pH 5 ± 0.5. Between which concentrations of hydrogen ions are you?
3. Why does the heap in @fig:prp-crowd-through lean, although all three bells are the same on both sides?
4. A program with 10 000 members gives 300 days. A friend runs it again and gets 302. Who is right?
:::
