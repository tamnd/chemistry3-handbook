---
title: A small wave
---

Think of a friend on a swing. You push gently, again and again, and the swing answers with the same beat. But its highest point does not come at the moment of your push. It comes later. To describe the answer you need two things: how large it is, and how far it is out of step.

## Two waves, two numbers {#sec:imp-two-waves}

We do this with an electrode. It rests at its potential. Now an instrument adds a small wave to the potential, and it writes down the current.
$$ \Delta E(t) = E_1\cos(\omega t), \qquad j(t) = j_1\cos(\omega t + \varphi). $$ {#eq:imp-two-waves}
Here $E_1$ and $j_1$ are the heights of the two waves. We write $\omega = 2\pi\nu$, where $\nu$ is the frequency in hertz. The angle $\varphi$ says how far the current is *ahead* of the voltage. A whole swing is 360°.

::: figure fig:imp-wave-and-late-wave {fig=p7-11-wave-and-late-wave width=1}
One measurement in three views. Left: the electrode with its layer, and the instrument that sends the wave. Middle: the voltage and the current in time. The current reaches its top first. Right: the same two waves as one point. Its distance from the corner is the ratio of the heights, and its angle is the angle between the waves. Computed.
:::

Do not be surprised that the current comes first. A layer takes the most charge at the moment when the voltage *changes* fastest, and that is when it goes through zero. At the top of the voltage nothing changes for a moment, and the current into the layer is already back at zero.

::: example ex:imp-one-point (From two waves to one point)
A wave of 5.0 mV with 310 swings in a second goes to an electrode. The current has a height of 0.227 mA/cm², and its top comes 0.32 ms before the top of the voltage. What is the ratio, and what is the angle?

*Solution.* The ratio of the heights is $5.0\ \text{mV}/(0.227\ \text{mA/cm}^2) = 22.0$ ohm cm², or $2.20\times10^{-3}$ ohm m². One swing lasts $1/310 = 3.23$ ms. The current is ahead by $0.32/3.23 \times 360 = 36$ degrees.

*Compare.* With direct current this electrode has 30.7 ohm cm². So it lets the wave through more easily. We will see why.
:::

## One arrow for both {#sec:imp-one-arrow}

Two numbers for each frequency, a length and an angle: that is an arrow. In Volume F1 a whole tone became one arrow that turns, see @eq:wav-turning-tone. Here we have two tones, and both arrows turn at the same pace. So the picture of the two turns as a whole, and one thing in it stays the same: their *ratio*.

::: definition def:imp-impedance (Impedance) {lean="none: a definition"}
Write the small wave of the voltage and the wave of the current as turning arrows, $E_1\mathrm{e}^{\mathrm{i}\omega t}$ and $j_1\mathrm{e}^{\mathrm{i}(\omega t+\varphi)}$. Their ratio is the **electrochemical impedance** of the electrode at this frequency,
$$ Z(\omega) = \frac{E_1\,\mathrm{e}^{\mathrm{i}\omega t}}{j_1\,\mathrm{e}^{\mathrm{i}(\omega t+\varphi)}} = \frac{E_1}{j_1}\,\mathrm{e}^{-\mathrm{i}\varphi} = Z' + \mathrm{i}Z''. $$ {#eq:imp-impedance}
:::

The time has dropped out. That is the whole trick. $Z$ is a resistance that also knows about being out of step. For one square centimetre its unit is ohm cm². For a whole cell we divide the voltage by the current $I$ and get ohm.

::: figure fig:imp-turn-the-pointer {fig=p7-11-turn-the-pointer width=1 interactive=turn-the-pointer}
Two arrows turn at the same pace, and their level shadows are the two waves. The angle between the arrows never changes. That is why one arrow for the ratio is enough. Computed for the electrode of @ex:imp-one-point.
:::

The two shadows of the arrow $Z$ have names. $Z'$ is the *real part*. It belongs to the share of the current that is in step with the voltage. $Z''$ is the *imaginary part*. It belongs to the share that is a quarter of a swing away. Both are read from an instrument, in ohm. If "imaginary" troubles you, look at @fig:wav-ghost once more.

When the current is ahead, the minus in @eq:imp-impedance makes $Z''$ negative. Nearly every electrode does this. So chemists plot $-Z''$ upward, and the curves stand on the axis and do not hang from it.

::: figure fig:imp-minus-on-the-axis {fig=p7-11-minus-on-the-axis width=1}
Which way a point lies, and what it says. In books on circuits the axis is the other way round, so look at the label before you read a curve.
:::

One more rule for the graph: both axes have the *same scale*. Otherwise a half circle looks like an egg, and 45° looks like something else. A curve of such points, one for each frequency, is called a [Nyquist plot]{.idx}. We say "spectrum".

## Small enough {#sec:imp-small-enough}

Why a *small* wave? Because the ratio should belong to the electrode and not to our wave. The current through the border goes with $\mathrm{e}^{\alpha f\eta}$, and that is a bent curve. A small piece of a bent curve is as good as straight. On a straight line twice the push gives twice the answer, and a clean wave gives a clean wave.

::: figure fig:imp-small-enough {fig=p7-11-small-enough width=1}
The curve of Butler and Volmer, and three waves that swing on it. The small one sees a line. The large one sees the bend, and its answer is no longer a clean wave. Computed with $\alpha = 0.5$ and without a layer.
:::

How small is small? We put a clean wave into the equation of Butler and Volmer and looked for the wave of the same frequency in the answer. With a height of 10 mV it is 0.5 percent larger than on the straight line. With 50 mV it is 12 percent larger, and with 100 mV 55 percent. So 5 or 10 mV are a good choice. You can also test it without any theory. Send half the height. If $Z$ stays the same, the wave was small enough.

## Three parts {#sec:imp-three-parts}

Now we need to know what the simple parts of an electrode answer. There are only two of them, and one rule for putting them in a row.

::: law law:imp-three-parts (Resistor, layer, and both in a row) {lean="none: the law of Ohm, the law of a capacitor, and a sum of voltages"}
$$ Z_R = R, \qquad Z_C = \frac{1}{\mathrm{i}\omega C}, \qquad Z_\text{row} = Z_1 + Z_2. $$ {#eq:imp-three-parts}
*It holds* for a small wave, when $R$ and $C$ do not change with the frequency.
:::

*The resistor.* The current is $\Delta E/R$ at each moment, so the two waves are in step. The arrow lies on the level axis, at the same place for each frequency.

*The layer.* It takes the charge $C\,\Delta E$ for each square centimetre. The current is the slope of this charge in time. The slope of a turning arrow is the arrow itself, a quarter turn ahead and $\omega$ times as long (@sec:wav-euler). So $j = \mathrm{i}\omega C\,\Delta E$, and the ratio is $1/(\mathrm{i}\omega C)$. A fast wave finds the layer an open door, and a slow wave finds it a wall. The arrow of $-Z''$ points straight up, with the length $1/(\omega C)$.

*In a row.* One current goes through both parts, and the voltages add. So the arrows add, foot to tip.

::: example ex:imp-a-row (Liquid and layer in a row)
A metal on which nothing reacts has 20 µF/cm². The liquid in front of it has 5.0 ohm cm². What is $Z$ at 1000 Hz and at 10 Hz?

*Solution.* At 1000 Hz, $\omega C = 6283 \times 2.0\times10^{-5} = 0.126$, so the layer has $1/0.126 = 8.0$ ohm cm². The point is at $Z' = 5.0$ and $-Z'' = 8.0$. At 10 Hz the layer has a hundred times as much, 796 ohm cm², and the point is at 5.0 and 796.

*So* the spectrum is a line that stands upright on the axis at 5.0. It never comes back down. A metal on which nothing reacts shows no arc.
:::

::: figure fig:imp-check-two-waves {fig=p7-11-check-two-waves width=1}
Three pairs of waves for the questions below. The solid line is the voltage, and the broken line is the current. Computed.
:::

::: check chk:a-small-wave
1. In @fig:imp-check-two-waves, which pair belongs to a resistor, which to a layer, and which to both in a row?
2. A point lies at $Z' = 30$ and $-Z'' = 40$ ohm cm². How long is the arrow? What height has the current for a wave of 5 mV? Is it ahead or behind?
3. You double the frequency. What happens to the arrow of a resistor, and what to the arrow of a layer?
4. Somebody sends a wave of 80 mV. What would you ask before you believe the point?
:::
