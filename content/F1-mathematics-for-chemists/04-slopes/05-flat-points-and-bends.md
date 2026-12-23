---
title: Flat points and bends
---

A small lake lies in the wind of November. The air takes heat from the top of the water. The top gets colder, and colder water is denser, so it sinks. Warmer water comes up and is cooled in its turn. In this way the whole lake gets colder, down to the ground. Then one night the sinking stops. The top goes on cooling, but it stays where it is. Some days later there is ice on the lake, and the fish at the ground still have water of about 4 °C.

What stopped the sinking? A table of the density of water tells it [@nistfluid2026].

| Temperature, °C | Density, kg/m³ | Slope to the next row, kg/m³ per degree |
| --- | --- | --- |
| 1 | 999.9018 | +0.0412 |
| 2 | 999.9430 | +0.0242 |
| 3 | 999.9672 | +0.0077 |
| 4 | 999.9749 | −0.0083 |
| 5 | 999.9666 | −0.0237 |
| 6 | 999.9429 | −0.0386 |
| 7 | 999.9043 | |

Read the last column from the bottom to the top, as the lake does. From 7 to 4 °C the slope is negative: colder water is denser, and it sinks. Below 4 °C the slope is positive. There colder water is *less* dense, and it floats. @fig:slo-lake shows both cases.

::: figure fig:slo-lake {fig=f1-04-lake width=1}
A lake before and after the night when the sinking stops. (a) The top is colder than the rest, and denser. It sinks. (b) The top is colder than 4 °C, and less dense. It stays, and ice forms there. The darker the blue, the denser the water. Drawn, not to scale, for a lake with fresh water and no wind.
:::

A real lake also has wind, which stirs it, and under many metres of water the pressure is higher. So the real number at the ground can be a little lower. But the reason for the ice at the top is in the sign of a slope.

## Where the slope is zero {#sec:slo-flat}

The slope goes from plus to minus. Between the two it must be zero, and there the density has its top. At which temperature?

Not at 4 °C exactly. The slope +0.0077 is the mean from 3 to 4 °C, so it belongs to the middle, 3.5 °C. The slope −0.0083 belongs to 4.5 °C. In this one degree the slope falls by 0.0160. To arrive at zero it has to fall by 0.0077, and this takes $0.0077/0.0160 = 0.48$ of the degree. So the top lies at $3.5 + 0.48 = 3.98$ °C. @fig:slo-water-density shows both columns of the table.

::: figure fig:slo-water-density {fig=f1-04-water-density width=1}
Water at the pressure of the air at sea level. (a) The density above 999 kg/m³. (b) The slopes between neighbours, each at the middle of its interval. They cross zero at 3.98 °C. Data: [@nistfluid2026].
:::

Look at the two pictures and ask where you would rather search for the top. In (a) the curve is flat there, and from 3 to 5 °C the density changes by only 0.008 kg/m³. That is eight millionths of itself. The top is a place where nothing much happens. In (b) the line goes through zero without slowing down. So do not look for a top in the heights. Look for a zero in the slopes.

Is the slope zero at each top? It is, if the curve has a slope there at all.

::: theorem thm:slo-flat (A top is flat) {lean="none: a rule of calculus that the library Mathlib has, and the proofs of this volume use it"}
A quantity has its largest value at a point *inside* an interval, and it has a derivative at this point. Then the derivative there is zero. The same holds for the smallest value.
:::

::: proof
Stand on the top. A step forward brings you down or leaves you level. So $\Delta f$ is negative or zero, $\Delta x$ is positive, and each mean slope is negative or zero. A step back also brings you down or leaves you level. But now $\Delta x$ is negative, and minus divided by minus is plus. So each mean slope is positive or zero. The derivative is the one number to which both kinds of slope come. The only number that fits both sides is zero. For the smallest value, exchange plus and minus.
:::

The theorem works in one direction only. If the slope is zero, you may stand on a top, in a valley, or on a step where the curve rests and then goes on in the same direction. So look at the sign before and after. And if the largest value is at the *end* of your table, the slope there can be anything. The top may lie outside.

## More comes than goes {#sec:slo-generator}

A hospital gets its technetium-99m from a small column that holds molybdenum-99. The nuclei of molybdenum turn into those of technetium, slowly, with a half-life of 65.9 hours. The technetium drops to its lower state with a half-life of 6.0 hours [@lnhb]. Salt water washes the technetium out and leaves the molybdenum in the column. Then the technetium grows again. When is there most of it?

At the start there is no technetium, so none can go. It only comes. The more there is, the more goes in each second. At some time as many nuclei go as come. At this moment the slope is zero, and the amount is at its top. After it the molybdenum gives less and less, more goes than comes, and the slope is negative. @fig:slo-sign-of-slope has the curve and its slope.

