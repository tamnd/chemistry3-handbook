---
title: What the chimney takes
---

A technician stands in the cellar and holds a thin tube in the smoke of a boiler. She reads two numbers, the share of oxygen and the temperature. Then she says: "Six percent of your gas goes through the roof." She has not looked at the gas meter, and she has not looked at the bill. How does she know?

## Three ways out {#sec:enr-three-ways}

The heat of the flame has three ways out of a boiler. Most of it goes into the water, and that is what you pay for. A little goes through the walls into the cellar. The rest leaves with the smoke (@fig:enr-what-leaves-by-the-roof).

::: figure fig:enr-what-leaves-by-the-roof {fig=t1-09-what-leaves-by-the-roof width=1}
Where the heat of the gas goes, with 20 percent excess air and smoke of 150 °C. The width of a band is its share of the lower heating value. The one percent for the walls is our round number.
:::

The band of the smoke has two causes. The smoke is *warm*, and there is *a lot of it*. The first one is the temperature. The second one is the air, and oxygen in the smoke tells how much there was. You did this sum in Chapter 4: for methane the excess is $e = 0.895\,y/(0.21-y)$, where $y$ is the share of oxygen in the dry smoke. So two readings are enough.

::: example ex:enr-chimney (Two readings and a loss)
*The question.* The meter shows 3.8 percent oxygen in the dry smoke, and the smoke has 150 °C. Gas and air came in with 25 °C. Which part of the lower heating value goes up the chimney?

*The air.* $e = 0.895 \times 0.038/(0.21-0.038) = 0.198$, so there was 20 percent excess air.

*The smoke* of one mole of methane is then 1 mol of carbon dioxide, 2 mol of water, 0.40 mol of oxygen and 9.03 mol of nitrogen.

*Its heat,* with the column for 150 °C in the table of @sec:enr-sea-level:
$$ 1 \times \qty{4.97}{} + 2 \times \qty{4.25}{} + \qty{0.40}{} \times \qty{3.73}{} + \qty{9.03}{} \times \qty{3.65}{} = \qty{47.9}{kJ} . $$

*The share* is $47.9/802.3 = 6.0$ percent.

*Other temperatures.* The same air and smoke of 60, 100 and 200 °C give 1.7, 3.6 and 8.4 percent.

*Look back.* The technician was right, and she needed no bill. But she has only found what the smoke takes *because it is warm*. The water in it is still a vapour, and its 88 kJ are not in this number.
:::

::: figure fig:enr-chimney-loss-lines {fig=t1-09-chimney-loss-lines width=1}
What warm smoke takes away, for four readings of oxygen. The lines begin at 25 °C and are nearly straight. They hold as long as the water stays a vapour.
:::

