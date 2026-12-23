---
title: Area from data
---

How much of each substance is in a mixture? One instrument that answers this is the gas chromatograph. A stream of gas carries the mixture through a long thin tube, the *column*. Some molecules stay longer at its wall than others, so the substances drift apart and leave the tube one after the other. A detector at the end gives a voltage as long as something comes out. What it draws is in @fig:are-chromatogram.

::: figure fig:are-chromatogram {fig=f1-05-chromatogram width=1}
Above: two substances on their way through the column. Substance A is faster and arrives first. Below: the signal of the detector. A gives a high narrow peak, and B a peak that is half as high and wider. The numbers are invented.
:::

Here is the question from the start of the chapter. Which peak stands for more substance?

At each moment the height of the signal says how fast the substance is coming out. So a strip, height times one second, stands for the amount that came out in this second. Everything that came out is the area. We assume here that the detector answers both substances alike. Real detectors often do not, and then each substance needs its own factor, measured with a sample of known amount.

No formula comes out of the detector. It gives a list of readings, and the area has to come from the list.

## Slanted tops {#sec:are-slanted-tops}

In @sec:strips each strip had a flat top, and we needed many strips. But between two readings a curve hardly ever goes level and then jumps. A straight line from one reading to the next is a better guess. The strip becomes a *trapezoid*, a figure with a slanted top, as in the middle of @fig:are-trapezoid.

::: figure fig:are-trapezoid {fig=f1-05-trapezoid width=1}
The area under $1/x$ from 1 to 3 is $\ln 3$, which is 1.099. Three tops for the strip give three numbers. The brown parts are what the strip has too much.
:::

The area of a trapezoid is its width times the mean of the two heights at its sides. Put several side by side, all $\Delta x$ wide, with the readings $f_0, f_1, \dots, f_n$. Each reading inside the row is a side of two strips and gives half of itself to each, so it counts once. The first and the last one count half:

