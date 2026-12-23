---
title: Straight lines from curves
---

From the curve itself you cannot tell. The eye is a poor judge of curves. But it is a good judge of straight lines, and a ruler is a better one. So we look for an axis on which the decay is straight.

Take the substance of @fig:lgs-same-curve, which loses nine tenths in 10 hours. Here is what is left of 100 mg. The last row has the decimal logarithm of the number of milligrams.

| Time, h | 0 | 2 | 4 | 6 | 8 | 10 |
| --- | --- | --- | --- | --- | --- | --- |
| Left, mg | 100 | 63.1 | 39.8 | 25.1 | 15.8 | 10.0 |
| Logarithm | 2.0 | 1.8 | 1.6 | 1.4 | 1.2 | 1.0 |

In the second row the steps get smaller: 36.9 mg, then 23.3 mg, then 14.7 mg. In the third row every step is 0.2. A thing that falls by the same step in each equal time is a straight line.

## A paper for decays {#sec:lgs-paper}

This is no accident. In each two hours the same *share* goes away, so the amount changes by the same factor. On a ruler of powers of ten, the same factor is the same step. That was the first thing we found out about this ruler.

So draw the time on an ordinary axis, and the amount on a ruler of powers of ten.

::: definition def:lgs-paper (Semi-logarithmic plot) {lean="none: a definition, with nothing to prove"}
A **semi-logarithmic plot** has one ordinary axis, where equal steps are equal differences, and one logarithmic axis, where equal steps are equal factors. An amount that changes by the same factor in each equal time gives a straight line on it.
:::

Now you can put two suspects side by side, as in @fig:lgs-lin-log. Both substances start with 100 mg, and both have 10 mg left after 10 hours. On the ordinary paper both fall, first fast and then more slowly. Which one is the decay? On the other paper the question answers itself. One is a straight line, and the other one bends. The second substance has another law. Its speed falls with the *square* of what is there, and P2, Chapter 6 calls this order two.

::: figure fig:lgs-lin-log {fig=f1-02-lin-log width=1}
Two substances on two papers. On the left, both are curves that fall. On the right, the axis of the amounts is a ruler of powers of ten, and only the decay is a straight line.
:::

You can read the half-life from the straight line without any calculation. Find the time at which it passes 100 mg, and then the time at which it passes 50 mg. The distance between them is 3.0 h. From 50 to 25 mg it is 3.0 h again, and you may begin anywhere.

The slope gives the constant $k$. Take $\ln$ of both sides of @eq:lgs-decay. The product becomes a sum, and the logarithm undoes the power:

