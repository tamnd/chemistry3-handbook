---
title: The Lowest Melting
---

A brine of 3 mol/kg freezes at −10.8 °C, and one of 4 mol/kg at −15.1 °C. Then more salt should give any cold you like. It does not. At −21.1 °C it is over, and no amount of table salt keeps water liquid below that. What stops it?

## Two curves have to meet {#sec:osm-two-curves}

Until now one question was asked: when does *ice* come out of the brine? But the brine holds a second substance, and it can come out too. At 20 °C a kilogram of water takes up 358 g of salt and no more. Cold water takes a little less. So there is a second curve, that of the salt.

@fig:osm-two-lines has both. The curve of the ice falls from 0 °C to the right, because salt pulls the freezing point down. To its left, ice comes out. The curve of the salt stands on the far right and is almost upright. To its right, salt comes out. The brine can be liquid only between the two. And the space between them gets narrower, until it ends in a point.

::: figure fig:osm-two-lines {fig=p3-11-two-lines-meet width=0.95}
Two curves close the field of the brine. On the left one ice comes out, on the right one a salt with water in its crystal. They meet at −21.1 °C and 23.3 percent of salt. Data: [@hall1928].
:::

::: definition def:osm-eutectic (Eutectic) {lean="none: a definition, with nothing to prove"}
The point where the freezing curves of the two solids meet is the **eutectic** of the two substances. Its temperature is the lowest one at which a liquid of the two can be in balance with a solid. A mixture with exactly this composition freezes as a whole at this one temperature.
:::

You met such a point with two organic solids in volume F2 (@sec:mel-first-drop). Benzoic acid and cinnamic acid pull each other down and meet at 86 °C. Water and salt do the same thing. Ice is the first solid here, and the "melting" of ice in salt is the same event as the dissolving of a solid in a melt.

One detail differs. In the cold it is not $\ce{NaCl}$ that comes out. Below 0.15 °C the crystals take two molecules of water for each unit, $\ce{NaCl.2H2O}$ [@hall1928]. So the second solid of this map is a hydrate.

## The map {#sec:osm-map}

Put the two curves on one sheet, with the composition across and the temperature upward. You get the map of salt and water (@fig:osm-map). It has a field for each pair of things that can stand side by side.

::: figure fig:osm-map {fig=p3-11-map-of-salt-and-water width=1}
The map of salt and water from −30 to 10 °C at the pressure of the air. In the field of the brine there is one phase. In all other fields two phases stand side by side. Data: [@hall1928].
:::

How many freedoms are there? The phase rule of Chapter 9 counts them (@eq:ice-phase-rule). There are two components, water and salt. The pressure is that of the air, and this uses up one freedom. So $3 - P$ are left.

- *One phase, the brine:* two freedoms. You choose the temperature and the strength.
- *Two phases, ice and brine:* one freedom. If you say −10 °C, the strength of the brine is fixed. It is 14.1 percent, whatever you poured in.
- *Three phases, ice, brine and hydrate:* none. This can only be at −21.1 °C and with a brine of 23.3 percent.

The second line is the one that surprises. Take a weak brine and a stronger one, and hold both at −10 °C. In both cups the liquid is the same afterwards. The cups differ in how much of it there is.

## How much ice? {#sec:osm-how-much-ice}

The map also answers this. Ice holds no salt. So all the salt that you poured in is still in the brine. Say that the whole cup has the mass fraction $w$ of salt, and that the brine at this temperature has the fraction $w_\text{brine}$. Then

