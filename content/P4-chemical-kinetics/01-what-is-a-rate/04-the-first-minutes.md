---
title: The first minutes
---

Why does everybody want the slope at the *start*?

Think of what is in the flask. After an hour there are what is left of A, what is left of B, the products, perhaps something in between, and the flask may be warmer than before. A rate at this moment answers a question with five unknowns. At the start there is only what you weighed in. Nothing has been made, so nothing can go back, and no product can help or hinder. You know each concentration because you made it.

::: figure fig:rat-why-the-start {fig=p4-01-why-the-start width=1}
What is in the flask at the start and later. At the start you know all of it.
:::

::: definition def:rat-initial-rate (Initial rate) {lean="none: a definition, with nothing to prove"}
The **initial rate** $r_0$ is the rate of reaction at the moment $t = 0$, when each concentration still has the value that it got by mixing.
:::

With initial rates you can ask clean questions. What happens to the rate with twice as much A and all else the same? P2 did this with the iodine clock, and Chapter 2 does it in earnest. But first you need the number, and here is the difficulty: at $t = 0$ there are no points on the left. The slope belongs to the middle of two points, and the start is not in the middle of anything.

## A chord is always too low {#sec:rat-chord}

The simplest way: wait until a small part has reacted, and divide the change by the time. This is the slope of a [chord]{.idx}, a line from the first point to a later one. If the reaction gets slower, the chord is too flat. How much?

::: derivation der:rat-chord-too-low (How much too low a chord is) {lean="none: an integral and a series"}
Let $X$ be the part of A that has reacted at the time $t$.

