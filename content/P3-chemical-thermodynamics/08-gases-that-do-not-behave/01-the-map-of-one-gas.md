---
title: The Map of One Gas
---

Andrews left tables, so you can look over his shoulder. One line of a table has the pressure on his gauge and the room that the gas takes. Let us plot the lines and see what shape they make.

## A line that goes flat {#sec:fug-flat-line}

@fig:fug-points has five of his series. Each colour is one temperature, and along one colour nothing changes but the turn of the screw.

::: figure fig:fug-points {fig=p3-08-points-of-andrews width=1}
Readings of Andrews at five temperatures. The volume is that of one mole, computed from his own scale. The pressure is the one on his air gauge. The lines only join the points [@andrews1869].
:::

Start on the right of the series at 13.1 °C and walk to the left. The gas gets smaller and the pressure rises. At 48.9 atm the points turn the corner. From there the volume falls from 0.289 to 0.050 L/mol, and on this whole way the pressure rises by a little more than one atmosphere. Then the points turn again and shoot up. At the first corner the tube holds the first dew of liquid. At the second one it holds the last bubble of gas.

What happens between the corners? You press, and the gas gives way. But it does not get denser. A part of it goes over into the liquid, and what is left is as thin as before. More turning gives more liquid and not more pressure. A line of constant pressure where two forms are side by side: that is what the flat piece means.

(Why does the pressure of his points creep up at all? His gas held about one part in 500 of air, and air does not go into the liquid so easily. At the end the bubble is nearly all air. He says so himself.)

Now look at 21.5 °C. The flat piece lies higher and is shorter. At 31.1 °C there is no flat piece any more, only a place where the curve gets tired. At 48.1 °C even this is gone.

## Draw the border {#sec:fug-map}

With tables of today you can fill the gaps. @fig:fug-map is the same picture with smooth values, from equations that are fitted to thousands of measurements [@nistgas2026]. The ends of the flat pieces lie on one curve. We call this curve the *dome*.

::: figure fig:fug-map {fig=p3-08-map-of-carbon-dioxide width=1}
The map of carbon dioxide. Each line is one temperature. Under the dome two forms lie side by side: at the left end of a flat piece is the liquid, at the right end the gas. The dome ends at the critical point [@nistgas2026].
:::

There are four regions, and you can name each of them.

- *Right of the dome, below 31 °C:* gas. A chemist also calls it a vapour here, because pressing is enough to make it liquid.
- *Left of the dome, below 31 °C:* liquid. The lines are steep, for a liquid hardly gives way.
- *Under the dome:* both. No single form of carbon dioxide has this volume. The number on the axis is an average over what is in the tube.
- *Above 31 °C:* one form, and no word fits well.

When the temperature rises, the liquid at the boiling line gets thinner and the gas above it gets denser. At the top of the dome the two have become the same.

::: definition def:fug-critical-point (Critical point) {concept=critical-point lean="none: the name of a state of a substance; the model is physics"}
The **critical point** of a substance is the state in which its liquid and its gas, side by side, become the same. Its temperature $T_\mathrm{c}$, its pressure $p_\mathrm{c}$ and its molar volume $V_\mathrm{c}$ are the critical constants. Above $T_\mathrm{c}$ no pressure makes a border between liquid and gas.
:::

For carbon dioxide the values are $T_\mathrm{c} = 304.13$ K, $p_\mathrm{c} = 73.77$ bar and $V_\mathrm{c} = 0.094$ L/mol [@nistgas2026]. That is 30.98 °C. Andrews wrote 30.92 °C, with a glass tube and a bath of warm water.

And there you have the first half of the answer. At 48 °C he was above the top of the dome. He pressed as hard as before, but there was no roof to go under.

## How much is liquid? {#sec:fug-lever}

Halfway along the flat piece, how much of the carbon dioxide is liquid? One half? Look at @fig:fug-lever before you answer.

::: figure fig:fug-lever {fig=p3-08-lever-on-the-line width=1}
A flat piece at 13.1 °C as a lever. The state of the whole tube stands on the pivot. The longer arm belongs to the smaller share. The volumes are from [@nistgas2026].
:::

