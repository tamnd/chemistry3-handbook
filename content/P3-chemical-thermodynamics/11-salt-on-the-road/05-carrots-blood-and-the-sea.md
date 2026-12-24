---
title: Carrots, Blood and the Sea
---

A carrot from the back of the fridge is soft. A night in plain water makes it hard again. In strong sugar water the same carrot gets softer still. With one line on a sheet you can find out how strong the inside of a carrot is, and you do not have to open a single cell.

## The strength of a carrot {#sec:osm-carrot}

Somebody cuts equal sticks, weighs them, and lays each one into sugar water of another strength. After some hours the sticks are weighed again. (@lab:osm-carrot has the safe way to do it.) A stick in plain water has become heavier, and a stick in strong sugar water has become lighter. Somewhere between them there is a strength at which the mass stays the same (@fig:osm-carrot).

::: figure fig:osm-carrot {fig=p3-11-carrot-crossing width=0.95 interactive=p3-carrot-crossing}
How the mass of a stick changes in sugar water. The numbers are invented for this drawing, they are not measured. The line crosses zero at 0.35 mol/L.
:::

At this one strength no water moves. So $\mu$ of the water is the same in the cells and outside. You know the sugar water, because you mixed it. So you know the inside of the carrot as well. In our invented picture the zero lies at 0.35 mol/L, and $cRT$ at 20 °C gives 8.5 bar.

What does the number stand for? Not only for sugar. In the cells there are sugars, salts and acids, and only their number counts. A plant cell also has a firm wall around it. When water comes in, the cell gets tight and pushes back, and this push raises $\mu$ of the water inside. That is what makes a fresh carrot hard. So the crossing tells you $\mu$ of the water in the carrot as a whole, with the push of the walls in it. In @lab:osm-carrot you do this with a real one.

## Cells without a wall {#sec:osm-red-cells}

A red blood cell has no firm wall, only a thin skin. What happens to it in water?

In strong salt water the red cell loses water and wrinkles. In salt water with 9 g/L it keeps its size. In thinner salt water it swells and becomes a ball. In pure water it bursts, and the red colour runs out into the water [@starling1920]. @fig:osm-red-cells shows the four cases. The law behind them is the same as for the two arms of the tube, only here no column rises that could stop the flow.

::: figure fig:osm-red-cells {fig=p3-11-red-cells width=1}
A red blood cell in four liquids. The arrows show where more water goes. A drawing after the description in [@starling1920].
:::

This is why nobody puts pure water into a vein. The bags of a hospital have 9 g of salt in each litre [@dailymed2024]. Such a bag must not be mixed up with one of pure sterile water. The label of that one warns that it breaks red cells when nothing is dissolved in it first [@dailymedwater2022].

::: figure fig:osm-drip {fig=p3-11-drip-bag width=0.85}
The salt water of a hospital in numbers.
:::

How strong is this salt water in the sense of this chapter? One litre has 0.154 mol of $\ce{NaCl}$, or 0.308 mol of ions. The thin rule at 37 °C gives $\Pi = \qty{7.9}{bar}$. The freezing point is −0.53 °C and gives a better number, 7.3 bar (@fig:osm-drip). That is the pressure of the water 73 m below the surface of a lake! It does not press on you, because it is not a pressure in the blood. It would show itself only at a wall with pure water on the other side.

Blood freezes at about −0.56 °C [@starling1920]. @exr:osm-blood asks you what follows for its osmotic pressure.

*But wait.* A solution of urea with the same number of particles bursts red cells as pure water does [@starling1920]. Why? Urea goes through the skin of the cell. So it does not hold the water back outside. Only the particles that *cannot* pass take part in the balance. A list of what is dissolved is not enough. You must also ask the wall.

## How sugar and salt keep food {#sec:osm-food}

Bacteria are cells too, and they live in the water of the food. Take $\mu$ of this water down, and they lose water. The people who control food use $a_\mathrm{w}$ for this. It is measured as you measured activities in Chapter 10, by the vapour over the food.

| | $a_\mathrm{w}$ |
| --- | --- |
| most foods | above 0.95 |
| cheese spread | 0.95 |
| salami | 0.82 |
| soy sauce | 0.80 |
| water with all the salt it can hold, 25 °C | 0.758 |
| peanut butter | 0.70 |

