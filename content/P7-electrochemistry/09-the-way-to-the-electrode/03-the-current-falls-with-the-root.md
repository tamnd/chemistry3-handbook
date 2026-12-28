---
title: The current falls with the root
---

Now a real metal in a real liquid. The voltage jumps at the time zero, so far that each partner reacts as soon as it touches the metal. From then on the concentration at the metal is zero. In the boxes this was the 0 at the left end. What does the ammeter show?

::: figure fig:way-step-and-current {fig=p7-09-step-and-current width=1}
Above: the voltage jumps once and then stays. Below: the current. It is largest in the first moment, and it falls although the voltage stands still. Computed for 1 mmol/L of a partner with one electron and $D = \qty{7e-10}{m^2/s}$.
:::

We take one partner for the whole chapter. It gives away one electron, it has the concentration $c^* = 1$ mmol/L far away from the metal, and $D = \qty{7e-10}{m^2/s}$. These are round numbers of the usual size and no special substance. The liquid has much extra salt and stands still.

## One shape that only stretches {#sec:way-one-shape}

Look at the row of boxes at different times. The hollow gets wider, but it keeps its form. After four times the time it is two times as wide, as the random walk demands.

::: figure fig:way-profiles-of-a-minute {fig=p7-09-profiles-of-a-minute width=1}
The concentration beside the metal at 1, 4, 16 and 64 seconds. Each curve is the one before, stretched by a factor of two. The dots mark the place where half of $c^*$ is reached. Computed.
:::

We may turn this into a formula. If there is only one shape, then the concentration depends on $x$ and $t$ only through one number, $y = x/\sqrt{4Dt}$. The 4 is only there to make the result short.

::: derivation der:way-profile (The shape of the hollow) {lean="none: a solution of the second law, checked against the pencil grid"}
*Guess.* $c = c^*g(y)$ with $y = x/\sqrt{4Dt}$. At the metal $y = 0$ and $g = 0$. Far away $g = 1$.

*Change with time.* When $t$ grows, $y$ shrinks: $\partial y/\partial t = -y/(2t)$. So $\partial c/\partial t = -c^*g'\,y/(2t)$.

*Bend.* Each derivative along $x$ brings $1/\sqrt{4Dt}$. So $\partial^2c/\partial x^2 = c^*g''/(4Dt)$.

*Second law.* Put both into @eq:way-fick-two. $D$, $t$ and $c^*$ drop out, and this shows that the guess was good:
$$ g'' = -2y\,g'. $$

*Solve.* The slope $g'$ falls in such a way that its relative loss is $2y$. This is the bell $g' = A\,\mathrm{e}^{-y^2}$.

*The height of the bell.* From the metal to far away $g$ has to grow by exactly 1. The area under $\mathrm{e}^{-y^2}$ from zero on is $\tfrac12\sqrt\pi$. So $A = 2/\sqrt\pi$.

