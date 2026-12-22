---
title: Electricity in a tank
---

On a windy night the wind turbines make more electricity than people use. In the evening after a still day there is too little. You cannot put electrons into a bag and keep them. You saw in @sec:ele-full-of-charge what even a small charge would do. But something that stands *uphill* can be kept. A plant splits water while the wind blows, keeps the hydrogen in a tank, and lets it run down again when people need it. This is work for a plant and not for a kitchen, because hydrogen with air explodes at the smallest spark.

Two tubes in a dish are too slow for that. In the [electrolyser]{.idx} of @fig:cor-electrolyser the two metals are porous and lie right on a membrane, a thin skin that lets hydrogen ions pass. The ions have a short way, and the two gases stay apart.

::: figure fig:cor-electrolyser {fig=p2-12-electrolyser width=0.9}
An electrolyser with a membrane, not to scale. Water gives its electrons at the left. Its hydrogen goes through the membrane as ions and its electrons go around through the source, and they meet at the right.
:::

::: example ex:cor-hydrogen (One kilogram of hydrogen)
How much energy goes into 1 kg of hydrogen?

It is $1000/2.016 = \qty{496}{mol}$, and each molecule takes two electrons, so
$$ Q = 2 \times \qty{496}{mol} \times \const[5]{F} = \qty{9.57e7}{C}, $$
which is 26,600 A h. At the least voltage of 1.23 V this is 32.7 kWh. At 1.8 V it is 47.9 kWh.
:::

So everything hangs on the voltage. The charge is fixed by the count of electrons, as it was for aluminium.

## More current, more volts {#sec:cor-overvoltage}

Why not run the cell at 1.23 V, and pay the least? You know the answer from Chapter 6. At equilibrium the two directions are equally fast, and nothing is made. To get a rate you must leave equilibrium, and here you pay for it in volts. This extra is called the [overvoltage]{.idx}, and @fig:cor-overvoltage shows how it grows.

::: figure fig:cor-overvoltage {fig=p2-12-overvoltage width=0.85}
Voltage against current for each square centimetre of the membrane. The full point is where cells of 2022 worked, the open ones are goals [@doe2026]. The curve is a simple model that we drew through the full point, not a measurement.
:::

The extra has two parts. The first is the price at the two surfaces, most of it on the side of the oxygen. There four electrons must leave and two atoms must find each other. It rises at once and then hardly grows: in our model each factor of ten in the current costs 0.06 V. A better catalyst makes this part smaller. The second part is ordinary resistance. Twice the current costs twice as much.

So a plant has a choice. It can run slowly and lose little, or run fast and lose much. A slow plant needs more cells for the same hydrogen, and cells cost money. The point of 2022 lies at 2.0 A for each square centimetre and 1.9 V. The least is 65 percent of that. You see that a number for the efficiency of such a cell says little if nobody tells you the current.

## There and back {#sec:cor-there-and-back}

In the evening we want the electricity back. In a fuel cell hydrogen and oxygen run down the ladder again, each at its own metal, and the electrons go through our lamps. Now the same extra volts are missing. A cell that could give 1.23 V gives less as soon as you draw a current. @fig:cor-store-and-return puts the two ways together.

::: figure fig:cor-store-and-return {fig=p2-12-store-and-return width=1}
From 100 kWh of electricity to hydrogen and back. The hydrogen is counted by the heat that it gives when it burns to steam. The shares are 61 percent for a whole electrolyser plant in 2022 [@doe2026], and 60 percent for a good fuel cell [@doe2015].
:::

Multiply the shares: $0.61 \times 0.60 = 0.37$. Of 100 kWh on the windy night you get 37 in the evening. A study of power grids gives the same 37 percent for the common case, and 48 percent if both machines are as good as they get [@lu2022]. We did not count the work of pressing the gas into a tank, so a real plant can be worse.

Is that a bad deal? It depends on what you compare it with. If the wind turbine would otherwise stand still that night, 37 is more than nothing. And a tank is a simple thing. A plant that stores twice as much needs a larger tank, not more cells. For one night a battery is better, for a dark month the tank may win.

There is also a way to use the hydrogen without going back at all. Look at this equation:
$$ \ce{Fe2O3(s) + 3H2(g) -> 2Fe(s) + 3H2O(g)} $$
At room temperature it is a little uphill, by 56 kJ, but steam is a gas and its entropy is large. In a hot furnace it runs. It takes the oxygen from the ore without any carbon, and the smoke is steam. It is also rust, going home.

That closes the circle of this chapter. Iron falls down to rust by itself, in a drop with two ends. You can slow it with a coat, or give it a metal that falls first. And if you pay, you can go up again. The price has two parts. The first is a count of electrons that nobody can change. The second is the volts, and there is still much to win.

::: check chk:storage
1. A cell for hydrogen runs at 1.6 V and not at 1.9 V. How much of the energy does it save?
2. A plant makes twice as much hydrogen each hour in the same cells. Why does each kilogram now cost more electricity?
3. In the fuel cell, is hydrogen at the anode or at the cathode?
4. You store 100 kWh and get 37 back. Where did the other 63 go?
:::
