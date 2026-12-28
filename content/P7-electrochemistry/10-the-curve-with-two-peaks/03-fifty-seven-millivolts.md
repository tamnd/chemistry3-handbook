---
title: Fifty-seven millivolts
---

You can now explain a peak. Can you also say how high it is and where it stands? For a fast couple you need no computer for that, because all such curves have one and the same shape.

## One shape for all {#sec:duk-one-shape}

In Chapter 9 all hollows were the same picture, stretched. Here it is so again.

::: derivation der:duk-one-shape (One curve for all fast couples) {lean="none: a change of units"}
*A step of voltage.* In @eq:duk-share the potential counts in steps of $RT/(zF)$, which is 25.7 mV for one electron at 25 °C.

*A step of time.* The scan needs the time $\tau = RT/(zFv)$ for one such step. At 0.1 V/s this is 0.257 s.

*A step of way.* In this time a particle walks about $\sqrt{D\tau}$, here 13.4 µm.

*A step of current.* A full lack $c^*$ over this length gives
$$ \frac{zFDc^*}{\sqrt{D\tau}} = zFc^*\sqrt{\frac{zFvD}{RT}}, $$
here 0.504 mA/cm².

*Look what is left.* Count the potential, the time, the way and the current in these steps. Then neither the balance at the metal nor the second law of Fick has any number left that could differ from couple to couple. So all fast couples have the same curve. Only the turn of the scan can differ.
:::

::: figure fig:duk-one-shape-for-all {fig=p7-10-one-shape-for-all width=1}
The curve in steps without a unit. Its highest point is 0.446, and it lies 1.11 steps past the middle. Each fast couple with two dissolved forms has this curve. Computed by adding up the hollows of many small moments.
:::

The height of the peak has to be computed step by step, and @exr:duk-pencil does it with a pencil. A program gives 0.4463. The number has been in the books for a long time [@wikipediarandles2026].

