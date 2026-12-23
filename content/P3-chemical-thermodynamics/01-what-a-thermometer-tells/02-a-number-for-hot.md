---
title: A number for hot
---

The zeroth law lets us give each group of bodies in equilibrium a number. It does not say which number. For about three hundred years people chose it in the same way: take a body that changes when it gets warmer, mark two places on it, and divide the space between them.

A thread of liquid in a glass tube does this well. Put it into melting ice and write 0 at the end of the thread. Put it into boiling water, at the normal pressure of the air, and write 100. Cut the piece between them into 100 equal parts, and you have a scale. This recipe is honest work, and it hides a choice. It says that the *liquid* grows by equal parts. But which liquid?

## Two liquids disagree {#sec:zer-two-liquids}

Take toluene, a clear liquid from which coloured threads in thermometers can be made. A table has the volume of 1 g of it at each temperature. Take also water. The volumes come from equations that fit the measurements of many laboratories [@nistfluid2026]. We calculate what a thermometer with each liquid would show if both had the right 0 and the right 100. We leave out that the glass grows too.

| True temperature | 0 °C | 20 °C | 40 °C | 50 °C | 60 °C | 80 °C | 100 °C |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Toluene shows | 0.0 | 17.7 | 36.3 | 46.0 | 56.1 | 77.2 | 100 |
| Water shows | 0.0 | 3.8 | 17.8 | 27.6 | 39.1 | 66.7 | 100 |

In a bath of 50 °C one says 46 and the other says 28. Both are correct at 0 and at 100, because we made them so. In between, each liquid goes its own way (@fig:zer-two-liquids-disagree).

::: figure fig:zer-two-liquids-disagree {fig=p3-01-two-liquids-disagree width=0.77}
What a thermometer with toluene and one with water would show, calculated from tables of their volumes [@nistfluid2026]. The dashed line is the temperature of the bath.
:::

Water is an especially bad choice. Between 0 °C and 4 °C it shrinks when it gets warmer, so its thread would first go down. At 1 °C and at 7 °C a gram of water has the same volume to six digits. A water thermometer in a cold lake would show one number for both.

But what do we mean by "true temperature" in the first row? If each liquid has its own scale, who is right? You could vote for toluene, because it looks more regular. That would only make toluene right by order. We need something better: a body whose scale does not depend on what it is made of. No liquid does this. All gases do, if they are thin enough.

## A bulb of gas {#sec:zer-bulb}

In a laboratory somebody fills a hollow bulb with a little gas. A narrow tube joins it to a pressure gauge. The volume of the gas stays the same. Now the bulb goes into a bath, and the gauge shows the pressure (@fig:zer-constant-volume). This is a [gas thermometer]{.idx}.

One bath is always the same: water, ice and steam together in a closed cell. These three can stand side by side at one temperature only, the [triple point]{.idx} of water. It does not depend on the weather, as the boiling point does. So we compare each bath with this one, and we look at the *ratio* of the two pressures. Call the pressure at the triple point $p_3$.

Which gas, and how much of it? Let us try three. The second bath is water that boils at the normal pressure of the air, and the table gives $p/p_3$. It is calculated from the best equations for each gas [@nistfluid2026].

::: figure fig:zer-constant-volume {fig=p3-01-constant-volume-thermometer width=0.96}
A gas thermometer with a constant volume, in two baths. The gauge shows the pressure of 0.0100 mol/L of nitrogen [@nistfluid2026]. The gas in the thin tube is not in the bath, and a careful laboratory corrects for it.
:::

| Gas in the bulb | 0.01 mol/L | 0.02 mol/L | 0.03 mol/L | 0.04 mol/L |
| --- | --- | --- | --- | --- |
| helium | 1.36595 | 1.36594 | 1.36594 | 1.36593 |
| nitrogen | 1.36618 | 1.36641 | 1.36663 | 1.36686 |
| carbon dioxide | 1.36702 | 1.36810 | 1.36917 | 1.37025 |