$$ A \approx \Delta x\left(\frac{f_0}{2} + f_1 + f_2 + \dots + f_{n-1} + \frac{f_n}{2}\right). $$ {#eq:are-trapezoid}

You have used this rule already. The mean of the low sum and the high sum is the same thing, and 5250 J for the ice was the sum of 25 trapezoids.

If the readings do not have the same distance, take each strip with its own width. The rule stays as good as it was.

## How far off? {#sec:are-how-far-off}

We need a case where we know the answer. The gas of @ex:are-work gives 1718.3 J. With one trapezoid from 10 L to 20 L you get 1859.2 J, with two 1755.9 J, and with four 1727.9 J. The errors are 140.9, 37.6 and 9.6 J. Look at the last two. Twice as many strips, and a quarter of the error is left.

::: derivation der:are-trapezoid (Half the width, a quarter of the error)
1. In a thin strip a smooth curve looks like a straight line with a small bend, $c\,x^2$. The straight part gives no error, because the top of the trapezoid is a straight line as well. So look at $c\,x^2$ from 0 to $\Delta x$.
2. The two heights are 0 and $c\,\Delta x^2$. The trapezoid has the area $c\,\Delta x^3/2$.
3. The true area is $c\,\Delta x^3/3$, by @eq:are-power. So the strip has too much, by $c\,\Delta x^3/6$.
4. Make the strips half as wide. The error of one strip goes down to an eighth. But now there are twice as many strips, so all of them together keep $2 \times 1/8 = 1/4$ of the error (@fig:are-strip-error).

We can even say how large the error is. In this strip the slope grows from 0 to $2c\,\Delta x$. So the error $c\,\Delta x^3/6$ is $\Delta x^2/12$ times the growth of the slope. Add up all strips from $a$ to $b$. The growths add up to the whole change of the slope:
$$ \text{error} \approx \frac{\Delta x^2}{12}\,\bigl(f'(b) - f'(a)\bigr). $$ {#eq:are-rule-error}
Here $f'$ is the slope of the curve.
:::

::: figure fig:are-strip-error {fig=f1-05-strip-error width=1}
A strip under the bend $c\,x^2$. The red part is too much. With one strip it is 1/6 of the rectangle around the strip, and with two strips it is 1/24.
:::

Test it with the gas and two strips. The slope of $nRT/V$ is $-nRT/V^2$. In joules per litre and per litre, this is −24.79 at 10 L and −6.20 at 20 L. The slope grows by 18.59. Times $5^2/12$ this gives 38.7 J, and we found 37.6 J.

The formula says more. It has a sign. A curve that bends upward (@sec:slo-bend), like a hanging chain, gives a sum that is too large, because each slanted top lies above it. A curve that bends downward, one that bulges upward like the curve of the ice, gives a sum that is too small.

## Use the error against itself {#sec:are-simpson}

If you know how an error shrinks, you can take it away. This trick is worth more than the rule that comes out of it.

::: derivation der:are-simpson (From two bad sums to a good one)
1. Let $S$ be the sum with strips of the width $\Delta x$, and $\varepsilon$ (epsilon) its error. The true area is $A$, so $S = A + \varepsilon$.
2. Leave out every second reading. The strips are twice as wide, and the error is four times as large: $S' = A + 4\varepsilon$.
3. Subtract: $S' - S = 3\varepsilon$. So you can see the error, although you do not know $A$.
4. Take it away:
$$ A \approx S - \frac{S' - S}{3}. $$ {#eq:are-better}
5. Do it for two strips, with the readings $f_0$, $f_1$ and $f_2$. Then $S = \Delta x\,(f_0/2 + f_1 + f_2/2)$ and $S' = \Delta x\,(f_0 + f_2)$. Put together:
$$ A \approx \frac{\Delta x}{3}\,\bigl(f_0 + 4f_1 + f_2\bigr). $$ {#eq:are-simpson}
:::

This is [Simpson's rule]{.idx}. It is also the area under the parabola that goes through the three readings, as on the right of @fig:are-trapezoid. For the gas, the sums with one strip and with two give 1755.9 J minus a third of 103.3 J, and this is 1721.5 J. Three readings, and the error is 0.2 percent. Here are the numbers for all three kinds of tops. The true value is 1718.3 J.

| Strips | flat tops (low) | slanted tops | parabolas |
|---:|---:|---:|---:|
| 1 | 1239 J | 1859.2 J | |
| 2 | 1446 J | 1755.9 J | 1721.5 J |
| 4 | 1573 J | 1727.9 J | 1718.5 J |
| 10 | 1658 J | 1719.8 J | 1718.3 J |

@fig:are-error-of-the-rule has the errors on two logarithmic axes. On such axes a power is a straight line, and the steepness of the line is the power.

::: figure fig:are-error-of-the-rule {fig=f1-05-error-of-the-rule width=0.8}
The errors for the gas. Twice as many strips leave a half of the error with flat tops, a quarter with slanted tops, and about a sixteenth with parabolas.
:::

Should you always take parabolas? For a smooth formula, yes. For readings of an instrument, look first. Each reading has some scatter, and a parabola through three points follows the scatter as faithfully as the curve. Where the curve has a corner or a jump, no parabola fits. For most lists from a laboratory, slanted tops and enough readings are the right tool, and the scatter of the readings sets the limit.

::: pitfall pit:are-fence (One reading more than strips)
Five strips have six readings. If you add up all readings and multiply by the width, you have counted half a strip too much at each end. The rule @eq:are-trapezoid takes care of it with its two halves.
:::

## The area of a peak {#sec:are-peak}

::: definition def:are-peak-area (Peak area) {lean="none: a definition, with nothing to prove"}
The **peak area** is the area between the signal and the line that the signal would have without the substance. This line is the [baseline]{.idx}.
:::

::: example ex:are-peaks (Which peak has more?)
Peak A is read every 2 seconds, and peak B every 5 seconds. The baseline is at zero. @fig:are-height-and-area has the readings as dots.

| Reading | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| A (mV) | 0.0 | 1.1 | 13.5 | 60.7 | 100.0 | 60.7 | 13.5 | 1.1 | 0.0 |
| B (mV) | 0.0 | 0.6 | 6.8 | 30.3 | 50.0 | 30.3 | 6.8 | 0.6 | 0.0 |

The first reading and the last one are zero, so the halves do not matter. Add and multiply:
$$ A_\text{A} = \qty{2}{s} \times \qty{250.6}{mV} = \qty{501}{mV.s}, \qquad A_\text{B} = \qty{5}{s} \times \qty{125.4}{mV} = \qty{627}{mV.s}. $$
Peak B is half as high, and it has a quarter more area. If the detector answers both alike, there is more of substance B.
:::

::: figure fig:are-height-and-area {fig=f1-05-height-and-area width=1 interactive=peak-widths}
The two peaks with their readings. B is half as high as A. If it were twice as wide, the areas would be equal, but it is two and a half times as wide.
:::

What did you predict? Many people answer with the height, and the eye does the same. The height says only how fast the substance came out at the best moment. A substance that stays longer in the column spreads more, so later peaks are lower and wider even when the amount is the same.

Are nine readings enough? Here @eq:are-rule-error has a gift for you. A peak begins level and ends level. The slope is zero at both ends, so it has not changed on the whole way, and the error is close to nothing. The strips on the flanks have too much, the strips at the top have too little, and the two cancel. For a smooth peak you need no parabolas. It is enough to have some readings on it and to go down to the baseline on both sides.

## A peak from two numbers {#sec:are-gauss}

Peaks often have nearly the shape of a bell. The formula for it is the [Gaussian curve]{.idx},
$$ f = h\,\mathrm{e}^{-(t - t_0)^2/(2\sigma^2)}. $$ {#eq:are-gauss-curve}
Here $h$ is the height and $t_0$ the time of the top. The Greek letter $\sigma$, sigma, is a time as well, and it says how wide the bell is. The peaks A and B have $\sigma$ = 2 s and 5 s.

::: derivation der:are-gauss (The area under a bell)
1. Take $\sigma$ as the unit of time, and count from the top: $x = (t - t_0)/\sigma$. As in @eq:are-substitution, each step $\mathrm{d}t$ becomes $\sigma\,\mathrm{d}x$:
$$ A = h\,\sigma \int \mathrm{e}^{-x^2/2}\,\mathrm{d}x. $$
2. The integral goes over the whole bell. It has no unit, and it is the same number for every bell in the world. By @rem:are-no-formula no formula leads to it from two ends. But you know it already, since the readings of peak A are this bell times 100 mV. Their sum is 250.6 mV, so the number is about 2.506.
3. For the *whole* bell there is an exact value, $\sqrt{2\pi} = 2.5066$. A proof needs areas over a plane, and volume math3:N2 has it. So
$$ A = \sqrt{2\pi}\;h\,\sigma \approx \qty{2.507}{}\,h\,\sigma. $$ {#eq:are-gauss}
:::

::: lean der:are-gauss
**A computer checked this.** Lean checked the exact value $\sqrt{2\pi}\,h\,\sigma$ for each height, each place of the top and each $\sigma$ above zero. For this chapter it also checked @der:are-trapezoid for a parabola, and @der:are-simpson for each curve up to the third power. That the peak of an instrument has the form of a bell is not a part of the proof.
:::

On paper you do not see $\sigma$. You can measure the width at half the height, $w$. At this place $\mathrm{e}^{-x^2/2} = 1/2$, so $x^2 = 2\ln 2$ and $x = 1.177$ to each side. The width is $w = 2.355\,\sigma$, and with @eq:are-gauss
$$ A \approx \qty{1.064}{}\,h\,w. $$ {#eq:are-half-width}
You can check this with your eye. A triangle that has the same height and the same width at half height has the area $h\,w$. It is dashed in @fig:are-gauss-peak. The bell has 6 percent more, mostly on its shoulders, above half the height.

::: figure fig:are-gauss-peak {fig=f1-05-gauss-peak width=0.85}
A bell with its height $h$, its $\sigma$, and its width $w$ at half height. The dashed triangle has the area $h\,w$.
:::

For peak B, $w$ is 2.355 × 5 s = 11.8 s, and $1.064 \times \qty{50}{mV} \times \qty{11.8}{s}$ is 628 mV s. That is as good as the strips. But it is a statement about bells. Real peaks often lean and drag a tail behind them, and then only the strips count what is there.

## Where does the peak stand? {#sec:are-baseline}

The largest error in a peak area often has nothing to do with strips. Even with no substance the detector gives a small signal, and it drifts. In @fig:are-baseline it climbs from 10 mV to 14 mV while a peak comes out. Which line belongs under the peak?

::: figure fig:are-baseline {fig=f1-05-baseline width=1}
The same signal with three lines under it, and the area above each line in mV s. The green part is the substance, 501 mV s. The brown part is not substance.
:::

Down to zero the area is 741 mV s, which is 48 percent too much. Down to a level line at the first height it is 541 mV s, still 8 percent too much. The line from foot to foot gives 501 mV s. It assumes that the drift under the peak was a straight line, and nobody can see that. It is a choice, so write it down with the result.

The wrong part is a strip too. It is as wide as the peak and as high as the mistake, and it does not care how high the peak is. The 40 mV s of the middle picture are 8 percent of this peak. Under a peak that is ten times lower they are 80 percent. So take the most care where the peaks are small.

::: check chk:area-from-data
1. A small peak is read every 3 seconds: 0, 4, 10, 4, 0 mV. What is its area?
2. The curve of the ice bulges upward for most of its way. Is the sum of trapezoids too small or too large there?
3. A sum with ten trapezoids is wrong by 2 percent. About how much is left with 20, and with 40?
4. A peak is 80 mV high and 6.0 s wide at half height, and it looks like a bell. Estimate its area.
5. Somebody draws the baseline 1 mV too high under a peak that takes 30 s from foot to foot. How much area is lost? What part is this of a peak with 300 mV s?
:::

Every area so far had two ends. But when has a drug left the body, or the last nucleus decayed? Some curves come down to zero and never touch it.