::: figure fig:slo-sign-of-slope {fig=f1-04-sign-of-slope width=0.85}
Technetium-99m in a column that was washed at the time 0. Above: the nuclei, for each 100 nuclei of molybdenum at the start. Below: the slope. Where it is zero, 22.8 hours after the washing, the upper curve is flat. Computed from the two half-lives and from the 87.6 percent of the molybdenum that take this way.
:::

The top comes after 22.8 hours. That is nearly a day, so a hospital can wash the column each morning. Nobody has to be on time. An hour too early or too late costs less than a tenth of a percent of the technetium, because the top is flat.

This is how you should read a flat place in chemistry. It does not say that nothing happens. In each second millions of nuclei come, and as many go. The slope is the difference.

## The top through three points {#sec:slo-three-points}

What we did with 3, 4 and 5 °C can be done once for all tables. Take the highest reading and its two neighbours, and put through the three points the simplest curve that has a top. This is a parabola.

::: derivation der:slo-parabola (The top of a parabola through three points)
Three readings lie at equal distances $h$: $y_-$ on the left, $y_0$ in the middle at $x_0$, and $y_+$ on the right.

The mean slope of the left half is $(y_0 - y_-)/h$, and it belongs to $x_0 - h/2$. For a parabola this is exact: @eq:slo-square-chord gave $2x + \Delta x$ for $x^2$, and this is the slope $2x$ at the middle, $x + \Delta x/2$. The mean slope of the right half is $(y_+ - y_0)/h$, at $x_0 + h/2$.

