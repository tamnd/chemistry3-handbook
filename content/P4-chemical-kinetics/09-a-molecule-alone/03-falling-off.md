---
title: Falling off
---

Pump the gas out, slowly. For a long time nothing happens to the constant. Then it starts to bend. In the end it goes down in step with the pressure. A curve of this kind has a name.

::: definition def:alo-fall-off (Fall-off) {lean="none: a definition"}
The **fall-off** of a unimolecular reaction is the fall of its constant when the gas gets thinner. It lies between two limits, the level one, $k_\infty$, and the one in proportion to the gas, $k_0[\mathrm{M}]$. The *centre* is the pressure at which the two limits are equal.
:::

::: figure fig:alo-fall-off-curve {fig=p4-09-fall-off-curve width=0.97}
The opening of $\ce{N2O5}$ in nitrogen at 25 °C. Thick line: the recommended curve, computed from the parameters of [@atkinson2004]. Thin line: the law of Lindemann with the same two limits.
:::

::: figure fig:alo-three-views {fig=p4-09-three-views-alone width=1}
Three views of the same thing: a thin gas with a molecule that waits for its gift, one hot molecule that shakes, and the constant against the pressure.
:::

There is no point at which it "begins". The centre is a useful mark because you can compute it from the two limits. At this pressure $k_0[\mathrm{M}] = k_\infty$, and so $[\mathrm{M}] = k_\infty/k_0$. The law of Lindemann says that the constant is then half of its limit.

::: example ex:alo-n2o5 (A curve with five points)
*Find the centre for $\ce{N2O5}$ in nitrogen at 25 °C, and the constant at five pressures.* Use the two limits of @ex:alo-gift.

*Centre.* $[\mathrm{M}] = 0.0703/75.9 = \qty{9.3e-4}{mol/L}$. As a pressure this is $9.3 \times 10^{-4} \times 1000 \times 8.314 \times 298 = \qty{2.3e3}{Pa}$.

*Constants.* Write $x = k_0[\mathrm{M}]/k_\infty$. Then the law is $k/k_\infty = x/(1 + x)$. At $10^4$ Pa we have $x = 10\,000/2300 = 4.35$, and so $k/k_\infty = 0.813$. In the same way the others follow. The last two columns come from the whole recommended curve.

| pressure, Pa | $k/k_\infty$, law of Lindemann | $k/k_\infty$, recommended | mean wait |
| --- | --- | --- | --- |
| 101,325 | 0.978 | 0.646 | 22 s |
| $10^4$ | 0.813 | 0.347 | 41 s |
| $10^3$ | 0.303 | 0.114 | 2 min |
| 100 | 0.042 | 0.025 | 9 min |
| 10 | 0.004 | 0.003 | 70 min |

*The two do not agree.* They have the same ends, and in the middle the real gas is lower, by a factor of nearly three.
:::

At the pressure of the air around you this molecule is *already falling off*. It opens with two thirds of its limit. The recommended constant reaches one half at $\qty{3.0e4}{Pa}$. The law of Lindemann says $\qty{2.3e3}{Pa}$, which is thirteen times lower (@fig:alo-half-height). The law has the right idea and both limits. What is missing?

::: figure fig:alo-half-height {fig=p4-09-half-height width=0.97}
Where is one half? The same two curves, now with a level axis from 0 to 1. Computed.
:::

## Lower and wider {#sec:alo-lower-and-wider}

The law assumes that all hot molecules are alike: the same gift, and the same time to wait. But one hot molecule has a little more than it needs, and another one has much more. Which of them falls apart sooner? The one with much more, as you will see in the next section.

So take two sorts of hot molecules. The first sort is common and slow. The second is rare and fast. Each sort obeys the law of Lindemann with its own two limits. Let us give them numbers at one pressure:

| sort | $k_0[\mathrm{M}]$ | $k_\infty$ | $k$ from the law |
| --- | --- | --- | --- |
| common and slow | 9 | 1 | 0.9 |
| rare and fast | 1 | 9 | 0.9 |
| both together | 10 | 10 | 1.8 |

Now a chemist measures the gas and does not know that there are two sorts. The limits are 10 and 10, so the law promises $10 \times 10/20 = 5$. The gas gives 1.8. Each sort is held up in its own way. The slow sort has enough gifts and too little time. The fast sort has enough time and too few gifts. One sort cannot help the other one. So a mixture is *never above* the simple law, and it is below it when the sorts differ. (If you like inequalities: this is true for any number of sorts, and @exr:alo-never-above asks for the proof.)