*Order one.* Then $1 - X = e^{-kt}$, so $kt = -\ln(1 - X)$. The chord has the slope $X c_0/t$, and the true rate at the start is $kc_0$. Their quotient is
$$ \frac{\text{chord}}{r_0} = \frac{X}{kt} = \frac{X}{-\ln(1 - X)} \approx 1 - \frac{X}{2}. $$ {#eq:rat-chord}
The last step uses $-\ln(1-X) = X + \tfrac{1}{2}X^2 + \dots$

*Order two.* Then $1/c = 1/c_0 + kt$ (P2, Chapter 6), so $kc_0t = X/(1-X)$, and the quotient is $Xc_0/t$ divided by $kc_0^2$. This is exactly $1 - X$.
:::

So a chord over the first 10 percent is too low by 5 percent for order one, and by 10 percent for order two. This error has nothing to do with your care. It comes from the method, it always has the same sign, and no repeat will show it.

::: figure fig:rat-chord-is-low {fig=p4-01-chord-is-low width=0.8}
How much the chord from the start is too low, against the part that has reacted. The higher the order, the larger the error.
:::

Then take a smaller part, one percent? Now the jumps have their revenge. One percent of the reaction is one percent of the signal, and with readings of half a percent the difference of two has an uncertainty of 0.7. You lose more than you win. It is the same bargain as before, near and noisy or far and wrong.

## Three better ways {#sec:rat-better-ways}

**Give the chord to the middle.** We saw that a slope belongs to the middle of its points. So do not say "this is the rate at $c_0$". Say "this is the rate at the mean concentration of my two points". For a chord to 10 percent, that is at 95 percent of $c_0$. With this small change the error of 5 percent falls to 0.1 percent for order one, and the error of 10 percent to 0.3 for order two. It costs nothing.

**Use the whole curve.** Fit a smooth curve to many points and take its slope at zero. If you know the law, use the law.

**Follow what appears.** At the start, the product has a signal of zero. A change from 0 to 1 is easy to see, and a change from 100 to 99 is hard. When you can choose, watch the product.

::: figure fig:rat-tangent-chord-and-curve {fig=p4-01-tangent-chord-and-curve width=1}
Three ways to the slope at the start, on one computed decay: the chord from the first point, the chord moved to its middle, and the tangent of the whole curve.
:::

::: figure fig:rat-start-by-hand {fig=p4-01-start-by-hand width=1 interactive=start-by-hand}
Lay the chord yourself. Move its end along the curve, and compare its slope with the true slope at the start and with the true slope in the middle.
:::

::: example ex:rat-start-of-run-26 (The start of run 26)
The first point of run 26 is at 3 minutes. By then 72.9 of the 331.3 mmHg of $\ce{N2O5}$ had reacted. What is the rate at the start?

*Chord.* $72.9/3 = 24.3$ mmHg/min.

*Correct for the bend.* The part is $X = 72.9/331.3 = 0.220$. By @eq:rat-chord, a chord over 22 percent is $0.220/0.2485 = 0.8854$ of the true start. So $r_0 = 24.3/0.8854 = 27.4$ mmHg/min.

*The whole curve.* The line through all 16 points has $k = 0.0900$ per minute, so $r_0 = 0.0900 \times 331.3 = 29.8$ mmHg/min.

The bare chord is too low by 18 percent. The bend explains the larger part of this, and 8 percent stay. Why?
:::

## The clock and the flask do not start together {#sec:rat-blind-start}

Follow the line of run 26 back to the left. At time zero it does not reach 331.3 mmHg. It reaches 335, with an uncertainty of 2. Or say it in time: it passes 331.3 mmHg at 0.13 min, eight seconds after the clock was started. It looks as if the reaction began a little late.

With an uncertainty of 2 in 335 it may be chance. But the authors warn us themselves (page 56). They started the clock when the cold bulb went into the warm bath, and a bulb needs some time to get warm. A part of the gas had also reacted before that, while the bulb was closed. The cold bulb makes the line reach too high at time zero, as here. The gas that reacted before does the opposite. So they say that only the *differences* of their times have a meaning, and they take each constant from two readings.

Your cup has the same trouble, and far worse. Look at what the program knows and the scale does not.

| Second | Gas made, g | Loss on the scale, g | Still in the water, g | Lies in the cup, g more than air |
| --- | --- | --- | --- | --- |
| 10 | 0.149 | 0.054 | 0.074 | 0.022 |
| 20 | 0.265 | 0.100 | 0.130 | 0.036 |
| 30 | 0.352 | 0.143 | 0.166 | 0.045 |

(The three places add up to 0.001 or 0.002 g more than was made. That is water that went into the air, and the scale sees it too.)

At second 30 the scale has seen less than half of the gas. At second zero it is worse: 16.7 mg/s are made, and the scale falls by 5.5 mg/s. An initial rate from this film would be too small by a factor of three, and no fit can save it, because the film is right. It answers another question.

::: figure fig:rat-blind-first-minute {fig=p4-01-blind-first-minute width=1}
Where the gas of the tablet is. The upper line is all that was made. The scale sees only the lowest part. The rest is dissolved, or it lies in the cup above the water. Computed with the invented model of this chapter.
:::

::: example ex:rat-gas-that-stays (How much gas can hide in the water?)
How much carbon dioxide can 100 mL of water hold at 25 °C, when pure gas of 1 bar lies on it?

A table gives the Gibbs energies of formation: $-394.36$ kJ/mol for the gas and $-385.98$ for the dissolved one [@wagman1968]. The gas must climb 8.38 kJ/mol to go into the water. At 25 °C, $RT$ is 2.479 kJ/mol, so the climb is 3.38 times as large as $RT$, and the constant of the balance is
$$ e^{-\qty{3.38}{}} = \qty{0.034}{}. $$
That is \qty{0.034}{mol/L} at 1 bar. In 100 mL it is 3.4 mmol, or \qty{0.15}{g}.

A tablet that makes 0.50 g in all can hide almost a third of it. And for a short time the water holds even more than this, because a gas that comes out of a liquid must first make bubbles.
:::

So a rate at the start needs two things: a method for the slope, and an instrument that is awake. The first we have. The second is the last question of this chapter.

::: check chk:the-first-minutes
1. A chord over the first 6 percent of a reaction of order one: about how much too low is it?
2. You give the same chord to the concentration $0.97\,c_0$. What have you gained?
3. Why does an initial rate say nothing about what the product does to the reaction? Is this good or bad?
4. Read the initial rate from the curve in @fig:rat-check-initial-rate. Then say which part had reacted at the end of your line.
:::

::: figure fig:rat-check-initial-rate {fig=p4-01-check-initial-rate width=0.8}
For the check question 4. The concentration of a substance against time.
:::
