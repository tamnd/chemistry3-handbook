---
title: Half a circle
---

At most electrodes something does react. Then charge has two ways to get rid of itself at the border, and a wave can take both at once.

## Two ways over the border {#sec:imp-two-ways}

An electron comes to the skin of the metal. It can stay there, and an ion comes to stand in front of it. Then the layer has become a little fuller, and nothing has reacted. Or the electron crosses, and a partner in the liquid takes it. The first way is the layer with $C_\mathrm{d}$. The second is the step with $R_\mathrm{ct}$.

::: figure fig:imp-two-ways-over-the-border {fig=p7-11-two-ways-over-the-border width=1}
The two ways at the border, and the same thing as a circuit. The layer and the step lie side by side, because both have the same voltage across them. The liquid lies in front of both, because each charge has to pass it.
:::

The two are not in a row. They lie *side by side*. Both feel the same voltage, and their *currents* add:
$$ j = \frac{\Delta E}{R_\mathrm{ct}} + \mathrm{i}\omega C_\mathrm{d}\,\Delta E, \qquad\text{so}\qquad \frac{1}{Z_\text{both}} = \frac{1}{R_\mathrm{ct}} + \mathrm{i}\omega C_\mathrm{d}. $$ {#eq:imp-side-by-side}

::: figure fig:imp-fast-and-slow-wave {fig=p7-11-fast-and-slow-wave width=1}
Where twelve charges go. In a fast wave nearly all of them fill the layer and empty it again, and hardly one crosses. In a slow wave the layer is soon full, and nearly all of them cross. At one frequency the two ways take equally much. We share the twelve like the heights of the two currents, computed for 3400, 310 and 28 Hz. The places of the ions are drawn by us.
:::

The layer is a door that is open for fast waves and closed for slow ones. The step does not care. So a fast wave sees only the liquid, and a slow wave sees the liquid and the step.

## The curve between {#sec:imp-the-curve}

::: derivation der:imp-half-circle (The half circle) {lean="none: algebra with complex numbers; that the curve is a circle is an exercise"}
*Both ways.* Turn @eq:imp-side-by-side over and multiply above and below by $R_\mathrm{ct}$:
$$ Z_\text{both} = \frac{R_\mathrm{ct}}{1 + \mathrm{i}\omega R_\mathrm{ct}C_\mathrm{d}}. $$

*The liquid in front.* It is in a row with both, so its resistance is added:
$$ Z = R_\mathrm{s} + \frac{R_\mathrm{ct}}{1 + \mathrm{i}x}, \qquad x = \omega R_\mathrm{ct}C_\mathrm{d}. $$ {#eq:imp-circle}

*Its two shadows.* Multiply above and below by $1 - \mathrm{i}x$. The lower side becomes $1 + x^2$, and
$$ Z' = R_\mathrm{s} + \frac{R_\mathrm{ct}}{1+x^2}, \qquad -Z'' = \frac{R_\mathrm{ct}\,x}{1+x^2}. $$ {#eq:imp-shadows}

*Its ends and its top.* For a fast wave $x$ is large, and the point is at $R_\mathrm{s}$. For a slow wave $x$ is close to zero, and the point is at $R_\mathrm{s} + R_\mathrm{ct}$. The fraction $x/(1+x^2)$ is largest for $x = 1$, where it is one half. So the top has the height $\tfrac12R_\mathrm{ct}$, above the middle, at
$$ \omega_\text{top}\,R_\mathrm{ct}\,C_\mathrm{d} = 1. $$ {#eq:imp-top}
:::

You have met this curve before. The line of a fading tone in Volume F1 has the same two shadows, see @eq:wav-two-parts. There, too, something died away with one time.

Do not believe that it is a circle because we say so. Take five frequencies and draw.

::: figure fig:imp-half-circle-by-hand {fig=p7-11-half-circle-by-hand width=1}
Five frequencies, five points. For $R_\mathrm{s} = 5.0$ and $R_\mathrm{ct} = 25.7$ ohm cm² and a layer of 20 µF/cm². The distance of each point from the middle of the base is 12.85, so all of them lie on one circle. Computed from @eq:imp-shadows.
:::

The general reason is short, and @exr:imp-is-it-a-circle asks you for it.

::: figure fig:imp-walk-the-half-circle {fig=p7-11-walk-the-half-circle width=1 interactive=walk-the-half-circle}
The point walks along the half circle when you change the frequency. From 31 to 3100 Hz it goes nearly the whole way. A hundred times slower or faster than that, it hardly moves. Computed.
:::

## Three numbers from one arc {#sec:imp-read-the-circle}

::: figure fig:imp-read-the-circle {fig=p7-11-read-the-circle width=1}
How to read a half circle. The left crossing is the resistance of the liquid. The width of the base is the resistance of the step. The frequency at the top gives the layer.
:::

The frequency is not on the axes. You have to ask the table, or the picture writes it beside a few points. An arc without a single frequency gives you two numbers and not three.

::: example ex:imp-top (Where the top lies)
An electrode has an exchange current density of 1.0 mA/cm², so $R_\mathrm{ct} = 25.7$ ohm cm². Its layer has 20 µF/cm². Where is the top, and how high is it? And what if the step is ten times slower?

*Solution.* In SI units $R_\mathrm{ct}C_\mathrm{d} = 2.57\times10^{-3}\times0.20 = 5.14\times10^{-4}$ s. So $\omega_\text{top} = 1946\ \text{s}^{-1}$, and $\nu_\text{top} = 1946/2\pi = \qty{310}{Hz}$. The top is 12.85 ohm cm² high.

With $j_0 = 0.10$ mA/cm² the arc is ten times as large, 257 ohm cm² wide, and its top is at 31 Hz. A slow step makes a *large* arc at *low* frequencies.
:::

::: derivation der:imp-from-butler-volmer (From the width to the exchange current) {lean="none: one line from the equation of Butler and Volmer"}
Close to rest Chapter 7 cut the equation of Butler and Volmer after its first term and found $j = j_0F\eta/(RT)$. The wave is small, so this is all that we need. The ratio $\eta/j$ is the width of the arc:
$$ R_\mathrm{ct} = \frac{RT}{Fj_0}, \qquad j_0 = \frac{\qty{25.7}{mV}}{R_\mathrm{ct}}\ \text{at 25 °C}. $$ {#eq:imp-exchange}
It holds for a step of one electron, and for a wave around the potential of rest.
:::

::: figure fig:imp-three-exchange-currents {fig=p7-11-three-exchange-currents width=1}
Three electrodes with the same layer and three exchange currents, on one scale. The curve for 0.25 mA/cm² is four times as wide as the one for 1 mA/cm², and its top lies at a quarter of the frequency. Computed.
:::

Here is the reason why people like this method. The arc puts the step and the liquid into two different places. With direct current you read only their sum. And you get $j_0$ while the electrode stays at rest, give or take five millivolts.

## The same points in another dress {#sec:imp-other-dress}

Some papers do not hide the frequency. They plot the length of the arrow and its angle against $\nu$. It is called a [Bode plot]{.idx}.

::: figure fig:imp-same-data-two-graphs {fig=p7-11-same-data-two-graphs width=1}
The same nine points, twice. Left: the half circle. Right: length and angle against the frequency. The largest angle is *not* at the frequency of the top. Computed.
:::

Look at the right side. Both ends are flat, and there the electrode is a mere resistor, a small one for fast waves and a large one for slow waves. Between them the layer opens. The angle is largest at 768 Hz, and the top of the arc is at 310 Hz. The arrow starts at the corner of the graph and not at the middle of the circle, so the steepest arrow does not go to the top.

## Your prediction {#sec:imp-double-area}

You joined two equal electrodes with a wire. Both ways over the border are now twice as wide. Twice as many partners can react, so in ohm the resistance of the step is *half* as large. The liquid has also got a broader way. We suppose that its resistance is halved as well, as it is when each electrode has its own liquid in front of it. So the whole curve shrinks to one half. The letter is B.

And the top? The resistance is halved, but the layer is doubled. In @eq:imp-top the two factors cancel. *The top keeps its frequency.* If you multiply each $Z$ by its area, the two curves lie on each other.

::: figure fig:imp-check-double-area {fig=p7-11-check-double-area width=1}
Three half circles in ohm for the questions below. Two of them come from the same metal in the same liquid. Computed.
:::

This gives you a useful test. A change of the area, a scratch or a gas bubble that covers a part, moves the size and not the frequency. A change of the *step* moves both.

::: check chk:half-a-circle
1. Two of the three curves in @fig:imp-check-double-area come from the same metal in the same liquid. Which two, and what is different between them?
2. An arc is 100 ohm cm² wide, with its top at 80 Hz. How large is the layer, and how large is the exchange current density?
3. A paper shows an arc without any frequency. Which of the three numbers can you not get?
4. You add much more salt that does not react. Which part of the curve moves first, and in which direction?
:::
