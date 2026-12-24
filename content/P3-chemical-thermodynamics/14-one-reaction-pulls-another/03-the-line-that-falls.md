---
title: The line that falls
---

One row in the table of oxides goes the wrong way. Carbon that burns to $\ce{CO}$ starts at −274 kJ at 298 K and ends at −469 kJ at 1400 K. Every other line climbs or stays flat, and this one falls. So however low the line of a metal lies, the line of carbon comes down to it at some temperature. This one line is the reason why there are iron bridges.

## One gas goes in, two come out {#sec:cou-two-gases}

The slope is $-\Delta S^\circ$, so count the gas:

$$ \ce{2C(s) + O2(g) -> 2CO(g)}. $$ {#eq:cou-carbon-to-co}

One mole of gas goes in and two come out (@fig:cou-one-gas-becomes-two). With the entropies of the report, in J/(mol K),

$$ \Delta S^\circ = 2 \times \qty{197.27}{} - 2 \times \qty{5.74}{} - \qty{205.15}{} = \qty{+177.9}{J/K}. $$

A metal loses a gas and its line rises by 0.2 kJ for each kelvin. Carbon gains one, and its line falls by 0.178 kJ for each kelvin.

::: figure fig:cou-one-gas-becomes-two {fig=p3-14-one-gas-becomes-two width=1}
What happens to the gas. Top: a metal takes one molecule of $\ce{O2}$ into a solid. Middle: carbon makes one molecule of $\ce{CO2}$ from it. Bottom: carbon makes two molecules of $\ce{CO}$ from it.
:::

Carbon can also burn to $\ce{CO2}$. One gas goes in and one comes out, $\Delta S^\circ$ is only +2.9 J/K, and the line is flat. And $\ce{CO}$ itself can burn, $\ce{2CO + O2 -> 2CO2}$. There three gases become two, $\Delta S^\circ$ is −172.1 J/K, and the line rises as if $\ce{CO}$ were a metal. @fig:cou-carbon-three-lines has all three.

::: figure fig:cou-carbon-three-lines {fig=p3-14-carbon-three-lines width=1}
The three lines of carbon, each for 1 mol of $\ce{O2}$. They meet in one point at 978 K.
:::

Is it chance that they meet in one point? No. Take the reaction to $\ce{CO2}$ twice and subtract the reaction to $\ce{CO}$, and you have the third one. So at each temperature the third value is twice the second less the first. Where the first two are equal, the third is equal to them too. At 1000 K this reads $2 \times (-395.9) - (-399.8) = \qty{-392.0}{kJ/mol}$.

Left of 978 K the line of $\ce{CO2}$ is lower than the line of $\ce{CO}$, and right of it the order is turned round. A cool fire makes $\ce{CO2}$ over its coal, and a hot one makes $\ce{CO}$. Chapter 4 of the volume on chemical reactions finds 981 K for this point. It keeps the enthalpy and the entropy of room temperature and takes them from another table, and the difference is only 3 K.

## Where carbon takes over {#sec:cou-who-first}

::: example ex:cou-who-first (From which temperature on?)
Inside the border are a metal oxide and carbon. Gas can leave, and each gas has 1 bar. From which temperature on can carbon take the oxygen of $\ce{SnO2}$, of $\ce{Fe_{0.947}O}$ and of $\ce{ZnO}$?

We look for the crossing of two lines, and we draw a straight piece between two columns of the table.

*Tin.* At 800 K carbon has −395.6 (to $\ce{CO2}$) and tin −409.4, so tin is lower by 13.8 kJ. At 1000 K carbon has −395.9 and tin −367.3, and now carbon is lower by 28.6 kJ. In 200 K the gap changes by 42.4 kJ, so it is zero at
$$ T = 800 + 200 \times \frac{\qty{13.8}{}}{\qty{42.4}{}} = \qty{865}{K}. $$
This is below 978 K, and so it was right to take the line of $\ce{CO2}$.

*Iron.* Above 978 K we need the line of $\ce{CO}$. At 800 K wüstite is lower by $423.6 - 364.4 = \qty{59.2}{kJ}$, at 1000 K carbon is lower by 1.8 kJ. The crossing is at $800 + 200 \times 59.2/61.0 = \qty{994}{K}$.

*Zinc.* The same between 1200 and 1400 K gives \qty{1224}{K}. The report has values for every 100 K, and with them the three crossings come out the same.
:::

@fig:cou-crossings has all the crossings on one axis of temperature. The line of $\ce{Cu2O}$ lies above the line of $\ce{CO2}$ from the left edge of the map on, and $\ce{PbO}$ too. For the balance carbon can take their oxygen at any temperature. At the other end is aluminium oxide. Its line and the line of $\ce{CO}$ have not met at 1800 K, where the report stops. If we draw both on with a ruler, they meet near 2300 K.

::: figure fig:cou-crossings {fig=p3-14-crossings width=1}
The lowest temperature at which carbon can take the oxygen, with each gas at 1 bar. The value of aluminium is a line drawn on beyond the table.
:::

The number 1 bar matters. If the $\ce{CO}$ has less than 1 bar, the line of carbon lies lower, and the oxide gives way at a lower temperature. A pump helps here, and so does a stream of another gas that carries the $\ce{CO}$ away.

## The last oxygen is the hard one {#sec:cou-furnace-gas}

In a furnace a grain of ore seldom touches coal. The gas around it does the work, and the question is how rich in $\ce{CO}$ this gas has to be. Iron ore, $\ce{Fe2O3}$, loses its oxygen in three steps, first to $\ce{Fe3O4}$, then to wüstite, and then to iron. The last step is

$$ \ce{Fe_{0.947}O(s) + CO(g) <=> 0.947Fe(s) + CO2(g)}. $$ {#eq:cou-wustite}

::: example ex:cou-iron (How rich must the gas be?)
Inside the border is a grain of wüstite at 1000 K, and a stream of $\ce{CO}$ and $\ce{CO2}$ flows over it. We ask for the share of $\ce{CO}$ at which nothing changes.

*Two lines.* $\ce{CO}$ takes 1 mol of $\ce{O2}$ with −392.0 kJ and wüstite holds it with −398.0 kJ. @eq:cou-wustite moves half a mole, so
<!-- chb:allow N007 the values come from the report at 1000 K, in data/P3/oxides, and not from the table of the volume -->
$$ \Delta G^\circ = \tfrac12(\qty{-392.0}{} + \qty{398.0}{}) = \qty{+3.0}{kJ/mol}, \qquad K = e^{-\qty{3.0}{}/(\qty{0.008314}{} \times 1000)} = \qty{0.70}{}. $$

*The gas.* Both solids are pure, so $K = p_{\ce{CO2}}/p_{\ce{CO}}$. At balance there are 0.70 parts of $\ce{CO2}$ for one part of $\ce{CO}$. The share of $\ce{CO}$ is
$$ \frac{1}{1 + \qty{0.70}{}} = \qty{0.59}{}. $$
A gas with more than 59 % of $\ce{CO}$ makes iron. A gas with less makes wüstite out of iron.

<!-- chb:allow N007 the values come from the report at 1000 K, in data/P3/oxides, and not from the table of the volume -->
*What we left out.* This is for the real solid with its empty places. For an invented $\ce{FeO}$ with exactly one iron for each oxygen the same report has other values, and they give +9.9 kJ/mol, $K = 0.30$ and 77 %. So always say which oxide you mean.
:::

Here $\Delta G^\circ$ is positive, and the reaction goes all the same when the gas is right. The sign of $\Delta G^\circ$ is about pure gases at 1 bar each. The sign that counts is the one of $\Delta G$ with the real gas in it.

How much $\ce{CO}$ do the steps before need? The same sum with $\ce{Fe3O4}$, −790.0 kJ/mol at 1000 K [@robie1995, page 193], gives the answer:

| Step at 1000 K | Least share of $\ce{CO}$ |
| --- | --- |
| $\ce{Fe2O3}$ to $\ce{Fe3O4}$ | a trace, 0.003 % |
| $\ce{Fe3O4}$ to $\ce{Fe_{0.947}O}$ | 38 % |
| $\ce{Fe_{0.947}O}$ to iron | 59 % |

So the first oxygen goes easily, and the last one is hard. A blast furnace makes use of this. The ore sinks from the top and the gas rises from the bottom. The rich gas meets the wüstite first. When it leaves with 59 % of $\ce{CO}$ it is useless for the last step and still rich enough for the two steps before it, higher up in the furnace. The slowly rising curve of what wüstite needs is in @fig:cou-gas-in-a-furnace.

::: figure fig:cou-gas-in-a-furnace {fig=p3-14-gas-in-a-furnace width=1}
The share of $\ce{CO}$ in a gas of $\ce{CO}$ and $\ce{CO2}$, 1 bar together. The slowly rising curve is what wüstite needs. The steep curve is what hot coal supplies. Both curves meet at 964 K.
:::

The figure also has the other side. Hot coal turns $\ce{CO2}$ back into $\ce{CO}$, and this makes the gas rich again:

$$ \ce{C(s) + CO2(g) <=> 2CO(g)}. $$

At 800 K coal keeps only 9 % of $\ce{CO}$ in the gas, at 1000 K it is 70 % and at 1200 K 98 %. The two curves cross at 964 K, and only above it can coal supply what wüstite needs. In @ex:cou-who-first we had 994 K for the same pair. There the $\ce{CO}$ had 1 bar for itself, and here it has 0.57 bar, with $\ce{CO2}$ as the rest. Less $\ce{CO}$ means a lower temperature, as we said.

## Zinc leaves as a vapour {#sec:cou-zinc}

Zinc boils at 1180 K, and carbon takes its oxygen only near 1220 K. So the metal does not run out at the bottom like tin. It goes away with the gas:

$$ \ce{ZnO(s) + C(s) <=> Zn(g) + CO(g)}. $$

In an open pot the two gases together have 1 bar, half for each. Then $K = 0.5 \times 0.5 = 0.25$ is enough, and this is reached a little earlier, at 1177 K (@fig:cou-zinc-leaves-as-vapour).

::: figure fig:cou-zinc-leaves-as-vapour {fig=p3-14-zinc-leaves-as-vapour width=1}
Zinc and carbon near their crossing. After the kink the line of zinc is steep, and the lines cross at a wide angle. The dashed lines are for gases with 0.5 bar each.
:::

Now think of the way out. The vapour comes to a cooler place together with the $\ce{CO}$, and there the balance lies on the other side. Left of the crossing zinc has the lower line, and it takes the oxygen away from the carbon again. In place of metal you find white oxide and soot. A zinc works has to cool the vapour faster than it can react. So the map says which way a reaction can go, and in a cooler pipe the same map says the opposite.

## The map is not a clock {#sec:cou-not-a-clock}

At 298 K carbon has a lower line than $\ce{Cu2O}$, by 98.8 kJ for 1 mol of $\ce{O2}$. Two such powders that lie mixed in a jar are still two powders after a year. Three pairs like this:

| At 298 K | $\Delta G^\circ$ for 1 mol of $\ce{O2}$, kJ/mol | What we see | Why |
| --- | --- | --- | --- |
| $\ce{Cu2O}$ and carbon | −98.8 | two powders for years | the oxygen cannot leave its place in the crystal |
| coal in air | −394.4 | a heap of coal | the first step needs a high temperature |
| aluminium in air | −1054.9 | bright foil | a thin closed layer of oxide covers the metal |

The map says where the balance is. It has no word on how long the way takes. A "no" of the map is final for these pressures and this temperature. A "yes" is only a permission. How fast things go is the subject of the volume on kinetics.

## The order of the metals {#sec:cou-order-of-metals}

Now to the question of the first page. @fig:cou-metals-in-history has four metals, with the year of the oldest finds that we know and the lowest temperature from the map.

::: figure fig:cou-metals-in-history {fig=p3-14-metals-in-history width=1}
The oldest date against the lowest temperature at which carbon can do it. Copper stands at the left edge, because its oxide gives way at any temperature. Dates after [@radivojevic2021], [@erbsatullo2019] and [@kvande2014]; the tin is in bronze.
:::

The harder a metal holds its oxygen, the later it came. The map gives a good reason for this, and it is still not the whole story.

- *The metal has to flow or be forged.* Copper oxide gives its oxygen away in a mild fire, but copper melts only at 1358 K. A copper maker needed a hotter fire than the map asks for. Iron melts at 1809 K, and early furnaces gave no liquid iron. They gave a spongy lump that a smith had to hammer.
- *There must be ore.* Tin ore is easy to reduce and rare. Many places had copper for a long time and no tin.
- *Four points are not many.* The same order would also come out if people learned to make hotter and hotter fires, and this did happen. The map says why hotter fires were needed.

For aluminium the fire of carbon ends. At 2300 K an oven hardly holds. The way out was another partner that shares electrons and not oxygen. A dynamo pulls them out of the oxide ions and pushes them onto the metal. How strong must it pull? At 1200 K the gap between aluminium and carbon that burns to $\ce{CO2}$ is $863.5 - 396.1 = \qty{467.4}{kJ}$ for 1 mol of $\ce{O2}$, and four moles of electrons move:

$$ E = \frac{\qty{467400}{J/mol}}{4 \times \const[5]{F}} = \qty{1.21}{V}. $$

@est:cor-hot-cell in the volume on chemical reactions has 1.20 V for 1233 K from other tables. So aluminium waited for a cheap current, and that came with the dynamo at the end of the 19th century [@kvande2014].

## Hydrogen in place of carbon {#sec:cou-hydrogen}

Every tonne of iron from carbon leaves $\ce{CO2}$ in the air. Can hydrogen do it? Its line, $\ce{2H2 + O2 -> 2H2O}$, has −385.2 kJ at 1000 K. For wüstite this gives

$$ \ce{Fe_{0.947}O + H2 <=> 0.947Fe + H2O}, \qquad \Delta G^\circ = \tfrac12(\qty{-385.2}{} + \qty{398.0}{}) = \qty{+6.4}{kJ/mol}, $$

and $K = 0.46$. The gas needs more than 68 % of hydrogen, against 59 % for $\ce{CO}$. So at 1000 K hydrogen is a little weaker, and it works. In @fig:cou-hydrogen-for-iron its line rises more slowly than the line of burning $\ce{CO}$, because $\ce{H2}$ has so little entropy that the step to $\ce{H2O}$ gains more of it than the step from $\ce{CO}$ to $\ce{CO2}$. At 1113 K they cross, and above it hydrogen is the stronger one.

::: figure fig:cou-hydrogen-for-iron {fig=p3-14-hydrogen-for-iron width=1}
Two gases that take the last oxygen of iron. Left: the lines for 1 mol of $\ce{O2}$. Right: the share of the gas that wüstite needs.
:::

What leaves the furnace is water. But the hydrogen has to come from somewhere. If it comes out of water, the same line has to be climbed again, with a current. The map lets us move the bill to another place, and it does not make it smaller.

::: check chk:line-that-falls
1. A reaction makes 3 mol of gas from 1 mol of gas. Does its line on the map rise or fall? Is it steeper than the line of $\ce{2C + O2 -> 2CO}$?
2. @fig:cou-check-carbon has the two lines of an invented metal M and of carbon. From which temperature on can carbon make M? What does a pump change?
3. At 1000 K a gas has 50 % $\ce{CO}$ and 50 % $\ce{CO2}$. A piece of iron and a piece of $\ce{Fe2O3}$ lie in it. What happens to each one?
:::

::: figure fig:cou-check-carbon {fig=p3-14-check-carbon width=0.8}
For the questions. The metal M is invented, the line of carbon is real.
:::