The lines in @fig:enr-chimney-loss-lines are nearly straight. So a short rule is enough for a cellar. For methane
$$ \text{loss in percent} \approx (\qty{0.041}{} + \qty{0.035}{}\,e)\,(t - \qty{25}{\degree C}) , $$ {#eq:enr-loss-rule}
with $t$ in °C and without its unit. The first part is the smoke of the exact air. The second part is the air that nobody needed. @exr:enr-straight-loss asks you to find both numbers.

What does this say to the owner of a boiler? With 4 percent oxygen each degree in the chimney costs about 0.05 percent of the gas. That is little. But suppose the smoke of a boiler that is dirty inside is 50 degrees warmer. This is 2.4 percent in every hour of the winter.

::: figure fig:enr-chimney-slider {fig=t1-09-chimney-slider width=1 interactive=enr-chimney-slider}
The same bands for two boilers. More air and a higher temperature both make the band of the smoke wider. In the moving version you set the oxygen and the temperature.
:::

## Why not take less air? {#sec:enr-less-air}

You see it in the figure: less air, less loss. So why does the technician leave 3 or 4 percent of oxygen in the smoke? She could turn it to zero and save another percent.

Because the other side of zero is dangerous. Gas and air never mix perfectly. If there is just enough air for all the gas, there is too little of it in some corner of the flame, and carbon monoxide is made there. Chapter 4 promised you this sentence, and here it is: too much air costs money, and too little costs more than money.

::: remark rem:enr-leave-the-air-alone (Heat is worth less than air)
**Nobody closes or covers an opening for air, a vent or a chimney to save heat, because a gas without a smell kills in such rooms.** This gas is carbon monoxide. You cannot see it either. A room with a flame needs fresh air, and the openings for it are there for this reason.

**When the alarm sounds, or several people get a headache: go out, then call the emergency number.** Nobody goes back in before the helpers say so. Headache, dizziness and feeling sick are the first signs, and they may get better in fresh air [@nhscarbonmonoxide2025]. Volume F2 has the page about this gas.

An alarm for carbon monoxide is worth its price. And only a trained person opens a boiler or changes its air. The numbers of this section are for reading a report, and they are no guide for turning a screw.
:::

## The dew point of the smoke {#sec:enr-dew-point}

There are still 88 kJ in the smoke, in the two moles of water. That is 11 percent, more than the warm smoke itself has. Can a boiler get them?

It can, if it makes the smoke cold enough. Think of a cold glass on a warm day. Water from the air sits down on it as soon as the glass is colder than the dew point of the air. Chapter 6 has the sum for the air in a room. Smoke has much more water in it, so its dew point is much higher.

::: example ex:enr-dew-of-smoke (Smoke that rains)
*The question.* Smoke with 20 percent excess air is cooled at 1 atm. At which temperature do the first drops appear? How much water is liquid at 40 °C, and what does it give?

*The share of water.* 2 mol of 12.43 mol are 16.1 percent. So the water vapour has the pressure $0.161 \times 101.3 = 16.3$ kPa.

*The dew point.* Water has this vapour pressure at 55.7 °C [@iapws2012]. There the first drops come.

*At 40 °C* the vapour pressure is 7.38 kPa. This is all that the vapour can have next to drops. The dry smoke, 10.43 mol, has the rest, $101.3 - 7.4 = 93.9$ kPa. So there are still
$$ \qty{10.43}{mol} \times \frac{\qty{7.38}{}}{\qty{93.9}{}} = \qty{0.82}{mol} $$
of vapour. The other $2 - 0.82 = 1.18$ mol are liquid.

*The heat.* $1.18 \times 44.0 = 51.9$ kJ, and $51.9/802.3 = 6.5$ percent of the lower heating value.

*Look back.* The warm smoke of 40 °C takes only 0.7 percent. So the water of the house gets $100 - 0.7 + 6.5 = 105.8$ percent of the *lower* value, without the walls. Here is the brochure of Section 9.2 again. For 108 percent the smoke has to get down to 30 °C.
:::

::: figure fig:enr-dew-point-of-smoke {fig=t1-09-dew-point-of-smoke width=1}
The vapour pressure of water, and the smoke on its way down. It meets the curve at 55.7 °C, and from there it follows the curve. What it loses in height has become drops.
:::

::: figure fig:enr-extra-heat-from-drops {fig=t1-09-extra-heat-from-drops width=1}
What the water of the boiler gets, against the temperature of the smoke. Above the dew point the line falls gently. Below it the drops lift it steeply.
:::

A boiler that does this is called a *condensing boiler*. The smoke can only get as cold as the water that comes back from the rooms. So the water has to come back with less than about 55 °C, and an encyclopedia gives the same number [@wikipediacondensingboiler2026]. With small, hot radiators it comes back too warm, no drop appears, and the expensive boiler works like a cheap one (@fig:enr-extra-heat-from-drops).

There is a price for the drops. They are a weak acid, and they can attack metal parts that were not made for them [@wikipediacondensingboiler2026]. For one cubic metre of gas there are 0.9 kg of them at 40 °C. Such a boiler needs a drain and the right materials. An old one has neither, and its smoke has to stay *above* the dew point.

## The cloud is not smoke {#sec:enr-cloud}

Now back to the frosty morning. What is the white cloud?

Water vapour cannot be seen. In the smoke of a boiler there is a lot of it, and you see nothing. What you see is drops, tiny ones, and they come into being outside in the cold air. It is the same cloud that comes out of your mouth in winter.

::: figure fig:enr-cloud-is-not-smoke {fig=t1-09-cloud-is-not-smoke width=1}
Vapour, drops, vapour again. The cloud begins where the smoke has mixed with enough cold air, and it ends where there is so much dry air that the drops evaporate.
:::

Look at the two ends of a cloud (@fig:enr-cloud-is-not-smoke). Often there is a gap between the chimney and the cloud. In the gap the water is still a vapour. And at the far end the cloud does not blow away like smoke. It *disappears*, because its drops evaporate in fresh air. Real smoke, made of soot, gets thinner and thinner and never does this.

Why is the cloud of the good boiler so thick? Its smoke leaves with 45 °C, and at this temperature it is full of vapour to the last place. A little cold air is enough, and drops form at the mouth of the chimney. The smoke of the old boiler is hot, 170 °C, and it has 8 percent of oxygen, so the water in it is thinned by a lot of air. By the time it is cold enough for drops, it has mixed with seven or eight times as much winter air, and hardly any vapour is left for a cloud.

And now the money. The new boiler takes 5.0 percent of the lower value from the drops at 45 °C and loses 0.9 percent with the warm smoke, so the water gets about 104 percent. The old one loses $(0.041 + 0.035 \times 0.551) \times 145 = 8.7$ percent, so its water gets 91.3. For the same warmth it needs $104.0/91.3 = 1.14$ times as much gas. *The thick cloud stands over the house that burns less.*

One warning about this rule. The cloud also depends on the frost, on the wind and on how strongly the boiler is running at this moment. One look at a roof tells you that there is water in the smoke. It does not tell you the bill.

::: figure fig:enr-check-two-chimneys {fig=t1-09-check-two-chimneys width=1}
Check question. Boiler A has little air and hot smoke, boiler B has much air and cooler smoke. Which of them loses less?
:::

::: check chk:enr-chimney
1. Answer the question of @fig:enr-check-two-chimneys.
2. The oxygen stays at 4 percent, and the smoke gets 40 degrees colder. About how much gas is saved?
3. Why does more air *lower* the dew point of the smoke?
4. On a mild, dry day the cloud over the same boiler is smaller. Has the boiler got worse?
:::
