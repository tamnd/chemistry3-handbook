---
title: Heat of a dryer
---

A spin of five minutes takes most of the water out of a towel. The dryer beside it needs an hour for the rest, and it gets hot. Why is the second machine so much more expensive than the first, for less water?

## One litre, two ways {#sec:scd-one-litre}

::: example ex:scd-one-litre (Pushed or boiled)
*The question.* 1 L of water sits in a cake. What does it cost to push it out with 5 bar, and what does it cost to evaporate it?

*Push.* The work is the pressure times the volume:
$$ \qty{5.0e5}{Pa}\times\qty{1.0e-3}{m^3} = \qty{500}{J} . $$

*Evaporate.* At 25 °C one kilogram of water takes 2.44 MJ to become vapour, as you know from T1 (@sec:vap-boiling). That is 0.68 kWh.

*Compare.* The second way costs about 5000 times as much energy.

*Look back.* Pushing moves the molecules from here to there. Evaporating tears each one away from all its neighbours. A machine wastes a part of its work, and still the gap stays a factor of a thousand.
:::

::: figure fig:scd-three-ways-out {fig=t2-11-three-ways-out width=1}
The energy for one kilogram of water, on an axis with powers of ten. The first bar is the work of a press without losses. The other three are heat.
:::

So here is the rule of the line: *squeeze before you heat*. Each kilogram that leaves as a liquid is a present. Only what no pressure moves any more goes to the dryer.

## The account {#sec:scd-heat-account}

A dryer heats air and lets it stream over the wet solid. The air brings the heat in, and it takes the vapour out. Both jobs cost something.

::: example ex:scd-heat-account (Where the heat of a dryer goes)
*The question.* Air of 20 °C with 50 percent relative humidity is heated to 80 °C. It passes the wet solid and leaves with 45 °C. The walls are well wrapped and lose nothing, and the wet solid comes in with 20 °C. How much heat goes in for each kilogram of water?

*Basis.* 1 kg of dry air, with all energies counted as in T1. For the water that this air carries we write $Y$. T1 calls it the humidity ratio $\omega$ (@def:vap-humidity-ratio), but in this chapter that letter belongs to the spinning drum.

*In.* The air comes with $Y = 0.0073$ kg of water. To warm it by 60 K takes
$$ (\qty{1.006}{} + \qty{0.0073}{}\times \qty{1.86}{})\,\frac{\mathrm{kJ}}{\mathrm{K}}\times\qty{60}{K} = \qty{61.2}{kJ} . $$

*In the dryer* the air cools by 35 K and pays for the vapour with it. The energy balance gives $Y = 0.0215$ at the outlet. So 1 kg of air takes 0.0143 kg of water with it, and 1 kg of water needs 70 kg of air.

*The price.*
$$ \frac{\qty{61.2}{kJ}}{\qty{0.0143}{kg}} = \qty{4.3}{MJ/kg} . $$

*Look back.* To evaporate 1 kg at 20 °C takes 2.45 MJ. That is 57 percent. The other 43 percent leave through the pipe as warm air.
:::

::: figure fig:scd-heat-of-a-dryer {fig=t2-11-heat-of-a-dryer width=1}
The heat of @ex:scd-heat-account as bands, for 1 kg of water.
:::

The air leaves warm, and it is only 35 percent full. That is a waste. Why not send it round again?

If more than half of the air at the outlet goes back to the heater, the same air passes the solid more than once. It leaves with more vapour, 0.040 kg for each kilogram, and it is 64 percent full. Then only 31 kg of fresh air are needed for each kilogram of water, and the price falls to 3.3 MJ. You know the trick as a recycle (@def:rec-recycle).

But nothing is free. Wetter air dries more slowly, because its distance to the wet surface is smaller. And the equilibrium moisture climbs with it. A dryer that uses its air too often saves heat and never gets done.

## Five shapes of one idea {#sec:scd-five-dryers}

::: figure fig:scd-five-dryers {fig=t2-11-five-dryers width=1}
Five dryers as models: trays, a drum that turns, a belt, a spray, and a bed that floats on air. The red arrows are warm air.
:::

All dryers of @fig:scd-five-dryers answer the same two questions. How does much surface meet much air? And how long may the solid stay? Trays are slow and gentle. A turning drum lifts grains and lets them fall through the air. A belt carries leaves or slices. A spray makes drops so small that each has its way behind it in seconds. In a floating bed the air comes from below and holds the grains up, and each grain has air all around it.

One warning belongs to all of them. Dry solids make dust, and dust of sugar, flour or wood that hangs in the air can burn all at once. T1 tells of such an accident (@sec:mbl-port-wentworth).

## The four steps, with their bill {#sec:scd-the-bill}

Now you can answer the question on the first page. Take 1000 kg of juice with 150 kg of sugar in it. The pans make 65 percent syrup of it, the boiling pan goes on to 90 percent, and half of the sugar has become crystals. The drum leaves 1 percent of water on them, and the dryer nearly nothing.

| Step | Water out in kg | Energy in MJ | MJ for each kg |
| --- | ---: | ---: | ---: |
| five pans in a row | 769 | 350 | 0.45 |
| boiling pan | 64 | 150 | 2.4 |
| spinning drum | 16 | 0.5 | 0.03 |
| dryer | 0.7 | 3 | 4.3 |

These are our round numbers. The pans use their steam five times, without any loss. The drum has a radius of 0.6 m and spins with 1000 times the weight, and we count the work that sets the mass going.

So the pans took most of the water, and most of the heat too. But look at the last column. For *one kilogram* of water the dryer is the dearest of the four, ten times dearer than the pans. The drum is nearly free. That is the whole reason for the order of the steps. The mill gives the dearest machine the smallest job.

::: check chk:heat-of-a-dryer
1. A cake holds 100 kg of water. A press takes out 60 kg before the dryer. What part of the heat does that save?
2. Air leaves a dryer with 45 °C and is nearly dry. Name two ways to waste less.
3. Why do sugar mills not use a dryer to get from juice to syrup?
:::
