---
title: Ice in a Warm Cup
---

**Not yet tested by a person.** We planned this lab with the numbers of the chapter and with a small program. Each reading that we print here is simulated.

## The question

How much heat melts one gram of ice? The table says 333.5 J [@osborne1939]. Your calorimeter is two paper cups, one inside the other. You have no steel, no jacket and no platinum wire, but you have the two lines of @sec:tab-room.

Write it down before you start. I think that my value will be within ______ percent of the table, because ______.

::: lab lab:tab-ice (The heat that melts ice) {kind=home kit=kitchen,pharmacy,measuring adult=true materials="ice 200 g, warm-water 200 mL, water, cloth 2 pieces, thermometer 1 piece, pocket-scale 1 piece, safety-glasses 3 pieces"}

You put 50 g of ice into 200 g of warm water and read the thermometer for 13 minutes. One person reads, one writes, and an adult is with them. Plan 45 minutes for it all.

::: safety

- **Before you begin:** write here the emergency number and the number of the poison centre of your country: ______
- **Who is there:** an adult stays at the table from the first cup to the last wipe. No child under six years is at the table, and none is left near it without an adult. Animals stay away.
- **Safety glasses:** one pair for each person at the table, from the start to the end. Water can splash when the ice goes in.
- **Warm water, not hot water.** An adult takes it from the tap and measures it before anybody touches it. It has about 40 °C and never more than 45 °C, because hotter water can burn the skin. No kettle and no stove.
- **Ice from a freezer can stick to the skin and harm it.** The ice lies on a plate until its surface is wet, and only then a hand takes it, with a dry cloth. Nobody puts ice in the mouth, and small children can choke on it.
- **Glass:** the cups are of paper or plastic. No thermometer with mercury, for its vapour is poisonous. A thermometer with a coloured liquid is of glass too, and its thin end breaks easily. So nobody stirs with it. If it breaks, the lab stops, nobody touches the pieces, and an adult picks them up.
- **The floor:** a wet floor is slippery, so wipe up spilled water and fallen ice at once.
- **The scale runs on its battery and never on a cable,** because water is near. The cup is dry on the outside before it goes on the scale.
- **The battery of the scale:** a pocket scale or a thermometer with a display can have a button battery in it, and a small child who swallows a button battery can be badly hurt within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab both go where no small child can reach them. If a child has swallowed one, call the emergency number at once, and do not make the child vomit.
- **Nobody drinks it.** Write "lab, do not drink" on the cups. The cups do not go back to the kitchen. Only tap water and ice have touched the bowl, the plate and the spoon, so they may go back after a wash.
- **Throw away:** the water and the ice go down the sink, the paper cups into the bin.
- **In an eye:** rinse with clean running water. If it still hurts after that, ask a doctor.
- **If something goes wrong,** stop, and call the number that you wrote down.

:::

**Get ready.** @fig:tab-lab-cups has the set-up.

::: figure fig:tab-lab-cups {fig=p3-03-lab-two-cups-ice width=1}
The set-up. The air between the two cups keeps the heat in. The ice comes from a bowl of cold water, so all of it has 0 °C, and it is dried before it goes in.
:::

1. Put about 100 g of small ice cubes on a plate and wait until they are wet. Then put them into a bowl with cold water and more ice. Leave them there for ten minutes. Now they have 0 °C inside too, and not −18 °C.
2. Take two cups that hold at least 300 mL, so that nothing runs over when the ice goes in. Put one into the other. Weigh them. Add 200 g of water with about 40 °C from the tap. Write down the exact mass.
3. Make a table with two columns, time and temperature.

**Measure.**

1. Stir gently with a spoon of plastic or wood, never with the thermometer, and read the temperature every 30 seconds for 3 minutes. This is the line *before*.
2. In these minutes a second person takes 50 g of cubes out of the bowl and dries them in the cloth. A gram of water on the ice is a gram that is melted already.
3. At 3 minutes the ice goes in, without a splash. Go on stirring. Read every 15 seconds for 2 minutes, and then every 30 seconds until 13 minutes.
4. Take the thermometer out and weigh the cup again. What has been added is the mass of the ice.

| Time, s | Simulated, °C | Yours, °C | Time, s | Simulated, °C | Yours, °C |
| --- | ---- | --- | --- | ---- | --- |
| 0 | 40.6 | | 240 | 19.2 | |
| 60 | 40.3 | | 270 | 17.0 | |
| 120 | 39.9 | | 300 | 16.2 | |
| 180 | 39.7 | | 420 | 15.9 | |
| 195 | 29.4 | | 540 | 16.1 | |
| 210 | 24.3 | | 660 | 16.2 | |
| 225 | 21.2 | | 780 | 16.4 | |

The program let the ice melt faster the warmer the water is. It added a leak of 0.25 J in a second for each kelvin between cup and room, a scatter of 0.05 K, and a room of 22 °C. The leak and the speed of melting are guesses, so your curve can look different.

:::

## Compare

Draw your points as in @fig:tab-lab-trace. Lay a ruler through the points before the ice, and another one through the points after 7 minutes. Put $t_\mathrm{m}$ where 0.6 of the fall is done, and read the two temperatures $T_1$ and $T_2$ there.

::: figure fig:tab-lab-trace {fig=p3-03-lab-ice-trace width=1}
The simulated readings with their two lines. At $t_\mathrm{m}$ = 205 s they give 39.5 °C and 15.6 °C. The room warms the cup at the end, so the last line climbs.
:::

The account has three parts. The warm water loses heat. This heat melts the ice, and then it warms the melted ice from 0 °C to $T_2$. With $c = 4.18$ J/(g K), the mass of warm water $m_\mathrm{w}$ and the mass of ice $m_\mathrm{i}$:
$$ c\,m_\mathrm{w}(T_1 - T_2) = m_\mathrm{i}\,L + c\,m_\mathrm{i}\,T_2. $$ {#eq:tab-ice}
Here $T_2$ is in °C, since the melted ice starts from 0 °C. The simulated run gives
$$ L = \frac{\qty{4.18}{} \times (200 \times \qty{23.92}{} - 50 \times \qty{15.59}{})}{50} = \qty{335}{J/g}. $$

Now do the same without the lines. Take the last reading before the ice, 39.7 °C, and the last one of all, 16.4 °C. You get 321 J/g, which is four percent too low. The two lines were worth it.

Which mistakes are left in your own cup?

- **Water on the ice.** One gram on 50 g makes $L$ about 2 percent too small.
- **The cup.** The paper gets cold too, and we did not count it. It gives a little heat, and $L$ comes out too large or too small? Think first, then look below.
- **The thermometer.** If $T_2$ is wrong by 0.5 K, $L$ is wrong by 10 J/g. That is 3 percent.

The cup gives heat that melts ice, and the sum leaves it out. So the true $L$ is a little larger than the one that you compute.

## Change one thing

- Start with water of 30 °C and take 25 g of ice. Then the cup stays nearer to the temperature of the room. Is the correction smaller? Is the error of the thermometer larger?
- Do not dry the ice. How much does $L$ change? How much water was on the cubes, if the table is right?