*At the metal.* The slope of the concentration at $x = 0$ is
$$ \frac{\partial c}{\partial x} = \frac{c^*A}{\sqrt{4Dt}} = \frac{c^*}{\sqrt{\pi Dt}}. $$ {#eq:way-slope}
:::

The function $g$ has a name, the *error function*, written erf. You find it in each spreadsheet. We need only its slope.

## A length that says it all {#sec:way-layer}

Draw the tangent at the metal and follow it up to $c^*$. It arrives there at the distance $\sqrt{\pi Dt}$.

::: definition def:way-diffusion-layer (Diffusion layer) {lean="none: a definition"}
The *diffusion layer* is the piece of liquid beside an electrode in which the concentration differs from the one far away. Its thickness is where the tangent at the metal reaches $c^*$:
$$ \delta = \frac{c^*}{(\partial c/\partial x)_{x=0}}. $$ {#eq:way-delta}
After a step in still liquid $\delta = \sqrt{\pi Dt}$.
:::

::: figure fig:way-layer-and-slope {fig=p7-09-layer-and-slope width=1}
The profile after one second and its tangent at the metal. The tangent reaches the full concentration at 47 µm. This is the thickness of the layer. There the profile itself is at 79 percent. Computed.
:::

So $\delta$ is not a border, and nothing special happens there. It is a short way to say how steep the profile is.

## The law {#sec:way-current-falls}

The stream at the metal is $D$ times the slope. Each mole of it carries $zF$ of charge. Put @eq:way-slope into the first law:

::: law law:way-cottrell (Cottrell's law) {lean="none: follows from the second law of Fick and the count of charges"}
After a step of the voltage that brings the concentration at the metal to zero, the current density is
$$ j = \frac{zFDc^*}{\delta} = zFc^*\sqrt{\frac{D}{\pi t}}. $$ {#eq:way-cottrell}
This **Cottrell equation** holds for a flat electrode in a still liquid with much extra salt, as long as the layer is thin compared with the plate and with the vessel. We print the size of $j$; for a reduction it is negative.
:::

::: example ex:way-table-e (From a hundredth of a second to a hundred seconds)
Compute $j$ and $\delta$ for our partner after 1 s and after 100 s.

*One second.* $\delta = \sqrt{\pi\times7\times10^{-10}\times1} = 4.69\times10^{-5}$ m, so 47 µm. With 1 mmol/L = 1 mol/m³,
$$ j = \frac{\qty{96485}{}\times7\times10^{-10}\times1}{\qty{4.69}{}\times10^{-5}} = \qty{1.44}{A/m^2} = \qty{0.144}{}\ \text{mA/cm}^2. $$

*A hundred seconds.* The root of 100 is 10. The layer is ten times thicker, 0.47 mm, and the current ten times smaller, 14.4 µA/cm².

*The others.*

| time | current density, µA/cm² | layer, µm |
| ------ | ------ | ------ |
| 0.01 s | 1440 | 4.7 |
| 0.1 s | 455 | 14.8 |
| 1 s | 144 | 46.9 |
| 10 s | 45.5 | 148 |
| 100 s | 14.4 | 469 |

*Second way.* The pencil after six steps, with boxes of 37 µm, gives a slope of $0.313/37.4$ for each micrometre. This is $j = \qty{0.564}{A/m^2}$ for 6 s, and the law gives 0.588.
:::

So the prediction of this chapter was C. The voltage has not changed, but the way has become ten times longer. The people who said B thought of a thing that is used up at a steady pace. Here the hungry place itself moves away from the metal.

::: figure fig:way-drag-the-time {fig=p7-09-drag-the-time width=1 interactive=p7-drag-the-time}
The profile with its tangent, and the current. In the moving picture you change the time, and the slope and the current move together.
:::

## Straight lines from a root {#sec:way-straight-line}

How do you see whether a measured current follows this law? Plot it against $1/\sqrt t$. The law then is a straight line through zero.

::: figure fig:way-root-made-straight {fig=p7-09-root-made-straight width=1}
The same current twice: against the time, and against one over the root of the time. Time runs from right to left in the second picture. The late times are crowded near zero. Computed.
:::

The slope of the line is $zFc^*\sqrt{D/\pi}$. If you know the concentration, you get $D$. If you know $D$, you get the concentration. @exr:way-d-from-a-line does the first.

## The charge {#sec:way-charge}

Add up the current from the start. The area under $1/\sqrt t$ is $2\sqrt t$, so
$$ Q = \int_0^t j\,\mathrm{d}t = 2\,zFc^*\sqrt{\frac{Dt}{\pi}} = 2jt. $$ {#eq:way-charge}
The charge up to now is *twice* what the present current would give if it had always been so small. For our partner this is 288 µC/cm² after one second.

::: figure fig:way-half-of-the-charge-early {fig=p7-09-half-of-the-charge-early width=1}
The charge against the root of the time is a straight line. Half of the charge of the first 100 seconds has passed after 25 seconds. Computed for the partner of this chapter.
:::

The current at the time zero would be endless. But the charge is not. An endless current for no time at all is a sign that the model leaves something out at the start. We come back to this in @sec:way-too-early.

::: figure fig:way-check-hundred-seconds {fig=p7-09-check-hundred-seconds width=1}
For question 1. The current of a plate in still liquid, with three of its times. You find the missing numbers.
:::

::: check chk:the-current-falls-with-the-root
1. Find the two missing numbers in @fig:way-check-hundred-seconds.
2. You double the concentration. What happens to the current at each time? What happens to the thickness of the layer?
3. How long must you wait until the layer is 1 mm thick? Would you trust the result in a real glass?
4. Two partners have $D$ = 2.8 and 0.7 × 10⁻⁹ m²/s and the same concentration. How do their currents compare after the same time?
:::
