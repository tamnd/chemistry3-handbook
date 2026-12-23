---
title: A metal from clay
---

On 6 December 1884 the last stone of the Washington Monument got its tip, a pyramid of 100 ounces of metal. The builders wanted a precious metal, and they chose aluminium. An ounce cost 1.10 dollars, the same as an ounce of silver [@nps2026]. In 2024 a whole kilogram cost less than 3 dollars [@usgs2025], and we wrap bread in it. What happened between?

It was not that somebody found more of it. Aluminium is in clay and in most rocks. In the crust of the Earth only oxygen and silicon are more common. But it is always tied to oxygen, and the trouble is to get it out. The best ore is bauxite. From 5.1 kg of it a plant washes out 1.9 kg of clean aluminium oxide, and in this there is 1 kg of metal [@doe2007].

You know how iron comes out of its ore. Hot carbon takes the oxygen. With aluminium oxide this works only near 2000 °C, because this oxide holds its oxygen so firmly. A current should do it, then. But we cannot use water. On the ladder of Chapter 11 aluminium stands far above hydrogen, so the water would take every electron, and we would get gas. This is the case of sodium in @sec:cor-who-first. There must be no water, only a melt. And the pure oxide, called [alumina]{.idx}, melts only above 2000 °C [@doe2007].

The way out is a salt. Cryolite, $\ce{Na3AlF6}$, melts much lower, and the melt dissolves alumina as water dissolves sugar. In February 1886 Charles Martin Hall, fresh from college, put a current through such a melt and found metal. Two months later Paul Héroult did the same in France [@nps2026]. All new aluminium is still made in their way, in cells like the one of @fig:cor-aluminium-cell.

::: figure fig:cor-aluminium-cell {fig=p2-12-aluminium-cell width=1}
A cut through a cell for aluminium. The gap between carbon and metal is 4 to 5 cm in a box more than 3 m wide, so here it is drawn much too large. After [@doe2007].
:::

Read the drawing from below. Electrons come in through the floor. They reach a lake of melted aluminium, and this lake is the cathode. At its surface aluminium in the bath takes three electrons for each atom and joins the lake. The metal is heavier than the bath, so it stays at the bottom, where the air cannot reach it. Once in a while a pipe sucks some of it out. At the top the anodes are blocks of carbon. There oxygen leaves the bath, but not as oxygen gas. It takes the carbon with it:
$$ \ce{2Al2O3(sln) + 3C(s) -> 4Al(l) + 3CO2(g)} $$

Here (sln) says that the oxide is dissolved in the melt. It is not (aq), because no water is there.

So the anode is eaten, slowly, and workers put in a new one every four weeks.

## Why burn the anode? {#sec:cor-why-carbon}

That looks like waste. A block of metal would last. But look at what the carbon does for the voltage. We take the energies of formation from the table and divide by $zF$, as in @ex:cor-water. For four atoms of aluminium $z$ is 12.

| Reaction, at 25 °C | $\Delta G$ for 4 mol Al | Least voltage |
|:--|--:|--:|
| $\ce{2Al2O3(s) -> 4Al(s) + 3O2(g)}$ | 3165 kJ | 2.73 V |
| $\ce{2Al2O3(s) + 3C(s) -> 4Al(s) + 3CO2(g)}$ | 1982 kJ | 1.71 V |

Carbon that becomes $\ce{CO2}$ goes far downhill. Its way down pays for a part of the way up of the aluminium, and that saves a volt. The heat helps too:

::: estimate est:cor-hot-cell (The same reaction at 960 °C)
How large is the least voltage in the hot cell?

Two solids go in and a gas comes out, so the entropy grows, by 635 J/K for four moles of aluminium. The enthalpy is \qty{2171}{kJ}. We take both from the table at 25 °C and pretend that they do not change on the way up. At \qty{1233}{K}
$$ \Delta G = 2171 - 1233 \times \qty{0.635}{} = \qty{1388}{kJ}, \qquad E = \frac{\qty{1388000}{J/mol}}{12 \times \const[5]{F}} = \qty{1.20}{V}. $$
The engineers use 1.2 V too [@doe2007]. We left out that the aluminium melts, and it hardly matters.
:::

Is this a present from nature? No. The energy that the current does not bring now comes in as heat, and in this cell the current makes the heat as well.

## The bill for one kilogram {#sec:cor-aluminium-bill}