At $x_0$ itself the slope is the mean of the two:
$$ \frac{1}{2}\left(\frac{y_0 - y_-}{h} + \frac{y_+ - y_0}{h}\right) = \frac{y_+ - y_-}{2h}. $$
Over the distance $h$ the slope changes from the left value to the right one, so for each unit of $x$ it changes by
$$ \frac{1}{h}\left(\frac{y_+ - y_0}{h} - \frac{y_0 - y_-}{h}\right) = \frac{y_+ - 2y_0 + y_-}{h^2}. $$
The slope of a parabola is a straight line. It arrives at zero when you go from $x_0$ by the slope there divided by its change, with the other sign. So the top lies at
<!-- chb:allow U003 x_0, h and y are any quantities of a table -->
$$ x_0 - h\,\frac{y_+ - y_-}{2\,(y_+ - 2y_0 + y_-)}. $$ {#eq:slo-parabola}
:::

::: lean der:slo-parabola
**A computer checked this.** Lean took a parabola that opens downward, read it at three places, and checked that @eq:slo-parabola gives its top: at each other place the curve is lower. For a curve that is not a parabola the statement says nothing. The example that follows shows how far off it can be.
:::

::: example ex:slo-water (The top of water)
With 3, 4 and 5 °C the step $h$ is 1 degree. The upper part of the fraction is $999.9666 - 999.9672 = -0.0006$. In the lower part, $999.9666 - 2 \times 999.9749 + 999.9672 = -0.0160$, and twice this is $-0.0320$. The top lies at
$$ 4 - 1 \times \frac{-\qty{0.0006}{}}{-\qty{0.0320}{}} = 4 - \qty{0.019}{} = \qty{3.98}{} $$
degrees Celsius, as before. @fig:slo-three-point-top shows the parabola and its slope. With 2, 4 and 6 °C the same formula gives 4.00. The curve of water is not a parabola, and with a longer step you notice it.
:::

::: figure fig:slo-three-point-top {fig=f1-04-three-point-top width=0.85}
Above, the parabola through the densities of water at 3, 4 and 5 °C, in grams per cubic metre from the middle one. Below, its slope. The two mean slopes sit in the middle of their steps, and the line through them is zero at 3.98 °C.
:::

You know this from @sec:slopes-from-data. A long step has an error from the bend, and a short step has an error from the last digit. The density has four decimals here. With only two, the readings at 3, 4 and 5 °C would be 999.97 three times, and the formula would divide zero by zero.

## Where the curve is steepest {#sec:slo-steepest}

Now a curve on which the interesting place is not flat. In a flask there are 25.0 mL of ethanoic acid, the acid of vinegar. A solution of sodium hydroxide with 0.100 mol/L runs in from a burette, and a meter shows the pH. This is a titration, and P2, Chapter 2, has it as a lab with a teacher. Here we only compute the readings. @fig:slo-titration-slope shows them, and below them their slope.

::: figure fig:slo-titration-slope {fig=f1-04-titration-slope interactive=titration-tangent width=0.85}
A computed titration of ethanoic acid (0.0966 mol/L, $\mathrm{p}K_\mathrm{a}$ 4.76) with sodium hydroxide. Above: the pH. Below: its slope, in pH steps per mL. The peak stands at 24.15 mL, where one hydroxide has come for each molecule of acid. It goes up to 83, far out of the picture.
:::

The pH creeps, then it leaps, then it creeps again. The lower picture tells why the leap is so useful. The slope has a sharp peak, and the peak stands at the [equivalence point]{.idx}, where the base has used up the acid. Before it, the acid that is left catches the hydroxide. After it, the hydroxide is in excess already. Only in between does one drop change the whole flask.

::: example ex:slo-titration (The end of a titration, from slopes)
A meter gives these readings (computed, and rounded to 0.01):

| Volume, mL | pH | Slope to the next row, per mL |
| --- | --- | --- |
| 23.7 | 6.48 | 1.30 |
| 23.9 | 6.74 | 3.50 |
| 24.1 | 7.44 | 15.20 |
| 24.3 | 10.48 | 1.85 |
| 24.5 | 10.85 | 0.95 |
| 24.7 | 11.04 | |

The steepest step goes from 24.1 to 24.3 mL. So the equivalence point is between these two, at 24.2 mL, give or take 0.1 mL. This much base holds $24.2 \times 0.100 = 2.42$ mmol, and so the acid had
$$ \frac{\qty{2.42}{mmol}}{\qty{25.0}{mL}} = \qty{0.0968}{mol/L}. $$
We had put 0.0966 into the computation. The slopes have found it again.
:::

The table says 15.2 for the largest slope, and the caption says 83. Which one is right? Both are, for their steps. A step of 0.2 mL is far too long for so sharp a peak, so the *height* of the peak comes out much too low. But its *place* comes out right, to half a step. Here only the place was asked. Always know which of the two you need.

There is a second special place on the curve. Before the leap the slope is smallest near 12 mL, only 0.07 per mL. Half of the acid has reacted there, and the pH of 4.76 is the $\mathrm{p}K_\mathrm{a}$. The flask hardly notices a drop of base. Such a solution is a buffer, and P2, Chapter 9, builds one.

## Bending up, bending down {#sec:slo-bend}

Look at the leap once more. Up to the steepest place the slope grows, and the curve bends up, like a cup. After it the slope gets smaller, and the curve bends down, like a cap. @fig:slo-bend has one of each. The place where the one turns into the other is the [point of inflection]{.idx}. That is what "steepest" means on a smooth curve: the bend changes its side there.

::: figure fig:slo-bend {fig=f1-04-bend width=1}
Three pieces of curve. (a) The slope grows, and the chord (dashed) lies above the curve. (b) The slope falls, and the chord lies below. (c) At the point of inflection the bend changes its side.
:::

The chords are a test for the eye. Lay a ruler from one point of a curve to another. If the curve hangs below the ruler, it bends up. If it stands above the ruler, it bends down.

A bend is itself a slope: the slope of the slope. It has the sign

$$ \frac{\mathrm{d}^2 f}{\mathrm{d}x^2}, $$ {#eq:slo-second}

said "d two f by d x squared", and its name is the [second derivative]{.idx}. The small 2 is not a power. It counts how often you have taken the slope. For water near 4 °C the slope falls by 0.016 in each degree, so the second derivative of its density is $-0.016$ kg/m³ per degree, per degree. At a top it is negative, and in a valley it is positive.

Try it on the air of Mauna Loa. Take only the Mays, so that the season does not disturb us [@scripps2026].

| May of | $\ce{CO2}$, ppm | Slope to the next row, ppm per year |
| --- | --- | --- |
| 1995 | 363.16 | 1.89 |
| 2005 | 382.05 | 2.25 |
| 2015 | 404.51 | 2.52 |
| 2025 | 429.66 | |

The amount grows. That is the first derivative. But the slope grows too, from 1.89 to 2.52 ppm per year between the middles of the first and the last ten years, which are 20 years apart. This is 0.03 ppm per year, per year. The curve bends up.

Now go back to the two friends at the beginning. The first one had a true slope over one summer, and the second one had a true slope over one year. Neither slope was a mistake. The question was unfinished until somebody named the interval. And the curve has more to say than either of them asked: it rises, and it rises faster than it did.

::: check chk:flat-points-and-bends
1. The absorbance of a solution is 0.612 at 500 nm, 0.655 at 510 nm and 0.640 at 520 nm. Between which two wavelengths is the top, and which two slopes tell you so?
2. A column was washed 40 hours ago. Does more technetium come or go now? Which sign has the slope?
3. In a table of the solubility of a salt the largest value stands in the last row, at 100 °C. May you say that the slope is zero there?
4. The concentration $c_0\,\mathrm{e}^{-kt}$ falls. Does the curve bend up or down? Use the ruler, then the slope.
5. The rate of a reaction gets smaller, but it is not zero. Does the amount of the product still grow?
:::

You can go from the height to the slope now: from how much there is to how fast it changes. Often a chemist has it the other way round. The instrument gives the rate, and the question is how much came out in all. The way back is an area, and Chapter 5 goes it.