::: law law:duk-peak-current (Height of the first peak) {lean="none: follows from Fick's laws and the balance at the metal; the factor comes from adding up in small steps"}
For a fast couple with two dissolved forms, at a flat electrode in still liquid with much extra salt, the first peak has the current density
$$ j_\mathrm{p} = \qty{0.4463}{}\,zFc^*\sqrt{\frac{zFvD}{RT}}. $$ {#eq:duk-peak}
We print the size. For a reduction it is negative.
:::

It is called the equation of Randles and Ševčík. Concentration goes in as it is. Speed and diffusion go in with their root, as always when something walks.

::: example ex:duk-peak (Slow and fast)
How high is the peak of our partner at 0.1 V/s and at 5 V/s?

*The root.* In SI units
$$ \sqrt{\frac{zFvD}{RT}} = \sqrt{\frac{\qty{96485}{}\times\qty{0.1}{}\times7\times10^{-10}}{\qty{8.314}{}\times\qty{298.15}{}}} = \qty{5.22e-5}{m/s}. $$

*The peak.* $0.4463\times96{,}485\times1\times5.22\times10^{-5} = \qty{2.25}{A/m^2}$, or 0.225 mA/cm².

*Faster.* From 0.1 to 5 V/s is a factor of 50, and its root is 7.07. So the peak is 1.59 mA/cm².

*Check.* After a step, Cottrell's law gives 0.225 mA/cm² at 0.41 s. So at its peak the scan has a current like a step that began 0.41 s ago. In this time the scan moved by 41 mV.
:::

## The two marks {#sec:duk-two-marks}

The peak lies 1.11 steps past the middle, and a step is $RT/(zF)$. At 25 °C this makes 28.5 mV for one electron. At this place @eq:duk-share says that 75 percent of the partner at the metal has reacted.

::: figure fig:duk-where-28-comes-from {fig=p7-10-where-28-comes-from width=1}
Above: the part of the partner at the metal that has reacted. Below: the current. The middle is where the part is one half. The peak comes 28.5 mV later, at three quarters. Computed for one electron at 25 °C.
:::

The way back has the same shape, turned over. So its peak lies about as far on the other side.

::: law law:duk-two-marks (The two marks of a fast couple) {lean="none: read from the computed curve"}
For a fast couple with two dissolved forms at 25 °C the peaks lie at
$$ E_\mathrm{p} \approx E_{1/2} \pm \frac{\qty{28.5}{}\ \text{mV}}{z}. $$ {#eq:duk-two-marks}
Their distance is about $57\ \text{mV}/z$. The middle between them is $E_{1/2}$. Neither depends on the scan speed, on the concentration or on the area.
:::

"About" has a reason. The second peak sits on the tail of the first one, and a tail that falls pushes a peak aside. If you turn 100 mV past the middle, the distance is 60 mV. For 200 mV it is 58, and for 300 mV it is 57.6. It never gets below 57.0. All three distances scale with the temperature in kelvins.

So one ruler gives two things. *The distance tells the number of electrons*, if the couple is fast. *The middle tells the half-wave potential.*

::: example ex:duk-half-wave (The middle of a measured duck)
The measured curve at the start of this chapter has its highest current, 52.2 µA, at 0.621 V. Its lowest current, −42.3 µA, is at 0.549 V. Find the half-wave potential. Is this one electron? Is the couple fast?

*Middle.* $(0.621 + 0.549)/2 = 0.585$ V. The file does not say against which reference. So this number is a place on an axis whose zero we do not know.

*Distance.* 72 mV. One electron promises 57 and two promise 29. So it is one electron, with 15 mV too much.

*Fast?* One curve cannot tell. The additional 15 mV can come from a slow crossing or from the resistance of the liquid. @sec:duk-tell-apart shows how to find out. In many laboratories 70 or 80 mV are an ordinary result [@wikipediavoltammetry2026].
:::

::: figure fig:duk-ruler-on-a-duck {fig=p7-10-ruler-on-a-duck width=1}
What you measure, and from which line. The first peak is measured from the current before it. The second peak is measured from the tail of the first, which goes on (dashed). Data: Willimetz and others, 2026, CC BY 4.0 [@willimetz2026]; the lines and marks are ours.
:::

## From which line? {#sec:duk-which-line}

Measure both peaks of the computed curve from zero. The second one is only 0.69 times as high as the first, for a turn at 200 mV past the middle. Has some of the product been lost?

No. While the second peak grows, the tail of the first one is still there under it. A scan that never turned would have a current of 70 µA/cm² at this moment. Take the second peak from there: from +70 down to −155 are 225 µA/cm². That is exactly the first peak. @exr:duk-second-peak-is-a-copy shows that this must be so.

In practice one draws the tail on by hand, and the result is only as good as the hand. A ratio of 0.95 or 1.05 is no message from nature.

## The root of the speed {#sec:duk-root-of-speed}

Now the prediction from the start of this chapter. Turn the knob ten times faster, and the peak is $\sqrt{10} = 3.2$ times as high. C was right.

::: figure fig:duk-ducks-of-six-speeds {fig=p7-10-ducks-of-six-speeds width=1}
The same couple at six scan speeds. Each is two times faster than the one before, and each peak is 1.41 times higher. All peaks stand at the same two potentials. Computed.
:::

People who said A looked at the potential only. But the current is the amount that reacts *in a second*, and a faster scan uses up the metal's neighbours in a shorter time. People who said B had a good thought too. There is less time to come. Therefore the *charge* under the peak is smaller, by 3.2. But it passes in a tenth of the time.

The best picture is the hollow. In a fast scan the hollow has no time to grow, so it is thin and its slope is steep.

::: figure fig:duk-divide-by-the-root {fig=p7-10-divide-by-the-root width=1}
Left: the peaks of the six curves against the root of the speed lie on a line through zero. Right: each of the six curves, divided by the root of its speed. They fall on one curve. Computed.
:::

::: figure fig:duk-change-the-speed {fig=p7-10-change-the-speed width=1 interactive=p7-change-the-speed}
A curve for one speed and one concentration. In the moving picture you change both. Watch what moves and what stays: the height moves, the two marks stay.
:::

## Three tests with a ruler {#sec:duk-three-tests}

A measured duck may belong to a fast couple or not. You have three tests now.

::: figure fig:duk-test-of-a-fast-couple {fig=p7-10-test-of-a-fast-couple width=1}
Three tests of a fast couple with two dissolved forms, and what it can mean when one of them fails.
:::

Do not stop after one test. A film that sticks to the metal also gives a peak in each direction. But all its molecules stand at the metal from the start, so nothing has to walk. Its peak grows with the *speed itself* and not with the root (@exr:duk-film-on-the-metal). A single curve at one speed cannot show you this difference.

::: check chk:fifty-seven-millivolts
1. A couple has peaks at 0.412 and 0.353 V at 25 °C. What are $E_{1/2}$ and $z$, if it is fast?
2. A peak is 12 µA high at 0.05 V/s. How high will it be at 0.45 V/s?
3. You use twice the concentration. Which of the three change: the height of the peak, its place, the distance of the two peaks?
4. A friend measures the second peak from zero, finds 0.7, and says that 30 percent of the product has been destroyed. What do you answer?
:::
