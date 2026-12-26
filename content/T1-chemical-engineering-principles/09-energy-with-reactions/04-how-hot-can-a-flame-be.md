---
title: How hot can a flame be?
---

A gas flame burns in ordinary air. How hot can it get? You could look it up. But you have everything that you need to compute it, and the answer comes out of one picture: a box that nobody lets out of.

## Heat that has nowhere to go {#sec:enr-nowhere}

In a boiler the water takes the heat. Now take the water away, and wrap the flame so well that no heat gets out (@fig:enr-heat-has-nowhere-to-go). The reaction still gives 802.3 kJ for each mole of methane. Where does this heat go?

There is only one place left. It stays in the gas that the reaction has made, and it warms this gas from 25 °C up to some temperature. Which one? The one at which the warming has used up all the 802.3 kJ.

::: figure fig:enr-heat-has-nowhere-to-go {fig=t1-09-heat-has-nowhere-to-go width=1}
The flame as a box without a way out for heat. All that the reaction gives has to stay in the smoke.
:::

::: definition def:enr-flame-temperature (Adiabatic flame temperature) {lean="none: a definition, with nothing to prove"}
The **adiabatic flame temperature** is the temperature that the products of a complete combustion get when no heat leaves them and no work is done. For streams that come in at 25 °C it is the solution $T$ of
$$ \sum_\mathrm{out} \dot n_i\,\Delta h_i(T) = -\,\dot\xi\,\Delta_\mathrm{r}H . $$ {#eq:enr-flame}
:::

*Adiabatic* is Greek and means "not to be passed through". It is the word for a wall that lets no heat through. @eq:enr-flame is nothing new. It is @eq:enr-flow with a zero on the left.

Take the lower heating value here. In a flame all water is a vapour, far above any dew point.

## Find it with a table and a guess {#sec:enr-guess}

You cannot solve @eq:enr-flame for $T$ in one step, because the warming of each gas is a curve and not a straight line. You do what everybody does: guess, compute, look if it was too much or too little, and guess again.

::: example ex:enr-flame (The flame in exactly enough air)
*The question.* Methane burns with exactly the air that it needs. All comes in with 25 °C, and no heat gets out. How hot does the gas get?

*The smoke* is 1 mol of carbon dioxide, 2 mol of water and $2 \times 3.76 = 7.52$ mol of nitrogen.

*First guess: 1500 °C.* From the table of @sec:enr-sea-level
$$ \qty{77.8}{} + 2 \times \qty{61.4}{} + \qty{7.52}{} \times \qty{48.0}{} = \qty{562}{kJ} . $$
There are 802 kJ to be put somewhere, so the gas gets hotter than this.

*Second guess: 2000 °C.*
$$ \qty{108.0}{} + 2 \times \qty{87.0}{} + \qty{7.52}{} \times \qty{66.0}{} = \qty{778}{kJ} . $$
Still 24 kJ too little.

*The rest.* The last 500 degrees took $778 - 562 = 216$ kJ, so one degree takes 0.43 kJ. For 24 kJ this is another 55 degrees, and the answer is about 2055 °C. A finer table gives 2053 °C.

*Look back.* In the second guess 496 of the 778 kJ are in the nitrogen. It does not burn, and it takes more than half of the heat.
:::

::: figure fig:enr-enthalpy-of-the-smoke {fig=t1-09-enthalpy-of-the-smoke width=1}
The guess as a picture. The curve is the heat that sits in the smoke of one mole of methane. The level line is the heat that the reaction gives. They cross at the flame temperature.
:::

@fig:enr-enthalpy-of-the-smoke does it without any guess. Draw the curve once, and you can use it for each amount of heat. If the boiler has already taken half of the 802 kJ, go to 401 kJ on the left axis and read the temperature of the smoke there. It is about 1115 °C.

## The air cools the flame {#sec:enr-air-cools}

Now the question from the beginning. Somebody gives the flame twice as much air as it needs. What happens?

All the methane burns before and after, so the heat is the same 802 kJ. But now it has to warm more gas. The smoke of the exact air is 10.52 mol, and that of twice the air is 20.05 mol. *The same heat in twice as much gas:* the flame gets much colder. It has 1207 °C and not 2053 (@fig:enr-flame-against-air).

::: figure fig:enr-flame-against-air {fig=t1-09-flame-against-air width=1}
The temperature of a flame of methane that loses no heat, against the air. The top is at exactly enough air. The left side, with too little air, is another sum and is not drawn.
:::

| Excess air, % | 0 | 20 | 50 | 100 |
| ------------------ | ---: | ---: | ---: | ---: |
| smoke, mol for 1 mol of methane | 10.5 | 12.4 | 15.3 | 20.0 |
| flame that loses no heat, °C | 2053 | 1796 | 1515 | 1207 |

Did you predict "hotter"? There is a good reason for this answer. You blow on glowing charcoal, and it glows brighter. That is true, and it is another case. The charcoal has too *little* air, and each extra bit of air lets more carbon burn, so more heat is made in each second. The gas flame of our question already has enough. The extra air has nothing to burn, and it only takes heat to get warm.

::: figure fig:enr-nitrogen-warms-too {fig=t1-09-nitrogen-warms-too width=1}
What a flame of two molecules of methane has to warm, drawn as particles. With exactly enough air there are 15 molecules of nitrogen for 6 molecules that the reaction has made. With twice the air there are 30, and four molecules of oxygen are left over.
:::

And without the nitrogen? People who weld give the flame pure oxygen. Then there is hardly anything to warm but the products themselves, and the flame is far hotter (@fig:enr-nitrogen-warms-too shows what is missing). How much hotter? The next section needs this question.

## The real flame is colder {#sec:enr-real-flame}

Our account for a flame with pure oxygen says 4936 °C. A list of measured flames from 1911 has 2200 °C for the gas of the towns with oxygen [@britannica1911flame]. What went wrong?

The numbers of the table are right. The *reaction* is wrong. We said that all methane becomes carbon dioxide and water. But at such temperatures the molecules bump into each other so hard that some of them come apart again, into carbon monoxide, hydrogen, oxygen and single atoms. Coming apart takes heat. So the heat goes into pieces of molecules and not into the temperature.

::: remark rem:enr-real-flame (What the account does not know)
The account of this chapter lets the reaction run to the end. Up to about 1500 °C this is nearly right. Above it, more and more molecules come apart, and the real flame is colder than this account says. In air the difference is about 100 degrees at the top of the curve. With pure oxygen the account is of no use any more.

And no real flame is wrapped up. It shines, it touches metal, and it gives heat away while it burns. That is what a flame is for.
:::

How large is the difference in a flame that somebody has measured? A German laboratory burned methane and air over a cooled plate and measured the temperature with laser light, 15 mm above the plate [@dlrflames2026]. @fig:enr-real-flame-is-colder shows the points beside our curve.

::: figure fig:enr-real-flame-is-colder {fig=t1-09-real-flame-is-colder width=1}
Our account, a better account, and measured flames. In the better one molecules may come apart. The points are flames above a cooled plate, and several gas flows were measured for the same air.
:::

With exactly enough air our account says 2053 °C. The program of the laboratory lets the molecules come apart, and it says 1953 °C. The hottest measured point has 1827 °C, and the coldest one 1517. Why so different? The cooled plate takes heat from the flame. When little gas flows, the plate takes a large share of the heat, and the flame is cold. When much gas flows, it takes a small share. So the points climb towards the better account and do not reach it. This is no failure of the measurement. The points show how much heat the plate took.

::: figure fig:enr-history-measured-flame {fig=t1-09-history-measured-flame width=1}
How the flame got its number. Four measurements of coal gas in a Bunsen burner, as a list of 1911 has them, and the pair of wires that was used most.
:::

*How a flame got its number.* What kind of thermometer survives a flame? An encyclopedia of 1911 names two kinds. One reads the light of the flame. The other one, used most, is named after Le Chatelier and has two wires, one of platinum and the other of platinum with a tenth of rhodium [@britannica1911flame]. Where the wires touch, a small voltage appears, and it grows with the temperature. For coal gas in a Bunsen burner the article has four results: 1770 °C from 1896, 1830 from 1899, 1780 from 1902 and 1871 from 1905 (@fig:enr-history-measured-flame). Could one not *compute* the number? The article says that the data for it are still missing. The heat that hot gases take was not known well enough, and neither was how far the molecules come apart. These are the two things that this section is about.

Think about the wire for a moment. It sits in the flame and glows. So it sends out heat, and it is colder than the gas around it. A thermometer measures its own temperature, and nothing else.

::: figure fig:enr-check-flame {fig=t1-09-check-flame width=1}
Check question. Three curves of the heat in the smoke, one for exactly enough air, one for 50 percent more and one for twice the air. Which is which, and how do you find the flame temperatures?
:::

::: check chk:enr-flame
1. Answer the question of @fig:enr-check-flame.
2. The air is warmed to 200 °C by the smoke before it meets the gas. Does the flame temperature rise, fall or stay?
3. Why do we take the lower heating value for a flame, also for a boiler that condenses?
4. A flame with 20 percent excess air has 1796 °C by our account, and the smoke leaves the boiler with 150 °C. Where is the heat between the two?
:::
