---
title: How G Moves
---

## With the temperature it falls {#sec:gib-g-against-t}

$G$ decides, so it pays to know how it moves. By @eq:gib-slopes the first slope is $-S$. An entropy counted from zero kelvin is never below zero. So the line of $G$ against $T$ falls for each substance, and it gets steeper as the entropy grows.

@fig:gib-g-against-t has water in its three forms at 1 bar. All three lines fall. Ice has the smallest entropy, so its line is the flattest. Steam has the largest, and it dives. At each temperature the lowest line wins, because at constant $T$ and $p$ the substance goes where $G$ is lowest. On the left this is ice, in the middle water, on the right steam.

::: figure fig:gib-g-against-t {fig=p3-06-g-against-t width=1}
$G$ of one mole of water in three forms at 1 bar. The lowest line is the form that you find. The small picture enlarges the crossing at 0 °C, where the two lines meet at a small angle.
:::

This picture explains with one glance why each pure substance melts at a sharp temperature. Two lines cross in a point, and not over a range. It also says why a solid comes first and a gas last when you warm things up. A steeper line can only win on the right. @fig:gib-slope-is-entropy shows the slopes: about 41 J/K for ice at 0 °C, 63 J/K for water at 0 °C, 87 J/K for water at 100 °C and 196 J/K for steam.

::: figure fig:gib-slope-is-entropy {fig=p3-06-slope-is-entropy width=1}
The slopes of the three lines are entropies. The jump from water to steam is five times the jump from ice to water.
:::

## With the pressure it climbs {#sec:gib-g-against-p}

The second slope is $V$, and a volume is always above zero. So $G$ grows with the pressure. For a liquid the volume hardly changes, and the line is straight:

