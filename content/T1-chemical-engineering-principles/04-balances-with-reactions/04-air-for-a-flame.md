---
title: Air for a flame
---

A technician puts a thin tube into the chimney of a boiler and reads one number: 4 percent oxygen. Then she says: "You heat about a fifth more air than you need." How can she know this? Nobody has measured the air, and nobody has measured the gas.

## How much air is enough? {#sec:rxb-enough-air}

Methane needs two molecules of oxygen:
$$ \ce{CH4 + 2O2 -> CO2 + 2H2O} . $$
Oxygen does not come by itself. It comes with nitrogen, and in this section we take air as 21 percent oxygen and 79 percent nitrogen, with the little argon counted as nitrogen. So with each mole of oxygen come $79/21 = 3.76$ mol of nitrogen, whether you want them or not. For one mole of methane you need
$$ \frac{2}{\qty{0.21}{}} = \qty{9.52}{mol} $$
of air. At the same pressure and temperature equal amounts of gas have equal volumes. So one litre of gas needs almost ten litres of air. In mass, it is 17 kg of air for each kilogram of methane.

::: figure fig:rxb-air-exactly-enough {fig=t1-04-air-exactly-enough width=1}
One molecule of methane with the air that it needs, and the same with half as much air again. The extra oxygen comes out as it went in. The nitrogen always does.
:::

This smallest amount of air is the *needed* air (@fig:rxb-air-exactly-enough, left). A real flame gets more than this. Gas and air never mix perfectly, and with too little oxygen the carbon does not get its second oxygen atom. Then carbon monoxide comes out, a poisonous gas (@fig:rxb-too-little-air). So a boiler is set with a little more air than the sum says.

::: figure fig:rxb-too-little-air {fig=t1-04-too-little-air width=1}
Four molecules of methane with seven molecules of oxygen, one too few. Two molecules of carbon monoxide are among the products. No nose can find them.
:::

