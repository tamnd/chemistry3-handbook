---
title: A Push Through a Wall
---

On the road the ice was the place that the salt could not enter. Now take the ice away and put a wall there. Water passes through it and sugar does not. Pure water stands on one side, sugar water on the other. What happens?

## A wall that sugar cannot pass {#sec:osm-wall}

Such walls exist. The skin of a cell is one, and factories make sheets of plastic that do the same. A wall that lets the solvent through and holds the solute back is called [semipermeable]{.idx}. It plays the part that the ice played before: only water can go to the other side.

@fig:osm-tube shows the test. A tube is bent to a U, and the wall sits at the bottom. At the start the two levels are the same. After some hours the sugar side stands higher. Water has gone through the wall *into* the sugar water. This passage of a solvent through such a wall is called [osmosis]{.idx}.

::: figure fig:osm-tube {fig=p3-11-wall-with-holes width=0.95}
Water on the left, sugar water on the right, and a wall between them that lets only water pass. Left picture: the start. Right picture: the end.
:::

You know the reason already. By @eq:osm-activity-of-water the water on the sugar side has the lower $\mu$. Water goes from the higher to the lower $\mu$ (@sec:pot-downhill). The sugar has a slope too, and it points to the left. But the wall does not let the sugar pass.

In @fig:osm-box you look at this from nearer. Look at the wall. Water passes in *both* directions all the time. On the sugar side fewer of the particles that hit the wall are water, so fewer go back. The difference is the flow that you see in the tube.

::: figure fig:osm-box {fig=p3-11-osmosis-in-box-3d width=0.9 interactive=p3-osmosis-in-box}
A box with a wall in the middle. Water molecules pass through the gaps, and sugar molecules are too large. Turn the box in the moving figure and count what passes. The sizes are not to scale.
:::

*But wait.* Do not take the drawing for the whole truth about real walls. In some of them the water runs through narrow channels. In others it dissolves in the wall and wanders through. The end of the flow does not depend on this. For the end we need only two things: water can pass, and sugar cannot. How *fast* the levels move does depend on the wall, and thermodynamics cannot tell it.

## Why does it stop? {#sec:osm-stop}

The sugar cannot leave its side. So the left side stays pure, and the right side never does. The two strengths cannot become equal, however long you wait. And yet the flow in the tube comes to an end. What else has changed?

The level on the right has risen. The water there is now under a higher pressure, and pressure lifts $\mu$. By @eq:pot-dmu-dp one mole gains $V_\mathrm{m}\,\Delta p$. So the sugar pulls $\mu$ of the water down, and the pressure pushes it up again. When the two are equal in size, the water has the same $\mu$ on both sides (@fig:osm-level). It is the balance that ends the flow, and not equal amounts.

::: figure fig:osm-level {fig=p3-11-why-the-level-rises width=1}
The chemical potential of the water on both sides, at the start and at the end. Sugar lowers it, and the pressure of the higher column brings it back.
:::

You could also have pressed at once. Put a piston on the sugar side and push just so hard that no water moves. This push has a name.

::: definition def:osm-osmotic-pressure (Osmotic pressure) {lean="none: a definition, with nothing to prove"}
The **osmotic pressure** $\Pi$ of a solution is the extra pressure that must stand on the solution for balance. In balance the solvent in it has the same $\mu$ as the pure solvent at the same temperature.
:::

Mind the name. A bottle of sugar water does not press on its glass with this pressure. $\Pi$ is not a pressure that is *in* the solution. It is the pressure that you would have to add at a wall with pure water behind it.

## How large is it? {#sec:osm-how-large}

::: derivation der:osm-van-t-hoff (The osmotic pressure) {lean="none: a balance of two potentials, then two approximations"}
*What we look for:* the extra pressure $\Pi$ on the solution at which water on both sides has the same $\mu$.

*Step 1. The two sides.* On the left is pure water at the pressure $p$, with $\mu_\mathrm{w}^*(p)$. On the right is the solution at the pressure $p + \Pi$. Its water has $\mu_\mathrm{w}^*(p + \Pi) + RT\ln a_\mathrm{w}$.

*Step 2. Balance.* In balance the two are equal:
$$ \mu_\mathrm{w}^*(p) = \mu_\mathrm{w}^*(p + \Pi) + RT\ln a_\mathrm{w}. $$

*Step 3. What the pressure does.* From $\mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p$ (@eq:pot-dmu-dp), with $V_\mathrm{m}$ constant because water hardly yields to pressure:
$$ \mu_\mathrm{w}^*(p + \Pi) - \mu_\mathrm{w}^*(p) = V_\mathrm{m}\,\Pi. $$