::: derivation der:fug-lever (The rule of the lever) {lean="none: two sums over the parts of a tube; the model is physics"}
One mole is in the tube. A share $x$ of it is liquid, and $1-x$ is gas. The liquid has the molar volume $V_\mathrm{l}$ and the gas has $V_\mathrm{g}$. Volumes add up, so
$$ V = x\,V_\mathrm{l} + (1-x)\,V_\mathrm{g}. $$
Take out the brackets, $V = V_\mathrm{g} - x\,(V_\mathrm{g} - V_\mathrm{l})$, and solve for the share:
$$ x = \frac{V_\mathrm{g} - V}{V_\mathrm{g} - V_\mathrm{l}}. $$ {#eq:fug-lever}
Above the line stands the way from $V$ to the *gas* end, and below it the whole flat piece. So the share of the liquid is the arm on the *other* side.

*Two checks.* At $V = V_\mathrm{g}$ the share is 0, at $V = V_\mathrm{l}$ it is 1.
:::

At 13.1 °C the two ends are at 0.293 and 0.0526 L/mol. In the middle, at 0.173, one half of the *molecules* are liquid. But one half of the *tube*? The liquid takes $0.5 \times 0.0526 = 0.026$ L of the 0.173 L, and that is 15 percent. So at halfway you see a small puddle under much gas, and still half of the molecules are in the puddle.

## Around the top {#sec:fug-around}

A dome that ends has a strange consequence. You can walk around it. In @fig:fug-surface the pressure stands as a height over volume and temperature, and the flat pieces lie on a slope that ends at one point.

::: figure fig:fug-surface {fig=p3-08-pvt-surface-3d width=1 interactive=pvt-surface-3d}
Carbon dioxide as a surface. To the right: more room. To the back: warmer. Up: more pressure. The shaded piece is the region where liquid and gas lie side by side. Behind the critical point the surface goes on without it [@nistgas2026].
:::

Take one mole of gas at 21 °C and 50 bar. Warm it to 50 °C. Press it to 150 bar. Then cool it to 21 °C again. @fig:fug-walk shows the way. At the end you have a liquid: dense, hard to press, and if you now lower the pressure, it boils. When did it become one?

::: figure fig:fug-walk {fig=p3-08-walk-around-the-top width=1}
Two ways from gas to liquid. The short way goes over the flat piece, with a border in the tube. The long way goes over the top. On it there is no border at any moment [@nistgas2026].
:::

At no moment. Andrews did this walk, watched the tube all the time, and saw nothing. The gas went over into the liquid by steps that nobody can count. His sentence about it has not aged: "The ordinary gaseous and ordinary liquid states are, in short, only widely separated forms of the same condition of matter" [@andrews1869, page 314].

Here is the second half of the answer. The liquid did not go anywhere. "Liquid" and "gas" are two names for the two ends of a flat piece. Where there is no flat piece, there is no place to change the name.

The same thing can be seen at one volume. An industrial laboratory fills a thick quartz tube with the right amount of carbon dioxide, melts it shut, and warms it behind a steel plate with a window. @fig:fug-border draws what the camera behind the window sees. The surface does not sink and does not rise. It fades.

::: figure fig:fug-border {fig=p3-08-border-that-fades width=1}
A closed tube with 0.094 L for each mole, drawn at three temperatures. The densities under the tubes are those of the two forms. The pressure in it is above 70 bar, so this is a sight for a laboratory with shields and not for a kitchen [@nistgas2026].
:::

Close to the point Andrews saw "moving or flickering striæ throughout its entire mass". A tiny change of pressure or temperature changes the density by much there. So thin and dense regions come and go, and the light goes through them as over a hot road.

::: check chk:fug-map
1. @fig:fug-check-map has four states, A to D. Which one is a gas that pressing is enough to make liquid? In which one do you see a border?
2. A tube at 13.1 °C stands at 0.12 L/mol. Which share of the molecules is liquid? The ends are at 0.293 and 0.0526 L/mol.
3. A steel bottle with carbon dioxide has liquid and gas in it at 20 °C. Somebody lets out a little gas. What does the gauge show after a while, when the bottle has 20 °C again?
4. "Above 31 °C carbon dioxide is always a gas, however hard you press." What would you ask this person?
:::

::: figure fig:fug-check-map {fig=p3-08-check-gas-or-liquid width=0.9}
For @chk:fug-map. The dome of a substance and four states. The upper line is at the critical temperature.
:::

A table is a table. Each point in it had to be measured. Can an equation draw the whole map, with the dome in it? Van der Waals tried, with two constants, four years after Andrews.