$$ \Delta G = V\,(p_2 - p_1). $$ {#eq:gib-g-liquid}

For an ideal gas the volume is $RT/p$ for one mole. Add up the small steps $RT\,\mathrm{d}p/p$ from $p_1$ to $p_2$, and out comes a logarithm:

$$ \Delta G = RT\ln\frac{p_2}{p_1}. $$ {#eq:gib-g-gas}

::: example ex:gib-press-water (From 1 to 100 bar)
**The border** runs around one mole at 25 °C.

**Liquid water.** Its mean volume between the two pressures is 18.03 cm³. So
$$ \Delta G = \qty{18.03e-6}{}\times99\times10^5 = \qty{178.5}{J} = \qty{0.179}{kJ}. $$

**An ideal gas.** $\Delta G = 8.314\times298.15\times\ln 100 = \qty{11.4}{kJ}$.

The gas gains 64 times as much. At 25 °C this is also the most work that the gas could give on the way back. By @eq:gib-most-work-a that work is $-\Delta A$, and in an ideal gas at one temperature $pV$ stays the same, so $\Delta A = \Delta G$.
:::

@fig:gib-g-against-p shows both curves. The liquid looks flat beside the gas. This is why nobody asks about the pressure when a liquid or a solid reacts, and everybody asks when a gas does.

::: figure fig:gib-g-against-p {fig=p3-06-g-against-p width=1}
The growth of $G$ with the pressure for one mole of an ideal gas and one mole of liquid water at 25 °C. The slope is the volume: large and shrinking for the gas, small and constant for the liquid.
:::

A logarithm asks for the ratio. From 1 to 10 bar, from 10 to 100 or from 0.01 to 0.1, each time $G$ grows by the same amount, $RT\ln10 = 5.71$ kJ at 25 °C. @fig:gib-ten-times-the-pressure is a staircase of such steps. You will meet the 5.71 kJ again: it is the price of a factor of 10 everywhere in chemistry, also in an equilibrium constant.

::: figure fig:gib-ten-times-the-pressure {fig=p3-06-ten-times-the-pressure width=1}
Ten times the pressure costs 5.71 kJ for one mole of a gas at 25 °C, wherever you start.
:::

## Pressure can move a crossing {#sec:gib-crossing}

Press on ice and water at −1 °C. At 1 bar the ice has the lower $G$, by 22 J for a mole. Both lines go up with the pressure. But ice has the larger volume, 19.65 against 18.02 cm³, so its line climbs faster. At some pressure the water has caught up, and the ice melts, although it is below zero. @exr:gib-pressed-ice lets you compute it. For most substances the solid has the *smaller* volume, and pressure keeps it solid. Chapter 9 makes a map of all such crossings.

## The slope of G over T is a heat {#sec:gib-gibbs-helmholtz}

There is one more slope, and it is the most used of all. Reactions are often measured at several temperatures, each time with one $\Delta G$. Is the heat of the reaction hidden in them?

::: derivation der:gib-gibbs-helmholtz (A heat without a calorimeter)
Divide $G$ by $T$ and ask for the slope with $T$ at constant pressure:
$$ \frac{\partial}{\partial T}\left(\frac{G}{T}\right)_p = \frac1T\left(\frac{\partial G}{\partial T}\right)_p - \frac{G}{T^2} = -\frac{S}{T} - \frac{G}{T^2} = -\frac{TS + G}{T^2} = -\frac{H}{T^2}. $$
A small step of $1/T$ is $-\mathrm{d}T/T^2$. So the minus sign and the $T^2$ go away when we use $1/T$ as the axis:
$$ \left(\frac{\partial (G/T)}{\partial (1/T)}\right)_p = H. $$ {#eq:gib-gibbs-helmholtz}
It holds for each substance, so it holds for a difference too: the slope of $\Delta G/T$ against $1/T$ is $\Delta H$.
:::

::: lean der:gib-gibbs-helmholtz
**A computer checked this.** Lean checked both forms, the slope of $G/T$ with $T$ and the slope with $1/T$, at constant pressure and for each temperature above zero. Two things went in: the slope of $G$ with $T$ is $-S$, and $H = G + TS$.
:::

This is the equation of Gibbs and Helmholtz. Try it on water that evaporates. Water stands still beside its vapour when both have the same $G$. Then $\Delta G^\circ$ of the vapour at 1 bar is only the climb from the vapour pressure $p$ up to 1 bar, $\Delta G^\circ = RT\ln(\qty{1}{bar}/p)$. So a pressure gauge measures $\Delta G^\circ/T$.

::: example ex:gib-vapour (A pressure gauge finds a heat)
**The border** runs around one mole of water that becomes vapour. The vapour pressure is 31.70 mbar at 25 °C and 385.97 mbar at 75 °C [@iapws1992].

**Two values.** Compute $\Delta G^\circ/T$. At 25 °C it is $8.314\times\ln(1/0.03170) = 28.70$ J/K, and at 75 °C it is $8.314\times\ln(1/0.38597) = 7.91$ J/K.

**The slope.** $1/T$ is 3.3540 and 2.8723 in units of $10^{-3}$ K⁻¹. So the slope is
$$ \frac{\qty{28.70}{} - \qty{7.91}{}}{(\qty{3.3540}{}-\qty{2.8723}{})\times10^{-3}} = \qty{43.2}{kJ/mol}, $$
and this is $\Delta H^\circ$. A calorimeter finds 44.0 kJ/mol at 25 °C and 40.7 kJ/mol at 100 °C (@chk:gibbs has the first). Our line runs between the two, and so does its slope. No heat was measured here.
:::

@fig:gib-g-over-t has five such points. In Chapter 13 the same slope tells a chemist whether warmth helps a reaction, and in volume P7 a voltmeter takes the place of the gauge.

::: figure fig:gib-g-over-t {fig=p3-06-g-over-t width=1}
Water and its vapour from 0 to 100 °C. The points come from vapour pressures. Their slope is the heat of evaporation. The line is nearly straight, because this heat changes by only a tenth on the way.
:::

::: check chk:gib-moves
1. In @fig:gib-check-lines three lines of $G$ against $T$ belong to one substance. Which line is the gas? Between which temperatures is the liquid stable?
2. Ten times the pressure costs 5.71 kJ at 25 °C. What does a thousand times cost?
3. Why do diamonds form far down in the Earth? Diamond has the smaller volume.
4. A line of $\Delta G/T$ against $1/T$ falls to the right. Does the change give heat or take it?
:::

::: figure fig:gib-check-lines {fig=p3-06-check-lines width=0.85}
Three lines of one substance, for the check above.
:::