::: example ex:cor-aluminium (One kilogram of aluminium)
How much charge does it take, and how much energy?

One kilogram is $1000/26.98 = \qty{37.1}{mol}$. Each atom takes three electrons, so
$$ Q = 3 \times \qty{37.1}{mol} \times \const[5]{F} = \qty{1.07e7}{C}. $$
Divide by the 3600 seconds of an hour, and it is 2980 A h. This is fixed, whatever the voltage is. The energy is charge times voltage, and one kilowatt hour (kWh) is 3.6 MJ. At the least voltage it would be
$$ \qty{2980}{A.h} \times \qty{1.20}{V} = \qty{3.6}{}\ \mathrm{kWh}. $$
A real cell runs at about 4.6 V, and then it is 13.7 kWh, if no electron is lost.
:::

Two things make this number large, and you have met both. One mole of aluminium is light, and it takes three electrons. One kilogram of copper needs only 840 A h. So a cell for aluminium needs a huge current. The largest cells take 500,000 A. By our law that is 4030 kg in a day. But some of the new metal meets the $\ce{CO2}$ in the bath and becomes oxide again. Of 100 electrons about 95 make metal that stays, so the cell gives 3830 kg. For the same reason a kilogram takes $13.7/0.95 = 14.4$ kWh in a real cell [@doe2007].

And the voltage? @fig:cor-aluminium-energy shows where it goes. The reaction takes a quarter of it. The largest piece is the bath, the few centimetres of melted salt between carbon and metal.

::: figure fig:cor-aluminium-energy {fig=p2-12-aluminium-energy width=1}
The 4.6 volts of a typical cell, and the same bar in kWh for one kilogram when no electron is lost. Only the blue part is the reaction. The numbers are from [@doe2007], and we put some small pieces together.
:::

Why does nobody push the carbon closer to the metal? People try. But the lake of metal is not still, the large current makes it move, and if it touches the carbon the current runs through without making anything. And the loss has a use. Nothing else heats this cell. The bath stays liquid because it resists the current.

If you count the heat that must go in anyway, the least is not 3.6 but 6.0 kWh for a kilogram. A typical cell of 1948 used almost 19, one of 1999 used about 13 [@doe2007]. So half of the way to the least has been walked.

## An old can {#sec:cor-can-again}

Take an empty can. It weighs perhaps 14 g, but put yours on a scale. New aluminium for it took $0.014 \times 14.4 = 0.20$ kWh in the cell, and that is a lamp of 10 W for 20 hours. A recycling plant melts the can in a furnace, at more than 660 °C, with filters for the smoke of the paint. What has to happen there? The metal must become hot and melt, and nothing more. There is no oxygen to take away, no reaction, no electron to lift. The least for that is 0.39 kWh for a kilogram, down from 6.0. @fig:cor-can-again has the real numbers.

::: figure fig:cor-can-again {fig=p2-12-can-again width=0.85}
One kilogram of aluminium in the United States in 2003. The grey bars also count the fuel of the power plants and the carbon of the anodes. The upper pair is the whole way from the ore. Data from [@doe2007].
:::

A furnace loses much of its heat, but the old can still wins by a factor of ten. If you count the coal and gas behind the electricity, the factor is above twenty. In a can lies the work of 2980 A h for each kilogram, already done. That is why somebody will pay you for a bag of them. In the United States in 2024 more than four of every five kilograms of the aluminium that was made came from scrap [@usgs2025].

The can has a second secret. Aluminium stands so high on the ladder that it should burn away in air and water, and the skin of @sec:cor-skin stops it. So the same firm hold on oxygen that makes the metal expensive also keeps it for the next can.

::: check chk:aluminium
1. In the cell, is the lake of metal the anode or the cathode? Into which part do the electrons go first, coming from the source?
2. An inventor claims that he makes aluminium from alumina in hot water, with 3 V. What would come at his cathode?
3. Another plant lowers its voltage from 4.6 V to 4.2 V. Does it need fewer ampere hours for a kilogram? Fewer kilowatt hours?
4. A new kind of anode is not eaten and gives oxygen gas. What is better about it, and what is worse?
:::

A cell for aluminium cannot rest in the evening. Without its current it grows cold, and the bath becomes a block of salt. Other work can wait for the wind. The last section asks what you can do with electricity that comes when nobody needs it.