Real molecules have all energies from the threshold up, so there are as many sorts as you like. The true curve is lower than the law in the middle, and it needs more steps on the pressure axis to come from one limit to the other. This is what "lower and wider" means.

The tables describe this with one more number. $F_\mathrm{c}$ is the factor at the centre by which the constant is below the law. The group of Atkinson [@atkinson2004, page 1469] uses
$$ \frac{k}{k_\infty} = \frac{x}{1 + x}\,F, \qquad \log F = \frac{\log F_\mathrm{c}}{1 + (\log x/N)^2}, \qquad N = \qty{0.75}{} - \qty{1.27}{}\log F_\mathrm{c}, $$ {#eq:alo-broad}
with logarithms to the base of ten. For $\ce{N2O5}$ it takes $F_\mathrm{c} = 0.35$. The formula is a description that fits both theory and measurements. It is not a law, and the ends do not depend on it: far from the centre $F$ goes to one.

## An order between one and two {#sec:alo-order-between}

What is the order in the middle? Take the slope of the curve on axes of powers of ten, at the place where you are. If the constant goes with $[\mathrm{M}]^{n}$, then the order of the whole step is $1 + n$. For the law of Lindemann the slope is $1/(1 + x)$: one half at the centre, so the order is 1.5 there.

::: figure fig:alo-order-between {fig=p4-09-order-between width=0.97}
The order of the opening, counted with all partners, against the pressure. It goes from two to one and takes many powers of ten for it. Computed.
:::

For the real curve it is 1.16 at 1 bar, 1.40 at $10^4$ Pa, 1.54 at $10^3$ Pa and 1.79 at 100 Pa. If you measure between two pressures close together, you find "order 1.4", and a repeat gives the same. It is a good measurement. It is no count of partners, and it changes if you go on pumping.

## A line that is not one {#sec:alo-one-over-k}

The law has a form that begs for a plot: $1/k = 1/k_\infty + 1/(k_0[\mathrm{M}])$. Put $1/k$ against $1/p$, and you should get a straight line. Its height on the axis is $1/k_\infty$. It is the old way to find a limit that no pump and no pressure can reach. *How good is it?*

::: figure fig:alo-line-of-one-over-k {fig=p4-09-line-of-one-over-k width=1}
Left, the plot over a small range. It looks like a line. Right, the same curve over a range ten times as wide. It bends, and it meets the axis below the place that the line promises. Computed.
:::

Take two points of the recommended curve, at $10^5$ and at $3 \times 10^4$ Pa. The line through them gives $k_\infty = 0.052$ per second. That is three quarters of the true limit. From $10^3$ and 300 Pa you get 0.015, a fifth. From 100 and 30 Pa you get a tenth. Each time a short piece of the plot looks straight, and each time it promises another limit. The bend is the mark of the different sorts, and you see it only over a wide range.

This is a lesson with a wide use. *A straight line in a small window is no reason to walk along it out of the window.*

## From the ground to forty kilometres {#sec:alo-heights}

The air gives us the fall-off for nothing. Go up, and the pressure sinks by a factor of two for each 5 or 6 km. But it also gets colder. Which one wins?

::: figure fig:alo-height-in-the-air {fig=p4-09-height-in-the-air width=1}
The opening of $\ce{N2O5}$ at the ground, at 12 km and at 30 km. Each curve belongs to the temperature of its height, and the dot shows the pressure there. Computed for the standard atmosphere.
:::

At the ground the molecule waits 78 seconds. At 12 km, where it is −57 °C, it waits for ten months. At 30 km it is three months, and at 40 km two days, because there the air is warm again. So the temperature wins, by far. And the pressure? At the ground the constant is 0.66 of its limit. At 12 km it is still 0.64, although the air there is five times as thin. The cold makes the limit fall faster than the gifts, and this moves the centre down as well. Above 12 km it no longer gets colder, and now the fall-off shows: 0.48 at 20 km, 0.24 at 30 km, 0.09 at 40 km.

::: figure fig:alo-pressure-slider {fig=p4-09-pressure-slider width=0.97 interactive=pressure-slider}
On the web page you go up from the ground to 40 km. The page shows the pressure, the temperature, the mean wait of a molecule and the share of the limit. Computed for the standard atmosphere.
:::

If somebody takes the constant of the limit for a model of the air at 30 km, the answer is wrong by a factor of four. Those who compute the ozone layer need the whole curve, and this is why the parameters in this chapter come from a group that serves the science of the air.

## Why it came so late {#sec:alo-why-so-late}

Now to the promise of 1922. The order must change if you pump long enough. The chemists of the time had $\ce{N2O5}$, and they pumped. Ramsperger and Tolman saw no change down to 27 Pa. At this pressure @fig:alo-fall-off-curve has the opening at less than a hundredth of its limit. In their flask the partner was $\ce{N2O5}$ itself, a better one, and it was perhaps at 3 percent.

In 1930 they went lower, in a flask of 45 litres at 40 °C, down to a hundred-thousandth of the pressure of the air [@ramsperger1930]. At last something fell. Here are their means. We computed the last column with @eq:alo-broad, and it belongs to the next paragraphs.

| pressure, Pa | measured constant, share of the high one | mean wait for an opening, computed |
| --- | --- | --- |
| 6.3 | 0.95 | 5 min |
| 5.7 | 0.97 | 5 min |
| 1.9 | 0.87 | 14 min |
| 1.3 | 0.88 | 20 min |
| 1.1 | 0.68 | 22 min |
| 0.97 | 0.61 | 26 min |
| 0.75 | 0.71 | 33 min |

The two authors were not content. Molecules of the usual size, they wrote, should let the constant fall at much *higher* pressures. By the law of Lindemann the centre at 40 °C is near 2900 Pa. The gas waited until 1 Pa. A theory that is wrong by a factor of a thousand is in trouble.

You know something that they did not know. The decay of $\ce{N2O5}$ is *not one step*. The first step opens the molecule, and nearly every opening closes again. Only one in about a thousand leads to the end (@ex:nev-n2o5). Now use the law of Chapter 6. The opening has the constant $k_1$, the closing $k_{-1}$, and the rare third way $k_2$:
$$ k_\text{whole} = \frac{2k_1k_2}{k_{-1} + 2k_2}. $$
Turn it over. This is the one line of algebra:
$$ \frac{1}{k_\text{whole}} = \frac{k_{-1}}{2k_1k_2} + \frac{1}{k_1}. $$ {#eq:alo-waits-again}

Two waits add, once more. The second one is the wait for *one opening*. The first one holds the ratio $k_{-1}/k_1$. When the gas gets thin, the opening falls off. But the closing needs a partner too, as @sec:alo-way-back will show, and it falls by the same factor. So the ratio stays, and the first wait does not feel the pressure at all.

Put in numbers for 40 °C. The first wait is 63 minutes. At 1 bar an opening comes after 4 *seconds*. Make the openings thirty times as rare, and the whole gets 3 percent slower. Nobody will see it. They must become so rare that *one* opening takes about as long as the whole. The last column of the table says when this is: around 1 Pa and below.

::: example ex:alo-late (The flask of 1930, at 1.3 Pa)
*What share of the high constant do you expect?* One opening takes 20 minutes. So the whole wait is $63 + 20 = 83$ minutes, and the share is $63/83 = 0.76$. The authors found 0.88, with an error of about 0.1.

*And at 0.75 Pa?* $63/(63 + 33) = 0.66$. They found 0.71.

*What is put in?* The constant for nitrogen as partner is known, but there was no nitrogen in the flask. We took $\ce{N2O5}$ and its products to be 5.5 times as good as nitrogen, because all values from 5 to 7 fit well. With 4 the computed shares are 0.70 and 0.59, still not far away. With 1 they are 0.39 and 0.27, and this does not fit.
:::

So the theory of 1922 was right about the opening. The chemists looked at the whole and asked about a part. The cure is to make every opening *count*. Add $\ce{NO}$, which takes each $\ce{NO3}$ at once, before it can close. Then the rate of the whole is the rate of the opening. Harold Johnston and Robert Mills did this about 1950, and they followed the opening over a range of $10^5$ in pressure. Johnston wrote later that it was the first time that both limits of one such reaction were seen at one temperature [@johnston2001].

::: check chk:falling-off
1. A gas has $k_\infty = \qty{0.5}{1/s}$ and $k_0 = \qty{250}{L/(mol s)}$. Where is the centre, as an amount per volume and as a pressure at 25 °C?
2. A table gives $k = 0.011$ per second at 200 Pa and 0.018 at 400 Pa. What is the order between the two?
3. @fig:alo-check-read-the-curve shows two gases with the same limit $k_\infty$ and about the same threshold. Which one has the larger molecules? Guess now, and look again after the next section.
4. Why does the whole decay of $\ce{N2O5}$ keep its order at 100 Pa, although the opening has nearly order two there?
:::

::: figure fig:alo-check-read-the-curve {fig=p4-09-check-read-the-curve width=0.97}
For the check question 3. Two invented gases, with the same limit in dense gas.
:::

One thing in this section was only said and not shown: that a molecule with more energy falls apart sooner. It is time to look inside.