*Step 4. Put it into step 2.*
$$ V_\mathrm{m}\,\Pi = -RT\ln a_\mathrm{w}. $$ {#eq:osm-pi-exact}

*Step 5. Make it thin.* In a thin solution $-\ln a_\mathrm{w} \approx x \approx n_\mathrm{B}/n_\mathrm{w}$, where $n_\mathrm{B}$ counts all dissolved particles. And $n_\mathrm{w} V_\mathrm{m}$ is nearly the volume $V$ of the solution. So
$$ \Pi V = n_\mathrm{B} R T, \qquad \text{or} \qquad \Pi = c\,R\,T, $$ {#eq:osm-van-t-hoff}
with $c = n_\mathrm{B}/V$.
:::

Step 4 needs water that does not yield, and this costs almost nothing up to 100 bar. Step 5 needs a thin solution. @fig:osm-pressure-mu draws step 4: a straight line that climbs and meets the gap that sugar has made.

::: figure fig:osm-pressure-mu {fig=p3-11-pressure-raises-mu width=0.95}
The chemical potential of water in sugar water against the extra pressure. The line climbs by 1.8 J/mol for each bar. Where it reaches the height of pure water, the pressure is $\Pi$.
:::

Put in small numbers. Take 10 g of sugar in 1 L of water at 20 °C. This is 0.029 mol/L, and $\Pi = cRT = \qty{0.71}{bar}$. A column of water with this pressure at its foot is 7.3 m high! The tube of @fig:osm-tube would have to be as high as a house. One percent of sugar lowers the freezing point by 0.05 K, and nobody would notice. At a wall it does this. Of all four colligative properties the osmotic pressure is by far the largest effect, and so it can weigh molecules that are too heavy for the ice.

## Is the sugar a gas? {#sec:osm-like-a-gas}

Look at @eq:osm-van-t-hoff again. It is the gas law, letter for letter. Jacobus van 't Hoff saw this in the 1880s. He took the pressures that the botanist Wilhelm Pfeffer had measured in 1877 with cane sugar in small clay cells. A 1 percent solution gave 0.664 atm at 6.8 °C and 0.716 atm at 32 °C. As many molecules of a gas in the same volume would have 0.665 and 0.725 atm [@vanthoff1887].

::: figure fig:osm-gas-rule {fig=p3-11-rule-that-looks-like-a-gas width=1}
The same equation twice. What is alike, and what is not.
:::

So is the sugar a gas in the water? @fig:osm-gas-rule puts the two side by side. The formula is the same for one reason: both come from the $RT\ln$ of thin matter. In a gas a molecule meets nothing between two hits. In the water a sugar molecule is hit by water without a pause. And the wall feels no such pressure when there is the same solution on both sides. The likeness is one of counting, and it ends when the solution gets strong.

## Where the rule fails {#sec:osm-morse-test}

How strong is too strong? Harmon Northrop Morse and his co-workers in Baltimore measured the osmotic pressure of cane sugar for years. Their table of 1914 has ten strengths, from 0.1 to 1.0 mol in 1 kg of water, and twelve temperatures from 0 to 80 °C [@morse1914].

::: example ex:osm-morse (One mole of sugar in a kilogram of water)
Morse read 27.05 atm at 25 °C. What do our formulas say?

*The thin rule.* The solution has a volume of 1.207 L, so $c = 0.829$ mol/L, and $cRT = \qty{20.3}{atm}$. This is a quarter too small.

*The mole fraction.* Go one step back to @eq:osm-pi-exact and take $a_\mathrm{w} = 1 - x$. With $x = 1/(1 + 55.51) = 0.0177$:
$$ \Pi = -\frac{RT}{V_\mathrm{m}}\ln(1 - x) = \qty{1354}{atm} \times \qty{0.01786}{} = \qty{24.2}{atm}. $$
Better, and still 11 percent too small.

*The freezing point.* The same workers froze such a solution and found a lowering of 2.066 K. Ice tells the activity, $\ln a_\mathrm{w} = -0.02003$ (@eq:osm-freezing-exact, with the heat of melting at this temperature). Then
$$ \Pi = \qty{1354}{atm} \times \qty{0.02003}{} = \qty{27.1}{atm}. $$

*What does this tell you?* A thermometer in ice water and a clay cell with a pressure gauge are two different machines. They agree within 0.3 percent, if you leave out all rules about thin solutions and use $\mu$. (We used the activity at −2 °C for 25 °C. For sugar it changes little.)
:::

@fig:osm-morse has all ten strengths at 25 °C. At 0.1 mol/kg the rule $cRT$ is 9 percent low, at 1 mol/kg 25 percent. Sugar holds water, and in a strong solution less of it is free. In @lab:osm-morse you work with the whole table. It also has a surprise at 80 °C.

::: figure fig:osm-morse {fig=p3-11-morse-points width=0.95}
The osmotic pressure of cane sugar at 25 °C. Dots: measured [@morse1914]. The lines are the thin rule, the formula with the mole fraction, and the pressures from freezing points.
:::

::: check chk:osm-which-way
@fig:osm-check-which-way has three tubes. In each of them a wall that lets only water pass separates two liquids. The levels are equal at the start.

1. In which tube does the right level rise, in which one does it fall, and in which one does it stay?
2. In tube A the right side gets a piston. With how much pressure must you press at 20 °C so that nothing moves?
3. The sugar in tube B is replaced by the same *mass* of a sugar with molecules that are half as heavy. What changes?
:::

::: figure fig:osm-check-which-way {fig=p3-11-check-which-way width=1}
For @chk:osm-which-way. The strengths are in moles for one litre.
:::
