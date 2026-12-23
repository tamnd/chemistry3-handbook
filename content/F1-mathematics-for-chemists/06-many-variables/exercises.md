---
title: Problems
---

You need a pencil, a ruler and a calculator with $\ln$. Before you take a slope, say what is held, and write it down as a small letter. The number is worth nothing without it. One star is a first step. Two stars need two ideas. Three stars can take an evening, and for these there is a hint in the solutions.

## First steps

::: exercise exr:var-two-slopes {level=1 kind=computation}
One mole of an ideal gas has 298 K and 2.0 bar. Write $V$ as a formula in $T$ and $p$. How large is $V$? Find the slope of $V$ with $T$ and the slope of $V$ with $p$, each with its small letter, its unit and its sign.
:::

::: exercise exr:var-nine-numbers {level=1 kind=data}
@fig:var-prob-nine-numbers has nine rates of one reaction. Estimate at 30 °C and 0.20 mol/L the slope of the rate with the temperature, and its slope with the concentration. Use the cells on both sides. What is held in each case?

Then look at the four corners. By how much does the slope with the concentration change from 20 °C to 40 °C?
:::

::: figure fig:var-prob-nine-numbers {fig=f1-06-prob-nine-numbers width=0.65}
For @exr:var-nine-numbers. The rate over two inputs. The numbers are made up.
:::

::: exercise exr:var-open-pot {level=1 kind=context}
What does each vessel hold, and which slope tells you what happens?

1. Soup gets warm in an open pot. You ask how much it grows.
2. A spray can lies in the sun. You ask what its pressure does.
3. A party balloon comes from the cold street into a warm room. You ask how much it grows.
4. You close a syringe with a finger, hold it under water in a large bucket, and push slowly. You ask how the volume gives way.
:::

::: exercise exr:var-three-ways-down {level=1 kind=data}
A gas starts at 2.5 bar and 10 L and grows to 20 L on one of three ways, as in @fig:var-prob-three-ways. On which way was the temperature held? Test it with a few readings. What does the temperature do on the other two ways?
:::

::: figure fig:var-prob-three-ways {fig=f1-06-prob-three-ways width=0.8}
For @exr:var-three-ways-down and @exr:var-order-of-works. Three ways of one gas.
:::

::: exercise exr:var-linear-rule {level=1 kind=computation}
One mole of an ideal gas has 298.15 K and 1.000 bar, and so 24.79 L. It gets 5 K warmer, and the pressure rises to 1.020 bar. Estimate the change of the volume from the two slopes. Then compute it from the gas law. By how much does the estimate miss?
:::

::: exercise exr:var-equal-volume {level=1 kind=data views=true}
In @fig:var-contour-map the two handles were $T$ and $V$. Now take $T$ and $p$. On the squared paper of @fig:var-prob-empty-map draw the lines of equal volume of one mole of gas that go through the points 1, 2, 3 and 4. What is the slope of such a line called?

Then leave the map and look at the gas. Draw a cylinder with a piston for each of the four points, with the right heights. In which two of them do the atoms have the same distance, and in which two do they fly equally fast?
:::

::: figure fig:var-prob-empty-map {fig=f1-06-prob-empty-map width=0.8}
For @exr:var-equal-volume. Four states of one mole of gas.
:::

::: exercise exr:var-full-of-propane {level=1 kind=context}
In a gas bottle for a grill there is liquid propane, with propane gas above it. Suppose that somebody had filled a bottle with liquid up to the top, and closed it at 25 °C and 10 bar. These are the densities of the liquid [@nistfluid2026]:

| | 24 °C | 25 °C | 26 °C |
| --- | --- | --- | --- |
| at 10 bar | 494.145 kg/m³ | 492.514 kg/m³ | 490.867 kg/m³ |
| at 12 bar | | 493.138 kg/m³ | |

Find $\alpha_V$ and $\kappa_T$. How many bar for each kelvin does this make? What would the pressure be after a warm morning, 15 K later? Why is a bottle never filled to the top?
:::

## Two ideas at once

::: exercise exr:var-exact-three {level=2 kind=computation}
Test the three small steps. For each one that passes, find the function.

1. $2xy\,\mathrm{d}x + x^2\,\mathrm{d}y$
2. $xy\,\mathrm{d}x + x^2\,\mathrm{d}y$
3. $\dfrac{1}{p}\,\mathrm{d}T - \dfrac{T}{p^2}\,\mathrm{d}p$

Now divide the second step by $x$ and test again. What has the division done? What do you know about the third function from the lab bench?
:::

::: exercise exr:var-order-of-works {level=2 kind=data}
Take @fig:var-prob-three-ways again. Put the three works in order without a number. Then estimate each of them with four strips and slanted tops.

A machine takes the gas out on way C and home on way B. How much work does it give in each round? And who compares B with A, what must he not forget?
:::

::: exercise exr:var-cyclic-check {level=2 kind=derivation}
Work out the three slopes of @eq:var-cyclic from $p = nRT/V$ and multiply them. Do you get −1?

Now take a gas whose atoms need some room for themselves. Its law is $p = nRT/(V - nb)$ with a constant $b$. Do it again. Did you have to get the same result?
:::