$$ \frac{m_\text{brine}}{m_\text{all}} = \frac{w}{w_\text{brine}}. $$ {#eq:osm-lever}

It is the lever of @sec:fug-lever, now with masses. The cup stands on the pivot, and the longer arm belongs to the smaller share (@fig:osm-how-much-ice).

::: figure fig:osm-how-much-ice {fig=p3-11-how-much-ice width=0.95}
A cup with 10 percent of salt at −10 °C. The arm to the ice is 10 long, the arm to the brine 4.1. So 71 percent of the cup is brine and 29 percent is ice.
:::

Now cool this cup slowly and follow it (@fig:osm-cool). At −6.5 °C the first ice comes. It takes water away, the brine gets stronger, and so it needs more cold to go on. It moves down along the curve of the ice:

| temperature, °C | −6.5 | −8 | −10 | −15 | −20 | −21.1 |
| --- | --- | --- | --- | --- | --- | --- |
| salt in the brine, percent | 10.0 | 11.8 | 14.1 | 18.8 | 22.6 | 23.3 |
| share of the cup that is brine, percent | 100 | 85 | 71 | 53 | 44 | 43 |

This is why salt water has no single freezing point. It has a temperature where freezing *begins*. Pure water freezes to the end at 0 °C. In salt water the freezing drags on, and even at −20 °C nearly half of the cup is liquid.

::: figure fig:osm-cool {fig=p3-11-cool-one-brine width=1}
A brine with 10 percent of salt cools down. On the left you see its path on the map, on the right the temperature against the heat that has left. The line bends where the ice begins. It becomes flat only at −21.1 °C, when the last brine turns into ice and hydrate.
:::

At −21.1 °C the brine has 23.3 percent. If more heat goes out, ice *and* hydrate come together, and the strength of the liquid cannot change any more. The temperature waits until the last drop is solid. Below it there are two solids and nothing wet.

::: example ex:osm-activity-at-the-end (The activity at the lowest point)
Pure ice stands in balance with a brine at −21.1 °C. What is the activity of the water in this brine?

You do not need to know the salt. The ice decides. @eq:osm-freezing-exact, with $T = \qty{252.05}{K}$ and $\Delta T = \qty{21.1}{K}$, gives
$$ \ln a_\mathrm{w} = -\frac{\qty{6010}{J/mol} \times \qty{21.1}{K}}{\const[4]{R} \times \qty{252.05}{K} \times \qty{273.15}{K}} = -\qty{0.222}{}, $$
so $a_\mathrm{w} = 0.80$. The heat of melting is smaller in the cold, about 5.2 kJ/mol at this temperature. With this counted, the result is 0.814.

*Is it right?* Chemists have also measured the brine with other methods. With $b = 5.20$ mol/kg the formula of @eq:osm-phi asks for $\varphi = 1.10$ to give 0.814. The table of Pitzer, Peiper and Busey [@pitzer1984] has 1.18 at 0 °C and 5.2 mol/kg, and $\varphi$ falls in the cold. The two are of the same size, but this is a weak check, because the table has no value at −21 °C.
:::

## Why the truck stays at home {#sec:osm-truck}

Now we can answer the question of the first page. A dry grain of salt lies on dry ice. How does it start, when there is no brine yet?

Above −21.1 °C ice and dry salt cannot stand side by side in balance. Look at the map: no field has the two together there. Where they touch, both go into a thin film of brine, because $\mu$ of the water is lower in it than in the ice. The film grows as long as there are salt and ice, and as long as heat comes in.

At −25 °C the ice lies lower. To melt it, a brine would need $a_\mathrm{w}$ below 0.783. The strongest brine that table salt can make has about 0.81. There is no such brine, so nothing happens. The grains lie on the ice like sand.

And long before that, a second thing makes the salt weak. How much of it do you need for one kilogram of melted ice?

| temperature, °C | −3 | −5 | −10 | −15 | −20 |
| --- | --- | --- | --- | --- | --- |
| $\ce{NaCl}$ for 1 kg of water, g | 52 | 86 | 164 | 232 | 291 |

At −3 °C a gram of salt melts 19 g of ice. At −15 °C it melts four. @fig:osm-three-salts compares table salt with two others. With calcium chloride and magnesium chloride the lowest point is far colder, because three ions and a strong hold on water bring $a_\mathrm{w}$ down to 0.6 or 0.7. Look also at the last line: Epsom salt gives up at −3.9 °C.

::: figure fig:osm-three-salts {fig=p3-11-three-road-salts width=1}
Three salts for roads and one that is of no use there. Data: [@hall1928].
:::

Where does the salt go in spring? It does not disappear. It runs into ditches, rivers and ground water. In the northern United States most highways got between 1.5 and 4.6 kg on each square metre in a year, if a lane is 3.7 m wide. In 15 of 100 river basins there, the water had at times more chloride than the limit that protects the life in it [@mullaney2009]. The law of this chapter works in the river too, and it is one reason to throw no more than the ice needs.

## The zero of an old scale {#sec:osm-fahrenheit}

The scale of Fahrenheit has its zero at −17.8 °C. Many books tell that this was the coldest mixture of ice and salt that he could make. The map disagrees a little: ice and table salt reach −21.1 °C, which is −6 °F (@fig:osm-fahrenheit). Other books name another salt, ammonium chloride. Some tell of a cold winter in Danzig. We have not opened a paper by Fahrenheit himself, so take all of this as a story. The map is no story. It says that a mixture of ice, brine and hydrate gives the same temperature again and again, and that is what you need for a fixed point of a scale.

::: figure fig:osm-fahrenheit {fig=p3-11-fahrenheit-and-brine width=0.95}
Two scales side by side. The lowest point of ice and table salt is −21.1 °C or −6 °F. It is not the zero of either scale.
:::

::: check chk:osm-map
@fig:osm-check-map has the map of salt and water with four dots.

1. What is there in the cup at each of the four dots? Name the phases.
2. How many freedoms does each of them have at the pressure of the air?
3. Dot B is a cup with 10 percent of salt at −15 °C. How strong is its brine, and which share of the cup is brine?
4. The cup of dot D is warmed. At which temperature does the first liquid come, and how strong is it?
:::

::: figure fig:osm-check-map {fig=p3-11-check-map width=0.9}
For @chk:osm-map.
:::
