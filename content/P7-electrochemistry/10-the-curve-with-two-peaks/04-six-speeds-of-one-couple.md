---
title: Six speeds of one couple
---

So far we have looked at computed curves. Do real ones obey? We take a set that anybody can download, and we bring a ruler.

## A zero that travels {#sec:duk-ferrocene}

First we need a zero. In water you have reference electrodes that everybody knows. In other liquids their potential shifts from cell to cell and from day to day. So chemists put a couple into the liquid itself and count from its middle.

::: figure fig:duk-ferrocene {fig=p7-10-ferrocene width=1}
Ferrocene in three views. The orange solid, an iron atom between two flat rings of carbon and hydrogen, and what it does at the metal: it gives one electron and stays in one piece.
:::

The couple of choice is *ferrocene*, $\ce{Fe(C5H5)2}$. It was first reported in 1951. It dissolves in most organic liquids and gives one electron, and this goes both ways without damage [@wikipediaferrocene2026]. A duck of ferrocene in the same cell marks a place on the axis. This place is then called zero. One writes "against ferrocene", or $\text{Fc}^+/\text{Fc}$ for short.

## The curves {#sec:duk-cobalt}

The substance is a cobalt ion in a large flat ring, a *cobalt porphyrin*. The glass holds the form with $\ce{Co^{2+}}$. At the metal it takes one electron and becomes the form with $\ce{Co+}$:
$$ \ce{Co^{2+} + e- <=> Co+}. $$
There is 1 mmol/L of it in an organic liquid called dimethylformamide, with a hundred times as much salt. The disc is 3 mm wide. An instrument in a box without oxygen mixed the liquids and recorded the curves by itself [@sheng2024].

::: figure fig:duk-cobalt-six-speeds {fig=p7-10-cobalt-six-speeds width=1}
The cobalt couple at six scan speeds. The scan starts at the right and goes to the left, and the first peak points down: here the partner takes an electron. Data: Sheng and others, 2024, CC BY 4.0 [@sheng2024data]; we took one of 420 sets and marked the peaks.
:::

Our three questions first. Oxidation is positive, and the numbers grow to the right. The scan begins at the positive end. So this duck stands on its head, and nothing is wrong with that.

We read both peaks at the largest and the smallest current of the file, from zero current. The *peak distance* is the potential of the peak of oxidation minus the potential of the peak of reduction. The *middle* is half of their sum.

| scan speed, V/s | first peak, V | current, µA | second peak, V | current, µA | distance, mV |
| ------ | ------ | ------ | ------ | ------ | ------ |
| 0.20 | −1.312 | −17.8 | −1.241 | 12.2 | 71 |
| 0.32 | −1.314 | −22.5 | −1.240 | 15.5 | 74 |
| 0.50 | −1.318 | −28.1 | −1.240 | 19.4 | 78 |
| 0.80 | −1.319 | −35.9 | −1.235 | 24.9 | 84 |
| 1.26 | −1.320 | −45.5 | −1.234 | 31.9 | 86 |
| 2.00 | −1.333 | −57.3 | −1.237 | 39.5 | 96 |

## First test: the root {#sec:duk-test-root}

::: figure fig:duk-cobalt-root {fig=p7-10-cobalt-root width=1}
The first peak against the root of the scan speed. Dots: measured. Line: through zero and through the middle of the dots. The film that sticks to a metal would follow the dashed curve. Data: Sheng and others, 2024, CC BY 4.0 [@sheng2024data].
:::

The line goes through zero, and no dot is off by more than about 1 percent. The speed grows ten times and the peak grows 3.22 times. The root of 10 is 3.16. So the partner walks. It does not stick to the disc.

The peak must also have the right *size*. We know the area and the concentration, so we can read the diffusion coefficient.

::: example ex:duk-d-from-a-peak (How fast does the cobalt compound walk?)
The first peak at 0.20 V/s is 17.8 µA high. The disc is 3.0 mm wide, and $c^* = 1$ mmol/L. Take 25 °C.

