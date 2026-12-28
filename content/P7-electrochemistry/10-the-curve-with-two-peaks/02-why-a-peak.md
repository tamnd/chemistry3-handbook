---
title: Why a peak
---

We take the partner of Chapter 9 again. It gives away one electron, it has $c^* = 1$ mmol/L far from the metal, and $D = \qty{7e-10}{m^2/s}$. It is no special substance. We add two simple assumptions. The product walks as fast as the partner. And the crossing is so fast that the metal and the liquid that touches it are always at balance.

## What the potential asks for {#sec:duk-asks}

At balance the Nernst equation holds for the two forms at the metal. It needs one number, the potential at which the metal asks for equal amounts.

::: definition def:duk-half-wave (Half-wave potential) {lean="none: a definition"}
The *half-wave potential* $E_{1/2}$ of a dissolved couple is the potential at which half of the partner at the metal has reacted, if the crossing is fast and both forms walk equally fast. For any other potential
$$ \frac{c_\mathrm{ox}}{c_\mathrm{red}} = \exp\Bigl(\frac{zF(E - E_{1/2})}{RT}\Bigr) \qquad\text{at the metal}. $$ {#eq:duk-ask}
:::

If one form walks 10 percent faster than the other, the place moves by about 1 mV. We leave this out.

Let $s$ be the part of the partner at the metal that has reacted. With $c_\mathrm{ox} = sc^*$ and $c_\mathrm{red} = (1 - s)c^*$ the equation becomes
$$ s = \frac{1}{1 + \mathrm{e}^{-zF(E - E_{1/2})/RT}}. $$ {#eq:duk-share}
At 100 mV below the middle the metal asks for 2 percent. At the middle it asks for a half, and at 100 mV above it for 98 percent. The whole change takes place in about a fifth of a volt. Before that the metal wants almost nothing. After that there is almost nothing left to want.

## What the way gives {#sec:duk-gives}

Each partner that reacts at the metal leaves a gap, and new ones have to walk in. The stream is $D$ times the slope of the concentration at the metal. As in Chapter 9 we write the slope as a lack divided by a length:
$$ j = \frac{zFDc^*s}{\delta}. $$ {#eq:duk-lack-over-length}
The lack is $sc^*$. The length $\delta$ is where the tangent at the metal reaches the full concentration.

Now both change at the same time. When the potential climbs, the lack $s$ grows, and this makes the current larger. But the hollow also gets deeper into the liquid, $\delta$ grows, and this makes the current smaller. Who wins?

::: figure fig:duk-ask-and-give {fig=p7-10-ask-and-give width=1}
The lack at the metal climbs from 0 to 1 and then cannot climb any more. One over the length falls all the time. The current is the product of the two. Its peak lies where the first can no longer make up for the second. Computed for 0.1 V/s.
:::

At first the lack wins. It grows by a factor of seven between −200 and −150 mV, and the length hardly changes. Then the metal runs dry. When three quarters of the partner at the metal are gone, the lack can grow by a third at most, but the length has no limit. From there on the length wins, and the current falls.

*This is the peak.* It is no special potential at which the reaction likes to run. It is the moment at which the metal is nearly empty and the way becomes long.

::: figure fig:duk-five-points-five-profiles {fig=p7-10-five-points-five-profiles width=1}
Five moments of the scan. Above: their places on the curve. Below: the partner beside the metal at each of them, with the tangent at the metal. Points 4 and 5 are on the way back. Computed for 0.1 V/s.
:::

::: example ex:duk-layer-at-the-peak (How thick is the layer at the peak?)
A scan starts 200 mV before the middle, with 0.1 V/s. When does the peak come? How thick is the layer then?

*When.* The peak of a fast couple with one electron lies 28.5 mV past the middle; @sec:duk-two-marks shows why. So the way is 228.5 mV, and it takes 2.3 s.

*A first guess.* In this time a particle walks about $\sqrt{Dt} = \sqrt{7\times10^{-10}\times2.3} = 4.0\times10^{-5}$ m, so 40 µm.

*From the current.* The peak has 0.225 mA/cm², or $\qty{2.25}{A/m^2}$. @eq:duk-share with 28.5 mV gives $s = 0.75$. So
$$ \delta = \frac{zFDc^*s}{j} = \frac{\qty{96485}{}\times7\times10^{-10}\times1\times\qty{0.75}{}}{\qty{2.25}{}} = \qty{2.3}{}\times10^{-5}\ \text{m} = 23\ \text{µm}. $$

*Compare.* The layer is thinner than the guess. Most of the lack was made in the last half second and not at the start of the scan.
:::

Here are some moments of the same scan, computed step by step:

| past the middle, mV | time, s | part that has reacted at the metal | length $\delta$, µm | current density, µA/cm² |
| ------ | ------ | ------ | ------ | ------ |
| −100 | 1.0 | 0.02 | 14 | 10 |
| −50 | 1.5 | 0.13 | 14 | 60 |
| 0 | 2.0 | 0.50 | 18 | 191 |
| 28.5 | 2.3 | 0.75 | 23 | 225 |
| 50 | 2.5 | 0.88 | 28 | 212 |
| 100 | 3.0 | 0.98 | 42 | 157 |
| 200 | 4.0 | 1.00 | 64 | 105 |

Look at the last three rows. The metal is empty, or nearly so. More volts do nothing. What still happens is the law of Chapter 9: the current falls because the layer grows. The tail of the duck is a Cottrell curve.

::: figure fig:duk-walk-the-duck {fig=p7-10-walk-the-duck width=1 interactive=p7-walk-the-duck}
One point on the curve, and the liquid beside the metal at the same moment. In the moving picture you move the point through the whole scan, there and back.
:::

::: figure fig:duk-three-views-peak {fig=p7-10-three-views-peak width=1}
The moment of the peak in three views. You see a small disc in a liquid, and nothing seems to happen. The particles: near the metal most partners have become products, farther out they are still fresh. The symbols: a steep line from the metal to the full concentration. Not to scale.
:::

## The way back has a memory {#sec:duk-way-back}

At the turn the metal is empty, and a cloud of product stands beside it. It was made in the last seconds, and it has not gone far: some tens of micrometres.

Now the potential falls. For a while the metal still asks for "all of it", and the current keeps falling as if nothing had happened. Then the metal begins to want partners back. But the partner form is rare here, and the product is common. So the product at the metal takes electrons, and the current changes its sign.

::: figure fig:duk-way-back {fig=p7-10-way-back width=1}
Left: the turn. The metal has made products, and they are still near. Right: the second peak. The metal turns products into partners again, and those farther out have not heard of it yet. The numbers of particles are invented.
:::

The second peak has the same reason as the first. Near the middle the metal turns over what stands beside it. Then the product at the metal runs out, and new product has to come from farther and farther out. The current gets small again.

Notice where the current passes zero. In our scan this happens 42 mV *above* the middle, 5.6 s after the start. The metal then still has 84 percent product beside it. Zero current does not mean that nothing has happened, or that the metal is at rest. It means that for a moment the slope at the metal is flat.

And the products that walked away? They are lost for the way back. In our scan the charge that comes back until the end is about 40 percent of what went out in total. The rest is still in the liquid, and it is spreading.

## Stir, and the duck is gone {#sec:duk-stirred}

If the peak comes from a layer that grows, then a layer that cannot grow makes no peak. This is a clear prediction, and a turning disc can test it.

::: figure fig:duk-no-peak-when-stirred {fig=p7-10-no-peak-when-stirred width=1}
The same couple with the same slow scan of 0.01 V/s. Dashed: still liquid. Solid: a disc with 900 turns in a minute. The motor holds the layer at 14 µm, and the curve becomes a step that comes back on its own track. Computed.
:::

The step has its middle at $E_{1/2}$, where half of the limiting current flows. This is where the name "half-wave" comes from. The way back lies on the way there, since the flow carries the products away and the layer has no past.

The scan must be slow for this. The layer of 14 µm renews itself in about $\delta^2/D = 0.3$ s. At 0.01 V/s the potential needs 2.6 s for the 26 mV that change much at the metal. If you scan ten times faster, the motor can only just follow.

::: figure fig:duk-check-what-is-near {fig=p7-10-check-what-is-near width=1}
For question 1. Four places on the curve, and four pictures of the partner beside the metal.
:::

::: check chk:why-a-peak
1. Which picture of @fig:duk-check-what-is-near belongs to which place?
2. At 200 mV past the middle somebody holds the potential and does not turn. How does the current go on?
3. In the table the length $\delta$ is nearly the same at −100 and at −50 mV, but the current grows six times. Which of the two hands in @eq:duk-lack-over-length does that?
4. A friend says: "After the peak the potential is too high for the reaction." Answer him with the numbers in the last three rows of the table.
:::