Compare this with the two liquids. They missed each other by 18 degrees. Here the largest and the smallest number are only 0.3 percent apart, even at 0.04 mol/L. And the smaller the density gets, the better they agree. In each row the ratio changes by equal steps. So we can draw a line through each row and follow it down to the density zero, where no measurement is possible because no gas is left. @fig:zer-gas-line-to-zero does it.

::: figure fig:zer-gas-line-to-zero {fig=p3-01-gas-line-to-zero width=0.97 interactive=gas-line-to-zero}
The ratio of the two pressures against the density in the bulb. Three gases, three lines, one end. The right-hand scale says which temperature you would give the bath if you trusted one bulb [@nistfluid2026].
:::

::: example ex:zer-gas-thermometer (Boiling water without a liquid)
*The question.* What is the temperature of water that boils at \qty{1.01325}{bar}?

*The lines.* Carbon dioxide goes from 1.36702 to 1.37025 on 0.03 mol/L. That is 0.00108 for each 0.01 mol/L. One step below 0.01 mol/L is zero density, and there the ratio is $1.36702 - 0.00108 = 1.36594$. Nitrogen has steps of 0.00023, so it gives $1.36618 - 0.00023 = 1.36595$. For helium the steps are too small to see, and it gives 1.36595.

*The temperature.* With 273.16 K for the triple point,
$$ T = \qty{1.36595}{} \times \qty{273.16}{K} = \qty{373.12}{K}, \qquad \qty{373.12}{K} - \qty{273.15}{K} = \qty{99.97}{°C}. $$

*A look back.* The value that these tables have for the boiling point of water is \qty{373.124}{K} [@nistfluid2026]. And if you had trusted one bulb of carbon dioxide at 0.04 mol/L? Then $1.37025 \times 273.16 = \qty{374.30}{K}$, more than one degree too much.
:::

You read it correctly: 99.97 °C and not 100. On the scale of today, water at the normal pressure does not boil at exactly 100 °C. The two fixed points of the old scale have gone. One point is enough now, and zero has another place.

Why do all gases agree when they are thin? P1 has the picture (@sec:gas-when-it-breaks). In a thin gas the molecules are far apart most of the time, and they do not feel each other. Then it does not matter who they are. When they are closer, they pull on each other a little, and this lowers the pressure. The pull counts more in the cold bath than in the hot one, because slow molecules are easier to hold back. So $p_3$ is lowered by more than $p$, and the ratio comes out too large. Carbon dioxide pulls most, and its line is the steepest. For helium the pull is so weak that something else counts more: the atoms need room. This raises the pressure a little, and more in the cold bath than in the hot one. So the line of helium falls, by an amount that you can hardly see here.

