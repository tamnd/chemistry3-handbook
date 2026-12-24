---
title: Two heating values
---

A brochure for a boiler says: "Efficiency 108 percent!" Is that a lie, a miracle or a misprint?

It is none of the three. It is a division by the smaller of two numbers. You have seen both numbers already, in @ex:enr-methane.

## How does the water leave? {#sec:enr-how-water-leaves}

When methane burns, two molecules of water are made for each molecule of methane. They are made as a vapour, in a hot gas. What becomes of them later is not the business of the flame. It depends on how cold the smoke gets.

::: figure fig:enr-two-ends-of-the-water {fig=t1-09-two-ends-of-the-water width=1}
The same flame and two ends. On the left the water leaves as a vapour. On the right most of it has become drops, and each molecule that joined a drop has given heat.
:::

If the smoke leaves hot, the water stays a vapour and takes its heat of evaporation along. If the smoke gets cold enough, the water becomes liquid, and this heat stays in the house (@fig:enr-two-ends-of-the-water). So one and the same gas has two honest numbers.

::: definition def:enr-heating-value (Heating value) {lean="none: a definition, with nothing to prove"}
The **heating value** of a fuel is the heat that comes out when a unit of it burns completely with oxygen, and all is at 25 °C before and after. It is counted as a positive number. In the *lower* heating value all water ends as a vapour. In the *higher* heating value all water ends as a liquid.
:::

The step between them is the heat of the water that becomes liquid, 44.0 kJ for each mole or 2.44 MJ for each kilogram of water. So the gap counts the *hydrogen* in the fuel. Pure carbon makes no water at all, and it has only one heating value.

::: figure fig:enr-heating-values-of-five-fuels {fig=t1-09-heating-values-of-five-fuels width=1}
Five fuels, by weight. The full bar is the lower heating value, and the pale part on top is what the water gives when it becomes liquid. The first four are from heats of formation, and the wood is measured.
:::

@fig:enr-heating-values-of-five-fuels has them side by side. For hydrogen the pale part is 18 percent of the lower value, for methane 11 percent, and for dry wood 7.5 percent. The first four come from heats of formation [@nistheats2026; @nistmethane2026; @nistpropaneheat2026], and that of ethanol is from the table of P2 (@sec:hea-the-table). For the wood somebody burned small samples of dry spruce in a closed steel vessel, and there the water becomes liquid again. So the measured 18.7 MJ/kg [@xu2022] is the *higher* value. With 6 percent of hydrogen in the wood [@wikipediawood2026], we get 17.4 MJ/kg for the lower one. The table of the same paper gives the lower value too, and it is the same 17.4.

> *How do we get this?* 1 kg of dry wood has 0.06 kg of hydrogen. It makes $0.06 \times 18.0/2.016 = 0.54$ kg of water. This water would give $0.54 \times 2.44 = 1.3$ MJ. And $18.7 - 1.3 = 17.4$.

Wood that has rained upon is another matter. Its water was never burned, and it has to be evaporated all the same (@exr:enr-wet-wood).

## A cubic metre and a kilowatt hour {#sec:enr-bill}

A gas meter counts cubic metres. A bill counts kilowatt hours. Between them stands a factor, and you can compute it.

::: example ex:enr-cubic-metre (One cubic metre of gas)
*The question.* How much heat is in one cubic metre of methane at 15 °C and 1 atm?

*How many moles?* With the gas law (@eq:gas-ideal) and 288.15 K:
$$ n = \frac{pV}{RT} = \frac{\qty{101325}{Pa}\times\qty{1}{m^3}}{\qty{8.314}{J/(mol.K)}\times\qty{288.15}{K}} = \qty{42.3}{mol} . $$

*How much heat?* The lower value is $42.3 \times 0.8023 = 33.9$ MJ, and the higher one is $42.3 \times 0.8903 = 37.7$ MJ.

*In kilowatt hours?* One kilowatt hour is 3.6 MJ. So one cubic metre has 9.4 kWh or 10.5 kWh, according to the end of the water.

*Look back.* About ten kilowatt hours for a cubic metre: keep this number. It is easy to remember, and it is right for either value within 6 percent.
:::

::: figure fig:enr-bill-in-kilowatt-hours {fig=t1-09-bill-in-kilowatt-hours width=1}
From the meter to the bill. The cubic metres are multiplied by a factor, and the factor belongs to one of the two heating values.
:::

Your own bill has such a factor, if you heat with gas (@fig:enr-bill-in-kilowatt-hours). Look at it. If it is near 9.4, somebody took the lower value, and if it is near 10.5, the higher one. The gas in a pipe is not pure methane, so your factor will differ a little from both. A bill that says only "heating value" has told you half of it.

## More than 100 percent? {#sec:enr-over-hundred}

The efficiency of a boiler is the heat that the water gets, divided by the heat that the fuel brings. The top of this fraction can be measured. For the bottom somebody has to choose one of the two values.

Take 100 kWh of gas, counted with the *lower* value. The same gas has 111 kWh, counted with the *higher* one. Now a good boiler cools the smoke so far that much of the water becomes liquid, and it gives 105 kWh to the house. By the first bottom this is 105 percent. By the second one it is $105/111 = 95$ percent. It is the same boiler on the same day (@fig:enr-over-hundred-percent).

::: figure fig:enr-over-hundred-percent {fig=t1-09-over-hundred-percent width=1}
One boiler and two rulers. The heat that it gives is the same length. It is longer than the short ruler and shorter than the long one.
:::

Nothing has been made out of nothing. The seller counted the heat of the drops at the top of the fraction and left it out at the bottom. With the *higher* value no boiler comes above 100 percent (@mis:enr-more-than-hundred).

*A rule for reading.* Behind each heating value and each efficiency ask: "with the water as a vapour, or as a liquid?" If nobody can tell you, compute both ends. They are 11 percent apart for natural gas.

::: figure fig:enr-check-which-value {fig=t1-09-check-which-value width=1}
Check question. Four sentences from a bill, a brochure and a laboratory. Which one means the higher heating value, and which one the lower?
:::

::: check chk:enr-values
1. Answer the question of @fig:enr-check-which-value.
2. Carbon monoxide burns by $\ce{2CO + O2 -> 2CO2}$. How far apart are its two heating values?
3. A boiler has 88 percent by the higher value of methane. How much is it by the lower one?
4. A bath takes 6 kWh of heat. About how many cubic metres of gas is that, in a boiler that loses nothing?
:::