$$ \ln N = \ln N_0 - kt. $$ {#eq:lgs-line}

A straight line has the form $y = b + mx$. Here $y$ is $\ln N$, $x$ is the time, and the slope $m$ is $-k$. In our table $\ln N$ falls from $\ln 100 = 4.605$ to $\ln 10 = 2.303$ in 10 hours. So $k = 2.303/(\qty{10}{h}) = \qty{0.2303}{1/h}$, and the half-life is $0.6931/0.2303 = 3.01$ hours.

But a logarithm takes a pure number, and $N$ has a unit. So $\ln N$ is a short way to write $\ln (N/\qty{1}{mg})$. With grams in place of milligrams every number in the row is smaller by $\ln 1000 = 6.9$. The whole line moves down, and its slope stays as it was. The half-life does not care about your unit.

::: pitfall pit:lgs-paper (The low points shout)
Suppose that a balance is wrong by 1 mg. At 100 mg you do not see it: $\ln 101 - \ln 100 = 0.01$. At 2 mg the same error can make 3 mg, and $\ln 3 - \ln 2 = 0.41$. On this paper the last points of a decay jump up and down, although nobody measured them with less care (@fig:lgs-low-points). A line that treats all points alike lets the worst ones pull it. And a reading of zero has no place on the paper at all. No power of ten is zero.
:::

::: figure fig:lgs-low-points {fig=f1-02-low-points width=1}
The same decay twice, with a band of 1 mg above and below it. On semi-logarithmic paper the band opens towards the end.
:::

## Three papers {#sec:lgs-three-papers}

Not every law is a decay. But the trick works for others as well. Take the logarithm, look at what came out, and choose the axes so that it has the form $y = b + mx$.

::: derivation der:lgs-lines (Three curves made straight) {lean="none: three uses of the rules of der:lgs-rules"}
<!-- chb:allow U004 the letters stand for pure numbers here, except T in kelvin -->
*The variable is in the exponent*, $y = a\,\mathrm{e}^{bx}$. This is a growth, or a decay when $b$ is negative. The logarithm of the product is a sum:
<!-- chb:allow U003, U004 the letters stand for pure numbers here, except T in kelvin -->
$$ \ln y = \ln a + b\,x. $$
Plot $\ln y$ against $x$. The slope is $b$.

<!-- chb:allow U004 the letters stand for pure numbers here, except T in kelvin -->
*The variable is under a fixed power*, $y = a\,x^n$. The rule for powers brings $n$ down:
<!-- chb:allow U003, U004 the letters stand for pure numbers here, except T in kelvin -->
$$ \ln y = \ln a + n \ln x. $$
Plot $\ln y$ against $\ln x$. Now both axes are logarithmic, and the slope is the power $n$.

<!-- chb:allow U004 the letters stand for pure numbers here, except T in kelvin -->
*The variable is a temperature below a fraction bar*, $y = a\,\mathrm{e}^{-B/T}$. Many laws of heat look like this, and $T$ is in kelvin. The logarithm gives
<!-- chb:allow U003, U004 the letters stand for pure numbers here, except T in kelvin -->
$$ \ln y = \ln a - B\,\frac{1}{T}. $$
Plot $\ln y$ against $1/T$. The slope is $-B$.

In each case the slope holds the number that you are after, and $\ln a$ is only the height of the line.
:::

@fig:lgs-three-papers has the three laws and their papers. Use it in the other direction too. When you do not know the law, try the papers. The one on which your points are straight tells you which law you have.

::: figure fig:lgs-three-papers {fig=f1-02-three-papers width=1}
Above are three curves, and below is each of them on the axes that make it straight. The label at each line says what its slope is.
:::

Here is the second paper at work. A lump of sugar dissolves far more slowly than the same amount of fine sugar. Water can only take sugar from the surface. How much surface is there?

A cube with the edge $a$ has the volume $a^3$. It has six faces, so its surface is $6a^2$. In @fig:lgs-log-log one step to the right makes the edge ten times as long. The line of the surface goes up two steps, and the line of the volume goes up three. The slopes are the powers, 2 and 3.

Now go to the left. Cut a cube of 1 cm into cubes of 0.1 mm. The edge is 100 times shorter, so there are $100^3$ of them, a million. Each has a surface of \qty{6e-4}{cm^2}. All together they have 600 cm², in place of the 6 cm² of the lump. That is about one side of a sheet of A4 paper, and it is the same sugar.

::: figure fig:lgs-log-log {fig=f1-02-log-log width=1}
The surface and the volume of a cube against its edge, with powers of ten on both axes. The slopes are 2 and 3. A small cube has little volume behind each piece of its surface.
:::

## An energy from a slope {#sec:lgs-vapour}

Wet clothes dry faster on a warm day. In warm water more molecules have enough energy to break loose from their neighbours. In a closed bottle they gather above the water until as many come back as leave. The pressure that they then make is the *vapour pressure*. These values come from the formula of the international association for the properties of water and steam [@iapws1992]:

| Temperature, °C | 20 | 25 | 40 | 60 | 80 | 100 |
| --- | --- | --- | --- | --- | --- | --- |
| Vapour pressure $p$, Pa | 2339 | 3170 | 7385 | 19,947 | 47,416 | 101,418 |
| $1000\,\mathrm{K}/T$ | 3.4112 | 3.3540 | 3.1934 | 3.0017 | 2.8317 | 2.6799 |
| $\ln (p/\mathrm{Pa})$ | 7.7575 | 8.0615 | 8.9072 | 9.9008 | 10.7667 | 11.5270 |

From 20 to 100 °C the pressure grows 43 times. Volume P3 derives the law for it, and here we take it on trust. It is the third one of our three:

$$ \ln p = \text{constant} - \frac{\Delta_\mathrm{vap}H}{R}\,\frac{1}{T}. $$ {#eq:lgs-vapour}

Here $\Delta_\mathrm{vap}H$ is the heat that you must bring in to turn one mole of the liquid into vapour. So a table of pressures holds an energy, and it is hidden in a slope.

::: example ex:lgs-vapour (The price of one mole of steam)
*What does the table say about the energy that sets one mole of water molecules free?*

Plot the last row against the row above it (@fig:lgs-vapour-line). The six points look like a straight line. First take the slope from the two ends:
$$ \frac{\qty{11.5270}{} - \qty{7.7575}{}}{(\qty{2.6799}{} - \qty{3.4112}{}) \times 10^{-3}\,\mathrm{1/K}} = \qty{-5155}{K}. $$

The best line through all six points has the slope $-5160$ K. It must be equal to $-\Delta_\mathrm{vap}H/R$. So
$$ \Delta_\mathrm{vap}H = \qty{5160}{K} \times \const[5]{R} = \qty{42.9}{kJ/mol}. $$

One mole is 18 g, a tablespoon of water. We found the energy with a thermometer and a pressure gauge, and nobody measured any heat.
:::

::: figure fig:lgs-vapour-line {fig=f1-02-vapour-line width=1}
The logarithm of the vapour pressure of water against $1/T$, for the six temperatures of the table [@iapws1992]. Warm is on the left. The slope of the line gives the heat of vaporization.
:::

Is the line straight? It looks so. But look at what is left when you take the line away from the points (@fig:lgs-vapour-residuals). These rests are called *residuals*:

$$ -\qty{0.013}{}, \quad -\qty{0.004}{}, \quad +\qty{0.012}{}, \quad +\qty{0.017}{}, \quad +\qty{0.006}{}, \quad -\qty{0.017}{}. $$

They are small. A rest of 0.017 in $\ln p$ is 1.7 % of the pressure. But they have a pattern. They are negative at both ends and positive in the middle. Errors of measurement jump up and down without a plan. An arch is a message. It says that the points lie on a curve which bends a little.

::: figure fig:lgs-vapour-residuals {fig=f1-02-vapour-residuals width=1}
What is left of the six points when the line is taken away. The scale is a hundred times finer than in the figure before. The rests make an arch, so the law is not exactly a straight line.
:::

What does the bend mean? Take the slope from two neighbours only. Between 20 and 25 °C it gives 44.2 kJ/mol, and between 80 and 100 °C it gives 41.7 kJ/mol. The energy is not one fixed number. It gets smaller as the water gets warmer, and @eq:lgs-vapour takes it as fixed. For most purposes a line that is good to 2 % is good enough. But you have to know that the bend is there before you can say so.

So the work has three steps, always in this order. Choose the paper. Draw the line. Then look at the rests.

::: check chk:straight-lines-from-curves
1. On which axes is each of these a straight line? (a) $y = 3x^2$, (b) $y = 5 \times 2^x$, (c) $y = 7x + 2$.
2. On a semi-logarithmic plot a straight line falls from 80 mg to 10 mg in 12 hours. What is the half-life?
3. Both axes of a plot are logarithmic. A line goes up three steps of ten while it goes two steps to the right. Which power is it?
4. The last reading of a decay is zero. Somebody draws it on the bottom edge of the semi-logarithmic paper. What is wrong with that?
5. Two sets of residuals are equally large. One has the signs $+--+-+$ and the other $--+++-$, from left to right. Which one says that the law may be wrong?
:::

You have a test for a decay now. But the six points of our table were tidy, because we calculated them. In the winter of 1900 a journal printed eight points that nobody had tidied. A physicist in Montreal had stopped a stream of air, and for six minutes he watched the needle of an instrument. What do his eight numbers say?