These numbers are from the food office of the United States [@fdawater1984]. The dangerous germ of badly canned food, *Clostridium botulinum*, needs at least about 0.93. Salt and sugar lower $a_\mathrm{w}$, and so does drying (@fig:osm-food). The numbers are here to show an idea, and not to help you to keep food at home. Whether a food is safe depends on more than this one number.

::: figure fig:osm-food {fig=p3-11-jam-and-ham width=1}
A scale of water activity, with foods on one side and salt water on the other. Data: [@fdawater1984].
:::

Now compare with the ice. Water with all the salt it can hold has 0.76, and the brine at −21.1 °C has 0.81. Frost dries, too: at −20 °C the water in any frozen food has the $\mu$ of ice, and this is as low as in a strong brine.

## Drinking water from the sea {#sec:osm-sea}

Put sea water on one side of a wall and pure water on the other. Water flows into the sea water. Press on the sea water with $\Pi$, and the flow stops. Press harder, and it goes *backward*: water leaves the sea water through the wall, and the salt stays behind (@fig:osm-sea). This is called [reverse osmosis]{.idx}. Large factories at the coast do it.

::: figure fig:osm-sea {fig=p3-11-sea-water-press width=1}
Sea water under pressure at a wall that lets only water pass. Below 26 bar water would go into the sea water, above 26 bar it comes out.
:::

::: example ex:osm-sea (The least work for one litre)
Sea water of the usual strength freezes at −1.92 °C [@ioc2010]. How hard must you press, and how much work does a litre of drinking water cost at least?

*The activity.* @eq:osm-freezing-exact gives $a_\mathrm{w} = 0.9815$.

*The pressure at 25 °C.* By @eq:osm-pi-exact
$$ \Pi = -\frac{RT}{V_\mathrm{m}}\ln a_\mathrm{w} = \qty{1372}{bar} \times \qty{0.01867}{} = \qty{25.6}{bar}. $$

*The work.* To press the volume $V$ through the wall at the pressure $\Pi$ takes $\Pi V$:
$$ w = \qty{2.56e6}{Pa} \times \qty{1e-3}{m^3} = \qty{2.56}{kJ}. $$
For a cubic metre this is 2.56 MJ, or 0.71 kWh.

*Is it right?* The work must be the same as the difference in $\mu$, and it is: $-RT\ln a_\mathrm{w} = \qty{46}{J/mol}$, and one litre has 55.3 mol.
:::

This is the least work, and no machine that will ever be built can go below it. Why not? A machine with less work could be coupled to the flow of the U-tube, which *gives* this work, and the two together would run for ever from nothing.

It is the least work for the *first* litre from a large sea. When you take more, the rest gets saltier, and its $\Pi$ climbs. If half of the water is taken, the mean work is 0.99 kWh for a cubic metre (@fig:osm-least-work). @exr:osm-half-the-water derives it.

::: figure fig:osm-least-work {fig=p3-11-least-work-of-water width=0.9}
The least work for a cubic metre of drinking water, against the share of the sea water that is taken as drinking water. Computed for thin salt water with the $\Pi$ of @ex:osm-sea.
:::

Real plants need about 3 kWh in the Mediterranean and 4 kWh in the Gulf, with all pumps and cleaning [@gude2020]. That is three to four times the least work (@fig:osm-plants). Where does the rest go? Water must be pressed faster than at balance, so the pressure lies above $\Pi$. The pumps lose some work, and the sea water must be cleaned first. From a river the same cubic metre costs about 0.3 kWh.

::: figure fig:osm-plants {fig=p3-11-real-plants width=0.95}
The work for a cubic metre of drinking water. Data: [@gude2020] and the computed least work for half of the water.
:::

::: check chk:osm-cell
@fig:osm-check-cell shows a cell in three liquids. The cell holds 0.30 mol/L of particles that cannot pass its skin. The skin lets water and urea pass.

1. Liquid 1 has 0.15 mol/L of table salt. Does the cell swell, shrink or stay?
2. Liquid 2 has 0.30 mol/L of table salt. What happens now?
3. Liquid 3 has 0.30 mol/L of urea. What happens, and why is it not the same as in liquid 1?
4. Which of the three liquids has the highest osmotic pressure in the ideal rule?
:::

::: figure fig:osm-check-cell {fig=p3-11-check-cell width=1}
For @chk:osm-cell. The same cell at the start in three liquids.
:::