*Area.* $\pi\,(0.15\ \text{cm})^2 = \qty{0.0707}{cm^2}$.

*Current density.* $17.8/0.0707 = 252$ µA/cm², which is $\qty{2.52}{A/m^2}$.

*Turn @eq:duk-peak round.*
$$ D = \Bigl(\frac{j_\mathrm{p}}{\qty{0.4463}{}\,zFc^*}\Bigr)^2\frac{RT}{zFv} = \Bigl(\frac{\qty{2.52}{}}{\qty{0.4463}{}\times\qty{96485}{}\times1}\Bigr)^2\times\frac{\qty{0.02569}{}}{\qty{0.20}{}} = \qty{4.4e-10}{m^2/s}. $$

*Is this possible?* A small ion in water has about 10 to 20 times $10^{-10}$ (@rem:cro-diffusion). A large flat molecule in another liquid is slower. The size is right.

*How sure?* Before the peak the instrument already shows 0.9 µA. If you take this off, you get $\qty{4.0e-10}{m^2/s}$. The current goes into $D$ with its square, so 5 percent in the current are 10 percent in $D$.
:::

## Second test: the places {#sec:duk-test-places}

The middle stays at −1.277 V, within 8 mV, for all six speeds. The paper gives −1.275 V. That is a good couple.

But the distance is *not* 57 mV. It is 71 mV in the slowest scan and 96 mV in the fastest one. The two peaks walk away from each other.

::: figure fig:duk-cobalt-distances {fig=p7-10-cobalt-distances width=1}
The distance of the two peaks at six speeds. Dots: measured. Dashed: what a fast couple does with the same turning point, 57.6 mV at any speed. Data: Sheng and others, 2024, CC BY 4.0 [@sheng2024data].
:::

A test that fails is not a bad measurement. It tells you something. One of the words in the law, "fast couple, still liquid, much extra salt", does not hold here in full. The next section asks which one.

::: figure fig:duk-measured-against-computed {fig=p7-10-measured-against-computed width=1}
The measured curve at 0.20 V/s (dots, one in eight) and two computed ones. Dashed: a fast couple. Solid: a couple with a crossing that is not so fast, with a rate that we chose to fit the distances. $D$ is the one of the example. Data: Sheng and others, 2024, CC BY 4.0 [@sheng2024data].
:::

## Third test: does the product come back? {#sec:duk-test-back}

The second peak, measured from zero, is 0.69 to 0.70 times the first one at each speed. A computed duck with this turning point has 0.74. By the last section this is no loss of product to worry about.

Now the same people added a second substance, bromobutane. The form with $\ce{Co+}$ reacts with it: it takes over the carbon chain and becomes a new molecule [@sheng2024]. What do you expect to happen to the second peak?

::: figure fig:duk-product-taken-away {fig=p7-10-product-taken-away width=1}
Without bromobutane at 0.20 V/s (dashed), and with 20 mmol/L of it at 0.10 V/s (solid). Each curve is divided by the root of its speed, so two different speeds may share one graph. The first peak stays, and the second is nearly gone. Data: Sheng and others, 2024, CC BY 4.0 [@sheng2024data]; divided by us.
:::

The metal still does its part, so the first peak is there. But when the potential comes back, hardly any product is waiting. Somebody has taken it away.

This is the best trick of the duck. The first peak makes a substance, and the second peak asks, some seconds later, how much of it is still alive. A faster scan asks earlier. With 20 mmol/L of bromobutane the second peak is 5 percent of the first at 0.03 V/s, and 16 percent at 0.10 V/s. So the curve can measure how long a molecule lives that nobody could put into a bottle. @exr:duk-product-disappears does this.

::: check chk:six-speeds-of-one-couple
1. Why does the first peak of the cobalt curves point down?
2. The current of a peak was read 4 percent too high. How much too high is the $D$ that you compute from it?
3. In the table the speed grows from 0.20 to 0.80 V/s. By which factor should the first peak grow, and by which factor does it grow?
4. In the liquid with bromobutane you scan much faster, at 50 V/s. What do you expect for the second peak, and why?
:::