This is why we can make a scale from it:
$$ T = \qty{273.16}{K} \times \lim_{\rho \to 0} \frac{p}{p_3}. $$ {#eq:zer-gas-thermometer}
Here $\rho$ is the density in the bulb. The formula has no name of a gas in it. This is what we wanted.

::: remark rem:zer-honest-table (What our table can prove)
The people who made these tables built them so that each gas becomes ideal at low density. So the meeting of the three lines in @fig:zer-gas-line-to-zero is no surprise, and it is not a proof. The table shows you how the rule is used. The proof that gases behave like this came from laboratories, where bulbs with different gases were read at ever lower pressures.
:::

## Kelvin, Celsius, Fahrenheit {#sec:zer-three-scales}

Until 2019 the kelvin was defined by the triple point of water: it had exactly 273.16 K, and all else was measured against it [@nistkelvinhistory]. Since May 2019 it is defined by a number for the energy. The [constant of Boltzmann]{.idx} is exactly $k_\mathrm{B} = \qty{1.380649e-23}{J/K}$ [@sibrochure2019]. In a gas of single atoms each atom has on the average the energy $\frac{3}{2}k_\mathrm{B}T$, as @eq:gas-kinetic says. So now a temperature is an energy for each particle, divided by $k_\mathrm{B}$. Nothing has changed for the user. The triple point is still at 273.16 K, only that this is now a measured value with a tiny uncertainty.

The other two scales are only a new zero and a new step (@fig:zer-three-scales). A degree Celsius is as large as a kelvin, and 0 °C is 273.15 K, exactly:
$$ t/\mathrm{°C} = T/\mathrm{K} - \qty{273.15}{}. $$ {#eq:zer-celsius}
A degree Fahrenheit is smaller, 5/9 of a kelvin. To get from Celsius to Fahrenheit, multiply by 1.8 and add 32. Your body at 37 °C has 98.6 °F and 310 K.

::: figure fig:zer-three-scales {fig=p3-01-three-scales width=0.82}
Three scales for the same baths. Only the left one starts where nothing is left to take away.
:::

::: pitfall pit:zer-difference (A difference has no zero)
A room warms from 20 °C to 25 °C. The change is 5 °C, and it is 5 K. It is not 278 K. When you subtract two temperatures, the 273.15 drops out. When you divide two temperatures, or put one into the gas law, it does not. Then only kelvin will do.
:::

## The cold end {#sec:zer-cold-end}

@eq:zer-gas-thermometer has a zero, and it was not chosen. It is the temperature at which the pressure of a thin gas would be zero. P1 found this point by drawing a line, in @sec:gas-warming. Now look at it with a real bulb. For 0.04 mol/L of nitrogen the pressure falls by 0.0033 bar for each kelvin, evenly, down to 66 K. There the straight line has an end (@fig:zer-cold-end). The nitrogen begins to turn to a liquid, and the pressure falls much faster than the line.

::: figure fig:zer-cold-end {fig=p3-01-cold-end-of-the-line width=0.81}
A closed bulb with 0.04 mol of nitrogen in each litre. Below 66 K a part of it is liquid, and the pressure follows the vapour pressure [@nistfluid2026]. The table ends at 63 K, where the liquid freezes. The dashed line is where a gas would go that never condenses.
:::

No gas shows you the point zero. The line is drawn from the part where the gas is a gas. All of the thin gases point at one spot, and this spot is −273.15 °C. Chapter 5 asks how close one can come to it.

A single bulb of gas cannot measure all temperatures either, and it is slow and large. So the laboratories have agreed on a list of baths whose temperatures they know well, and on an instrument for each range between them (@fig:zer-ladder). In daily use nobody carries a gas thermometer. But the numbers on your kitchen thermometer go back, over several steps, to baths on this ladder.

::: check chk:a-number-for-hot
1. A bulb of thin gas has 0.600 bar in the triple point cell and 0.712 bar in a bath, as in @fig:zer-check-read-the-ratio. What is the temperature of the bath, in K and in °C?
2. Somebody makes a thermometer with toluene and marks it at 0 and 100 as usual. In a bath it shows 56. Is the bath warmer or colder than 56 °C? Use the table.
3. Why does the line of helium in @fig:zer-gas-line-to-zero lie nearly flat?
4. At which density would two bulbs with different gases agree perfectly? Can you fill a bulb like that?
5. "20 °C is twice as warm as 10 °C." Find the ratio of the two temperatures that a gas would give.
:::

::: figure fig:zer-ladder {fig=p3-01-ladder-of-temperatures width=0.95}
Some steps of the international scale of 1990, and the instrument that carries the scale from step to step [@bipm2018]. Each step of the ladder doubles the temperature. The boiling points of helium and nitrogen are from another table [@nistfluid2026].
:::

::: figure fig:zer-check-read-the-ratio {fig=p3-01-check-read-the-ratio width=0.82}
For question 1. The same bulb in two baths.
:::

Now we have a number for one property of a body. How many such numbers must you know before you know the state of the body?