::: definition def:rxb-excess-air (Excess air) {lean="none: a definition, with nothing to prove"}
The **excess air** $e$ is the air beyond what the complete reaction needs, as a share of what it needs:
$$ e = \frac{\text{air in} - \text{air needed}}{\text{air needed}} . $$ {#eq:rxb-excess}
:::

An excess of 20 percent means 1.2 times the needed air. The same number holds for the oxygen, because air is always the same mixture. The base of the percentage is what is *needed*, and it does not matter whether all of the fuel burned.

Why not take a lot more air, to be on the safe side? All of this air goes in cold and leaves hot. It carries heat up the chimney. Chapter 9 counts the heat, and there you will see that too much air costs money, and too little costs more than money.

::: remark rem:rxb-opening-for-air (Never close an opening for air)
**Never close, cover or tape an opening for air, a vent or a chimney to save heat, and burn nothing indoors that is made for outdoors.** A flame that gets too little air makes carbon monoxide. This gas has no colour and no smell, and it kills people in closed rooms. Its first signs are headache, dizziness and feeling sick, and they may get better when you go out [@nhscarbonmonoxide2025].

If the alarm sounds, or if several people in one home get a headache or feel sick together: **everybody goes out at once. Then call the emergency number from outside. Nobody goes back in before the helpers say so.** Only a trained person opens a boiler or changes the way it gets its air. Volume F2 has a page about this gas and its alarm.
:::

## What goes up the chimney {#sec:rxb-chimney}

Give one mole of methane 20 percent more air than it needs. Then $1.2 \times 2 = 2.4$ mol of oxygen go in, and $2.4 \times 3.762 = 9.03$ mol of nitrogen go with them.

::: example ex:rxb-flue-gas (The gas in the chimney)
*The question.* Methane burns completely with 20 percent excess air. What is in the chimney, wet and dry?

*The basis* is 1 mol of methane, and the extent is 1 mol.

| Substance | In, mol | Change, mol | Out, mol | Wet gas | Dry gas |
| ------------- | ---: | ---: | ----: | -----: | -----: |
| $\ce{CH4}$ | 1.00 | $-1$ | 0 | 0 | 0 |
| $\ce{O2}$ | 2.40 | $-2$ | 0.40 | 3.2 % | 3.8 % |
| $\ce{N2}$ | 9.03 | 0 | 9.03 | 72.6 % | 86.6 % |
| $\ce{CO2}$ | 0 | $+1$ | 1.00 | 8.0 % | 9.6 % |
| $\ce{H2O}$ | 0 | $+2$ | 2.00 | 16.1 % | none |
| together | 12.43 | 0 | 12.43 | 100 % | 100 % |

*Check.* The oxygen atoms: $2 \times 2.40 = 4.80$ go in, and $2 \times 0.40 + 2 \times 1.00 + 2.00 = 4.80$ come out. The nitrogen is the same on both sides.
:::

*Dry* means that the water was taken out before the gas was measured. Most meters do this, and you met the two ways of counting in Chapter 2 (@sec:ucf-wet-and-dry). The amount of oxygen is 0.40 mol in both columns. Only the whole is smaller, 10.43 mol and not 12.43 mol. A number for a chimney without one of the words *wet* or *dry* is not a number yet.

## Read it backwards {#sec:rxb-backwards}

Now you can do what the technician did. She knows the oxygen of the dry gas and wants the excess.

::: figure fig:rxb-chimney-as-instrument {fig=t1-04-chimney-as-instrument width=1}
The chimney as an instrument. One number is read, and it tells how much air came in, although nobody measured the air.
:::

::: figure fig:rxb-flue-gas-against-air {fig=t1-04-flue-gas-against-air width=1 interactive=rxb-air-slider}
Oxygen and carbon dioxide in the dry chimney gas of methane, against the excess air. More air means more oxygen and less carbon dioxide. In the moving version you set the air and read the meter.
:::

Do the example again for other amounts of air, and draw the results. You get @fig:rxb-flue-gas-against-air. The curve of the oxygen starts at zero and rises. So each reading belongs to one excess, and you can go through the picture from the curve down to the axis.

| Oxygen in the dry gas, % | 0 | 2 | 3 | 4 | 6 | 8 |
| ------------------ | ---: | ---: | ---: | ---: | ---: | ---: |
| excess air, % | 0 | 9.4 | 14.9 | 21.1 | 35.8 | 55.1 |

A reading of 4 percent means 21 percent excess, "about a fifth" (@fig:rxb-chimney-as-instrument). You can also use a formula. If $y$ is the share of oxygen in the dry gas, then for methane
$$ e = \qty{0.895}{}\, \frac{y}{\qty{0.21}{} - y} . $$ {#eq:rxb-excess-from-oxygen}
@exr:rxb-derive-excess asks you to find it. Look at the bottom: when the reading comes near 21 percent, the excess grows without end. This is a chimney that carries nothing but air.

::: example ex:rxb-from-oxygen-to-air (More oxygen in the chimney)
*The question.* Yesterday the meter showed 3 percent of oxygen in the dry gas, and today it shows 6 percent. The fuel is methane both times. Does the boiler get more air today, or less?

*From the table.* 3 percent means 14.9 percent excess, and 6 percent means 35.8 percent excess. The boiler gets *more* air today, $1.358/1.149 = 1.18$ times as much for the same gas.

*Why "less" is tempting.* The thought goes: the oxygen was not used, so the flame got less of it. But the flame took what it needed, 2 mol for each mole of methane, on both days. The oxygen in the chimney is what was *left over*. If more is left over, more was brought.

*Look back.* The meter cannot tell *where* the air came in. Air that leaks into the chimney behind the flame gives the same reading, and the flame never saw it. And a meter for oxygen does not see carbon monoxide. A good number here does not say that the gas is free of it, and an alarm for carbon monoxide is another instrument.
:::

There is a second way which needs no formula and no knowledge of the fuel. It uses the nitrogen. Nitrogen goes through the flame, and as good as none of it reacts. So the nitrogen of the chimney tells you how much air came in.

::: figure fig:rxb-nitrogen-is-the-tie {fig=t1-04-nitrogen-is-the-tie width=1}
Nitrogen goes through unchanged. It ties the gas in the chimney to the air at the opening.
:::

Take 100 mol of the dry gas of the example: 86.6 mol of nitrogen, 3.84 mol of oxygen, 9.59 mol of carbon dioxide. With 86.6 mol of nitrogen came $86.6 \times 21/79 = 23.0$ mol of oxygen. Of these, 3.84 mol are left over, so 19.2 mol were used. The excess is
$$ e = \frac{\qty{3.84}{}}{\qty{19.2}{}} = \qty{0.20}{} , $$
as it must be. A substance that goes through a box without a change is called a *tie*, because it ties one stream to another (@fig:rxb-nitrogen-is-the-tie). Look for a tie first, whenever you meet a flame.

One warning. This way holds if the fuel has no nitrogen of its own and burns completely. If there is carbon monoxide in the chimney, some of the needed oxygen was not used, and you must count it.

::: figure fig:rxb-check-more-air {fig=t1-04-check-more-air width=1}
Check question. Two boilers burn the same gas. One chimney shows 2 percent of oxygen in the dry gas, the other one 8 percent. Which one heats more air for nothing?
:::

::: check chk:rxb-air
1. Answer the question of @fig:rxb-check-more-air, and give both numbers of the excess.
2. A flame gets exactly the needed air, and all of the gas burns. What does the oxygen meter show?
3. Two boilers use the same amount of air for the same gas. One meter works with wet gas, the other one with dry gas. Which one shows the larger number for the oxygen?
4. "To save heat, we have taped the air opening in the kitchen, where the gas heater is." What do you say, and what is the reason?
:::
