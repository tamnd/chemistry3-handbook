---
title: Oxygen through a wall
---

In 1897 Walther Nernst built a lamp with a glowing rod out of an oxide. It was zirconium oxide with some yttrium oxide in it. The rod did not conduct in the cold, so a second wire had to heat it first. Then it conducted, became white-hot, and gave a good light in open air [@wikipedianernstlamp2026]. By now you can say what walked in it.

## Gaps for oxygen {#sec:hop-gaps-zirconia}

The guest brings the empty places, one for each pair of yttrium ions (@sec:fex-zirconia). They sit where oxide ions should be. So an oxide ion beside a gap can hop into it. The step is short, half an edge of the cell, 258 pm.

On its way the oxide ion passes between two metal ions. How high this hill is depends on which metals they are. A computation gave 0.71 eV between two zirconium ions, 1.21 eV with one yttrium ion, and 1.94 eV with two [@good2011]. An yttrium ion is larger than a zirconium ion, and it makes the window narrow.

Now you see a conflict. More yttrium means more gaps, but also more closed windows. So there must be a best mixture. In the computation it lies between 8 and 15 mole percent of $\ce{Y2O3}$ [@good2011]. More guests than this make the solid worse, not better.

Between two zirconium ions at 1000 K a gap hops $3 \times 10^9$ times in a second. With 3.7 percent of empty places the law gives about 0.5 S/m. This is not a fast ion conductor like silver iodide. It is useful because the ions are the ones we care about, and because electrons cannot follow.

## A voltage from two pressures {#sec:hop-voltage}

Put a wall of this ceramic between two gases, one with much oxygen and one with little. A thin porous layer of platinum lies on each side. Oxygen wants to go to the side with less of it. But the wall lets only oxide ions through, so on one side each molecule has to pick up four electrons first:
$$ \begin{aligned} &\text{side 1, much oxygen:} & \ce{O2} + 4\,\mathrm{e^-} &\rightarrow 2\,\ce{O^{2-}} , \\ &\text{side 2, little oxygen:} & 2\,\ce{O^{2-}} &\rightarrow \ce{O2} + 4\,\mathrm{e^-} . \end{aligned} $$ {#eq:hop-two-sides}

The electrons are left behind on side 2, and they are missing on side 1. A voltage builds up. It grows until it holds the oxygen back.

::: figure fig:hop-through {fig=m2-11-oxygen-through-gaps width=1}
A wall between two gases. Oxide ions hop to the right. The electrons cannot go through the wall, so they have to take the wire.
:::

How large is the voltage? The whole process moves oxygen from the pressure $p_1$ to the pressure $p_2$, and four electrons go through the wire for each molecule. Both sides have the same reaction, so $E^\circ$ is zero. The quotient is $p_2/p_1$. The law of Nernst (@law:ele-nernst) then gives
$$ E = \frac{RT}{4F}\ln\frac{p_1}{p_2} . $$ {#eq:hop-sensor}
There is no property of zirconia in it. The solid only has to let the ions through, and nothing else.

::: example ex:hop-sensor (Air on one side)
*A wall is at 1000 K. On one side there is air with 21 percent of oxygen, and on the other side a gas with 1 percent, both at 1 bar. Find the voltage.*

*The factor.* $RT/4F = 8.314 \times 1000/(4 \times 96485) = \qty{0.02154}{V}$.

*The ratio.* $\ln(0.21/0.01) = 3.045$.

*The voltage.* $E = 0.02154 \times 3.045 = \qty{0.0656}{V}$, or 65.6 mV.

*Look back.* Each factor of ten in the pressure gives 49.6 mV. This is less than the 59 mV that you know, although it is hot, because four electrons share the work. And when both sides have air, the voltage is zero.
:::

::: figure fig:hop-airs {fig=m2-11-voltage-from-two-airs width=1}
The voltage against air at two temperatures. The axis runs over twenty powers of ten.
:::

Look how far @fig:hop-airs goes. At $10^{-15}$ bar there are only a few thousand oxygen molecules in a cubic centimetre, and the wall still gives a clear number, 0.71 V. A balance could never do this. But it is honest to ask what so small a pressure means. At the hot platinum the oxygen is in balance with carbon monoxide and carbon dioxide, and there is plenty of these. They fix the voltage, and the pressure of oxygen is a way to say it.

## The finger in the exhaust {#sec:hop-car}

Most cars with a petrol engine have such a wall. It is a small ceramic finger, closed at the end, and it stands in the exhaust pipe. The gas is outside, and air is inside [@wikipediaoxygensensor2026].

::: figure fig:hop-car {fig=m2-11-sensor-in-a-car width=1}
The oxygen sensor of a car, cut open in a drawing. Not to scale.
:::

Why does a car measure oxygen? The catalyst behind the engine has to do two things. It burns carbon monoxide, and this needs oxygen. It also takes the oxygen away from nitrogen oxides, and this goes only when there is little. Both work together only when fuel and air fit exactly. So a computer reads the voltage many times in a minute. At 0.2 V there is too much air, and it adds fuel. At 0.8 V there is too much fuel, and it takes some away. The aim is near 0.45 V [@wikipediaoxygensensor2026].

Between 0.2 and 0.8 V the pressure of oxygen changes by twelve powers of ten, while the engine gets only a little more fuel. This is why the sensor is like a switch, and why it is so good at finding the right mixture. The first car had one in 1976.

The finger works from about 316 °C on [@wikipediaoxygensensor2026]. You know the reason. In the cold the hill is too high, and the wall is a wall.

::: check chk:hop-no-electrons
1. What would the meter show if the wall let electrons through as easily as oxide ions?
2. The gas on side 2 gets ten times less oxygen. By how much does the voltage change at 1000 K?
3. Somebody makes the wall twice as thick. Does the voltage change, when no current flows?
4. Which side in @fig:hop-through is the plus side, and why?
:::
