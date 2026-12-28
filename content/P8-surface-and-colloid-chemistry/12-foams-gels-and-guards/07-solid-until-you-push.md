---
title: Solid until You Push
---

Turn a bottle of ketchup over, and nothing happens. Tap it, and too much happens. *Is it a solid or a liquid?*

## A curve with a start {#sec:fom-curve-with-a-start}

A net of grains is held by weak hands. With a small push they hold, and the net bends a little and comes back. With a larger one they let go, and what was a solid runs. In *Transport* you met this as the start stress $\tau_0$ (@sec:vsc-start-stress). A group in Prague fitted a ketchup at 23 °C with
$$ \tau = \tau_0 + K\,\dot\gamma^{\,n} , \qquad \tau_0 = \qty{17.4}{Pa},\quad K = \qty{9.6}{Pa.s^n},\quad n = 0.395 , $$ {#eq:fom-herschel}
where $\dot\gamma$ is the shear rate, the speed of one layer against the next divided by their distance [@stern2010]. Another group measured $13.0\pm\qty{2.2}{Pa}$ for the start of another ketchup [@berta2016].

::: figure fig:fom-solid-until {fig=p8-12-solid-until-pushed width=1}
How to read a curve with a start. Left, the stress of @eq:fom-herschel against the shear rate: the line meets the axis at 17.4 Pa and not at zero. Right, the same as a viscosity, both scales in steps of ten.
:::

Read the left side of @fig:fom-solid-until from below. *Where the line meets the axis, you read the start.* Under it there is no flow. *How steep the line is, tells the thickness,* and here it gets flatter, so ketchup gets thinner the faster it runs. Divide $\tau$ by $\dot\gamma$ and you have the right side. At 1 per second it is 27 Pa·s, like honey. At 100 per second it is 0.8 Pa·s, thirty-five times less.

What does the start do on the plate? A layer of thickness $d$ on an upright wall pulls with $\rho g d$ at the wall. With 1140 kg/m³ the 17.4 Pa hold a layer of 1.6 mm. A thicker one slips, a thinner one stays for ever.

::: warning
The start is where people quarrel. Wait long enough with a finer instrument, some say, and everything flows. A review of the field sees two questions in it, one of principle and one of practice, and in practice the start can be measured well when one does it slowly and in both directions [@bonn2017]. So write down *how* a start stress was found. The number belongs to the method, too.
:::

## It needs time to be solid again {#sec:fom-waits-and-sets}

There is more to it. Stir a clay in water, and it is thin. Stop, and it is still thin. Come back after an hour, and it stands.

::: definition def:fom-thixotropy (Thixotropy) {lean="none: a definition"}
A material has **thixotropy** if it gets thinner while it is sheared and thicker again at rest, and if both take *time*.
:::

The name is from the Greek words for *touch* and *turn*, and Herbert Freundlich made it [@wikipediathixotropy2026]. The review shows a gel of grains under the microscope. At rest there is a net through the whole picture, and the start stress is about 5 Pa. Just after flowing there are single lumps, and no start can be measured [@bonn2017]. The hands have let go, and each has to find another one. That takes as long as grains need to meet (@sec:dlv-loose-and-dense).

::: figure fig:fom-waits {fig=p8-12-waits-and-sets width=1}
A simple model of a net that breaks by flow and heals at rest. Above, how fast it is sheared. Below, the share of hands that hold. Two liquids with the same start, one heals in 2 s and one in 200 s. Computed by us, with invented numbers.
:::

@fig:fom-waits shows what is wanted from whom. *Wall paint* has to be thin under the brush, and it should stay thin for some seconds, so that the marks of the brush run flat. Then it has to stand, before it drips. *Toothpaste* has to stand on the brush at once. *Drilling mud* carries stone up while it flows, and when the pump stops it has to hold the stone. In each of these somebody has chosen three things: the grains, the pull between them, and the time.

How fast ketchup heals we could not find in an open source, and two pages of the same encyclopedia do not agree on whether it is slow at all. So we give no number.

## Quicksand {#sec:fom-quicksand}

Sand under water stands, as long as each grain leans on others. If water presses up from below or the ground shakes, the grains lose touch. Then a place that carried a person a minute ago is a thick liquid.

In stories people sink in it up to the hat. They cannot. Quicksand has a density of about 2 g/cm³, and a body has about 1 g/cm³. You float when half of you is in it, and the waist is about as deep as it goes [@wikipediaquicksand2026]. The danger is another one. The sand packs tightly around the legs, it holds them, and the tide or the cold comes. *So nobody tries it out,* and a sign on a beach is there for a reason.

::: note {for=history}
Chapter 10 asked who wins, weight or warmth. Quicksand is a colloid only in its fine part. Its large grains feel no warmth at all. They stand on each other or they do not. It is in this chapter because it obeys the same sentence: *it is solid as long as there is a way from wall to wall.*
:::

::: check chk:fom-push (Check yourself)
1. A cream has a start stress of 40 Pa and the density of water. How thick a layer stays on an upright wall?
2. Two paints have the same start stress. One runs down the wall, the other does not. What else can be different?
3. In @eq:fom-herschel, what would the curve be with $\tau_0 = 0$ and $n = 1$?
4. A sauce flows after shaking, and after a minute it stands. Did shaking cut its molecules?
:::
