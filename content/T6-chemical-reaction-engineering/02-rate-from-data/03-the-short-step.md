---
title: How little is little?
---

The long run needs a law, for you must try one and see if it fits. The short step needs none. Let nearly nothing react, measure how little it was, and divide. You get the rate at this concentration, whatever the law may be.

It sounds like the best of all worlds. The price is in the word "little".

## A thin bed {#sec:rfd-thin-bed}

::: figure fig:rfd-thin-bed {fig=t6-02-thin-bed width=1}
A thin layer of grains in a tube, as a model and not to scale. The liquid loses a small part of its A on the way, so all grains meet nearly the same liquid.
:::

Put a thin layer of grains into a tube, and let the liquid run through fast. At the inlet it has $c_\mathrm{in}$, and at the outlet a little less. All grains then work at nearly one concentration, and the bed has nearly one rate.

::: definition def:rfd-differential-reactor (Differential reactor) {lean="none: a definition, with nothing to prove"}
A **differential reactor** is a tube or a bed in which so little reacts that the rate is nearly the same everywhere in it. One subtraction and one division then give this rate,
$$ r' = \frac{\dot V\,(c_\mathrm{in} - c_\mathrm{out})}{m}, $$
and it belongs to the mean concentration $\tfrac12(c_\mathrm{in} + c_\mathrm{out})$.
:::

Davis and Davis say that "little" is typically less than 5 percent [@davis2003, Section 3.5]. They also say that people often take the inlet concentration, though the mean would be better. We shall see how much better.

To get a whole curve of rates you change the *inlet*. Mix A with its product B, so that the liquid at the inlet looks as if 40 percent had reacted already. The bed then gives the rate at 40 percent. With six such mixtures you have six rates, from the start to nearly the end. You also see if B slows the reaction down.

## A difference eats digits {#sec:rfd-error}

In @fig:rfd-difference-eats-digits the two readings are 1.00 and 0.90, each with an error of 0.01. The difference is 0.10. Its error is not 0.01 but $\sqrt2 \times 0.01 = 0.014$, because both readings bring their own.

::: derivation der:rfd-error-of-a-difference (The error of a rate from two readings) {lean="none: a rule of independent errors with a numerical estimate"}
*Set-up.* Two readings $c_0$ and $c$ have the same error $\sigma$, and the errors have nothing to do with each other. We write $\sigma = a\,c_0$, so $a$ is the error as a share of the first concentration. A probe whose noise does not depend on the reading behaves like this. The time and the flow are known much better.

*Idea.* The rate is the difference divided by something that is well known. So the share of the error is that of the difference.

*Steps.*

1. The error of $c_0 - c$ is $\sqrt{\sigma^2 + \sigma^2} = \sqrt2\,a\,c_0$.
2. The difference itself is $c_0X$, where $X$ is the conversion.
3. Divide the two:
$$ \frac{\Delta r}{r} = \frac{\sqrt2\,a}{X}. $$ {#eq:rfd-error-of-a-difference}

*Check.* For $X = 1$ all of A is gone, and the error of the rate is about that of a reading. For $X \to 0$ the error grows without a limit, because you divide a noise by nothing.
:::

::: example ex:rfd-ten-percent (Fourteen percent)
Each reading has an error of 1 percent of $c_0$. How well do you know the rate after 10 percent of conversion, and after 50?

*Ten percent.* $\sqrt2 \times 0.01/0.10 = 0.14$. So the rate is known to 14 percent.

*Fifty percent.* $\sqrt2 \times 0.01/0.50 = 0.028$, so about 3 percent.

*Look back.* This is the answer to the question under "Predict". Two good readings gave a poor rate. Also note what we assumed: the *same* error in mol/L at both ends. For an instrument with 1 percent of whatever it reads, the numbers change a little, and the lesson stays.
:::

## Too little and too much {#sec:rfd-too-much}

Then why not take a larger step? Because now the rate is no longer the same from inlet to outlet. The chord between two points of a curve is a *mean* slope. You must say to which concentration you give it.

::: example ex:rfd-mean-rate (The first rate and the mean rate)
A first-order reaction runs until 10 percent of A has reacted. How far is the initial rate above the mean rate of this step?

*The mean rate* is $c_0X/t$ with $t = -\ln(1 - X)/k = 0.1054/k$. So it is $0.10\,kc_0/0.1054 = 0.949\,kc_0$.

*The initial rate* is $kc_0$. It is higher by the factor $1/0.949 = 1.054$, so by 5 percent.

*Look back.* This is half of the conversion, as @eq:rat-chord says for a small step. And if you give the mean rate to the *mean* concentration? That is $0.95\,c_0$, and there the true rate is $0.950\,kc_0$. The error falls from 5 percent to a tenth of a percent.
:::

::: figure fig:rfd-error-against-step {fig=t6-02-error-against-step width=1}
The two errors of a short step for a second-order reaction, with 1 percent of error in each reading. The noise falls with the step, and the bend grows. Below the grey line both together are smaller than 8 percent.
:::

The mean concentration is a gift. It costs one more line of computing, and it makes the error of the bend much smaller. These are the errors for the two orders. In each case the first number gives the rate to the inlet, and the second gives it to the mean.

| $X$ | Noise, % | Order 1, inlet, % | Order 1, mean, % | Order 2, inlet, % | Order 2, mean, % |
| --- | --- | --- | --- | --- | --- |
| 0.05 | 28 | 2.5 | 0.0 | 5 | 0.1 |
| 0.10 | 14 | 5.1 | 0.1 | 10 | 0.3 |
| 0.20 | 7 | 10 | 0.4 | 20 | 1.2 |
| 0.30 | 5 | 16 | 1.1 | 30 | 3.1 |
| 0.50 | 3 | 28 | 3.8 | 50 | 11 |

Read the line for 0.20. With the inlet you are wrong by 10 or 20 percent, and always in the same direction. With the mean the noise of 7 percent is far larger than the bend. So go on to 0.30!

::: figure fig:rfd-how-little {fig=t6-02-how-little width=1 interactive=rfd-how-little}
Slide the step, and choose the order and the error of a reading. The two bars are the noise and the bend. Look for the step at which both together are smallest. The two are joined like independent errors, by their squares.
:::

With readings of 1 percent the best step is about 0.3 for order two and 0.4 for order one, when the rate is given to the mean. It leaves an error of 4 to 6 percent. When the rate is given to the inlet, the best step is near 0.12 and 0.16, and the error is 12 to 17 percent.

So "less than 5 percent" is a rule for people with a sharp instrument. With 0.1 percent of error in a reading it is a good one. With 1 percent it drowns the rate in noise.

## Measure what is new {#sec:rfd-measure-what-is-new}

There is a better way out, and it costs nothing. Do not measure how much of A is *left*. Measure how much of B is *there*.

At the start there is no B at all. After a small step there is 0.050 mol/L of it, and an instrument with 1 percent of what it reads knows it to 0.0005. There is no difference of two large numbers any more. The rate is then as good as the reading, at any small step.

This works when B can be seen by itself, and when it was not in the liquid at the start. It fails when A also turns into something else, and nobody looks for it. Then the rate of B is right, and it is not the rate at which A disappears. If you can, measure both and compare. What is missing in the sum is a message.