::: exercise exr:var-upside-down {level=2 kind=context}
"One mole of ideal gas at 300 K and 20 L grows by 67 mL for each kelvin. So it takes 15 K to make it one litre larger. Now I let the gas flow into an empty flask, in a box that lets no heat through, and it becomes one litre larger. So it gets 15 K warmer." Each number is right. Where is the mistake? What does the gas do in truth? Write both slopes with their small letters.
:::

::: exercise exr:var-one-percent {level=2 kind=estimation}
@fig:var-prob-one-percent shows the flat tile from the side, with the temperature held at 300 K. How far may the piston go from 20 L if the change of the pressure on the tile is to be right within one percent? Guess first. Then find a rule for all steps, from the formulas for both lines.
:::

::: figure fig:var-prob-one-percent {fig=f1-06-prob-one-percent width=0.8}
For @exr:var-one-percent. The pressure of one mole of gas at 300 K, and the straight line that touches it at 20 L.
:::

::: exercise exr:var-calibration-line {level=2 kind=computation}
Four solutions with 0, 1, 2 and 3 mmol/L give the absorbances 0.02, 0.21, 0.39 and 0.62. The numbers are made up. Find the best line from the two conditions of @eq:var-normal.

A colleague says that no substance means no absorbance, so the line must go through zero. Which of the two conditions is left for him, and which slope does he get? Whose sum of squares is smaller? Did you know this before you had the numbers?
:::

::: exercise exr:var-gas-thermometer {level=2 kind=context}
A closed glass bulb with a little gas can serve as a thermometer, as in @fig:var-prob-thermometer. Where ice, water and water vapour are together, at 273.16 K, its gauge shows 1000.0 mbar. In boiling water it shows 1366 mbar. Which slope does this thermometer use? How large is it, and how hot is the water?

The hot glass is a little larger. By how many kelvin is the reading wrong if the bulb has grown by one part in a thousand? In which direction?
:::

::: figure fig:var-prob-thermometer {fig=f1-06-prob-thermometer width=1}
For @exr:var-gas-thermometer. The same bulb of gas in two baths.
:::

## Longer ones

::: exercise exr:var-van-der-waals {level=3 kind=derivation}
P3 will show that for one mole of *any* pure substance
$$ C_p - C_V = T\left(\frac{\partial p}{\partial T}\right)_V \left(\frac{\partial V}{\partial T}\right)_p. $$

1. Test it with the ideal gas.
2. Use @eq:var-third-slope to write the right side with slopes of $p$ only.
3. One mole of a gas whose atoms take room and pull on each other follows the law $p = RT/(V - b) - a/V^2$ of van der Waals. Show that then
$$ C_p - C_V = \frac{R}{1 - \dfrac{2a(V - b)^2}{RTV^3}}. $$
4. For argon the point where liquid and gas become one, 150.69 K and 48.63 bar [@nistfluid2026], gives $a$ = 1.36 L² bar/mol² and $b$ = 0.032 L/mol. Compute the difference at 298 K and 24.8 L. In @sec:var-two-capacities the tables gave 8.35 J/(K mol).
5. Show that the right side of the first formula is $TV\alpha_V^2/\kappa_T$. Compute it for one mole of water at 25 °C, 18.07 mL, with the numbers of @fig:var-water-tables. The tables gave 74.54 and 75.33 J/(K mol).
:::

::: exercise exr:var-entropy-factor {level=3 kind=derivation}
A small amount of heat that an ideal gas takes is $C_V\,\mathrm{d}T + \dfrac{nRT}{V}\,\mathrm{d}V$, if the piston moves slowly.

1. Show with the test that there is no function of $T$ and $V$ whose change this is.
2. Divide it by $T$, and test again. Find the function.
3. Take the ways A and B of @fig:var-two-paths, for one mole of a gas like argon. Compute on both ways the heat, and then the sum of all heat over temperature.
4. What do you get for a whole loop, once for the heat and once for the heat over the temperature?
:::

::: exercise exr:var-how-much-air {level=3 kind=estimation}
A steel bottle of one litre gets water and a bubble of air at 25 °C and 1.00 bar, and is closed. It may become 55 °C warm. How large must the bubble be so that the pressure stays below 2.0 bar? Water has 997.05 kg/m³ at 25 °C and 985.69 kg/m³ at 55 °C [@nistfluid2026]. What happens with a bubble of 11 mL, and what with one of 50 mL? Leave out the water vapour and the air that dissolves, and say whether this makes your bubble too small or too large.
:::

::: exercise exr:var-flat-points-of-a-reaction {level=3 kind=derivation views=true}
The surface of @fig:var-saddle has the formula $f = (x^2 - 1)^2 + 1.6\,y^2$. @fig:var-prob-map-of-pass is its map.

1. Find all points at which both slopes are zero.
2. Use @thm:var-bowl-or-pass on each of them.
3. How high must one climb from a hollow to get into the other one, and why does nobody need to go over a higher place?
4. Let the surface be the energy of three atoms, A + BC → AB + C. The number $x$ says how far B has gone over from C to A, and $y$ is a motion that has no part in the reaction. Draw the three atoms at each of your points.
5. Two lines of equal energy cross at the pass. In which directions do they go? Why can no line of equal height cross another one on a slope?
:::

::: figure fig:var-prob-map-of-pass {fig=f1-06-prob-map-of-pass width=0.8}
For @exr:var-flat-points-of-a-reaction. Lines of equal height, at 0.1, 0.3, 0.6, 1.0 and 1.4.
:::
