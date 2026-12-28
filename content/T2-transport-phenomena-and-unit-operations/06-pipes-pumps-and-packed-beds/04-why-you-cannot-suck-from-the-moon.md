---
title: Why you cannot suck from the moon
---

A child drinks through a straw. Make the straw longer, and longer still. Put a strong pump at its upper end, the best one in the world. How high can the water come?

## The air pushes {#sec:pum-air-pushes}

::: figure fig:pum-straw-of-ten-metres {fig=t2-06-straw-of-ten-metres width=1}
A pipe that is closed at the top and has nothing inside but water and its vapour. The air pushes on the open water below. It can hold up 10 m of water and not one metre more.
:::

A pump cannot pull water. Water in a pipe has no handle. All that a pump can do on its inlet side is to take pressure away. Then the *air* outside, which presses on the open water with 101 kPa, pushes the water up the pipe. The best that any pump can do is to take all pressure away. Then the air holds up the height
$$ \frac{p_\mathrm{air}}{\rho g} = \frac{\qty{1.01}{}\times10^5}{998\times\qty{9.81}{}}\ \text{m} = \qty{10.3}{m} . $$

People who built pumps for wells knew this limit long before they knew the reason. Around 1640 the suction pumps gave up at about ten metres, and Galileo thought of a force of the empty space. Evangelista Torricelli had the idea that we live at the bottom of a sea of air, and that its weight does the work. In 1643 he took mercury, which is thirteen times heavier than water, and got a column of 76 cm [@wikipediatorricelli2026]. So he needed a tube of one metre and not a house.

On the moon there is no air. There even the best straw brings nothing up, not one centimetre. And a straw from here to the moon would have ten metres of water at its lower end and nothing above it.

## Warm water gives less {#sec:pum-warm-water}

The space above the column is not empty. Water evaporates into it until it has its vapour pressure, and this vapour presses down. So the greatest height is
$$ z_\mathrm{max} = \frac{p_\mathrm{air} - p_\mathrm{vap}}{\rho g} . $$ {#eq:pum-suction}

::: figure fig:pum-suction-with-temperature {fig=t2-06-suction-with-temperature width=1}
The greatest height of suction against the temperature of the water, at the normal pressure of the air. Computed with the vapour pressure of water. Below it is the height that is left when a pump needs 2.5 m and the pipe takes 1 m.
:::

::: example ex:pum-suction (How high may the pump stand?)
The vapour pressures are 2.34, 19.9 and 47.4 kPa at 20, 60 and 80 °C [@iapws2012], and the densities 998, 983 and 972 kg/m³.

| Water of | $(p_\mathrm{air} - p_\mathrm{vap})/\rho g$ | left for a real pump |
| ---: | ---: | ---: |
| 20 °C | 10.1 m | 6.6 m |
| 60 °C | 8.4 m | 4.9 m |
| 80 °C | 5.7 m | 2.2 m |
| 100 °C | 0 m | below the water |

A real pump needs some head at its inlet, because the water gets faster on its way into the wheel. Its maker writes this number down, and it is called the *net positive suction head*, NPSH [@wikipedianpsh2026]. The pump in Surat needed 1.2 m at 20 m³/h and 3.9 m at 100 m³/h [@baloni2025]. The last column takes 2.5 m for the pump and 1 m for the friction in the pipe. These two are our own round numbers.

*Look back.* Boiling water cannot be sucked at all. So a pump for it must stand *below* the tank (@fig:pum-pump-stands-below).
:::

::: figure fig:pum-pump-stands-below {fig=t2-06-pump-stands-below width=1}
Why the pump of a tank with hot water stands in the cellar. Above the water it would only turn in vapour. Three metres below, the column of water gives it what it needs at its inlet.
:::

## Bubbles that hit {#sec:pum-cavitation}

What happens when somebody builds the pump too high? On the inlet side of each blade the pressure falls below the vapour pressure. The water boils there, cold as it is. Small bubbles of vapour run with the water, and a few centimetres on, the pressure is high again.

::: definition def:pum-cavitation (Cavitation) {lean="none: it names an event in a liquid"}
**Cavitation** is this: in a flowing liquid the pressure falls below the vapour pressure at some place, bubbles of vapour grow there, and they collapse where the pressure is higher again.
:::

::: figure fig:pum-bubbles-collapse {fig=t2-06-bubbles-collapse width=1}
The life of a bubble along a blade: it grows where the pressure is low, and it falls in where the pressure is high. Many of these small blows eat holes into the metal. Drawn after a description.
:::

A bubble of steam in cold water does not shrink gently. The vapour turns into water, nothing holds the walls apart, and the water runs together from all sides. It hits itself, or the metal. Each blow is tiny. But they come by the thousand at the same places, and with the time they make pits in steel. The pump gets loud, its head falls, and its wheel wears out [@wikipediacavitation2026]. If a pump rattles as if gravel were in it, somebody should look at its inlet side first: a filter that is full, a valve half closed, water that is too warm.

::: check chk:why-you-cannot-suck-from-the-moon
1. A salesman offers a pump that sucks water of 20 °C from a well 12 m deep, if only the motor is strong enough. What do you say?
2. How do people get water out of a well of 60 m?
3. A pump works well in winter. In summer, with water of 40 °C, it gets loud. Nothing has been changed. Name two numbers that did change. (At 40 °C the vapour pressure is 7.4 kPa.)
:::
