---
title: A cell that is fed
---

A battery brings its partners in a box. When they have reacted, the work is over. Now make two holes in the box. Through one hole you feed hydrogen, through the other one air, and the water goes away. This cell is never empty, as long as somebody feeds it.

## Gas in, water out {#sec:pwr-gas-in}

::: definition def:pwr-fuel-cell (Fuel cell) {lean="none: a definition, with nothing to prove"}
A **fuel cell** is a galvanic cell whose partners come in from outside while it works, and whose products leave it. With hydrogen and an acid wall the two electrodes do
$$ \ce{H2 -> 2H+ + 2e-} \qquad\text{and}\qquad \ce{1/2O2 + 2H+ + 2e- -> H2O}. $$
Hydrogen gives electrons away at the anode, and oxygen takes them at the cathode.
:::

Nothing burns in there. The hydrogen and the oxygen never meet as gases. Look at @fig:pwr-inside-a-fuel-cell and follow one molecule of hydrogen. It creeps through a felt of carbon fibres to a grain of platinum, and there it breaks up. Its electrons take the metal and your motor. Its two ions $\ce{H+}$ go through the wall, a thin sheet of a polymer with water in it. On the other side they meet the electrons and an oxygen again.

::: figure fig:pwr-inside-a-fuel-cell {fig=p7-13-inside-a-fuel-cell width=1}
One cell of a stack, cut open, not to scale. Gas comes in through channels and spreads in the felt. The step happens at grains of platinum on both faces of the wall. Ions cross the wall, and electrons must go round.
:::

Each part of the cell belongs to one loss of the last section. The platinum is there for the step, above all for the slow step of the oxygen. The wall is thin because of the walk. The felt keeps the way of the gas short.

One thing in the picture is new. The wall carries ions only when it is wet, and it is dry in one corner and flooded in another (@fig:pwr-water-in-the-wall). Each $\ce{H+}$ that walks takes water along to the oxygen side, and more water is made there. If too much of it stays, drops close the felt, and the way gets long. If too little stays, the wall dries, and its resistance climbs [@wikipediapemfuelcell2026]. So a fuel cell needs somebody who looks after its water, at each load anew. This is one reason for the bow in @fig:pwr-fit-and-left-over that we cannot test here.

::: figure fig:pwr-water-in-the-wall {fig=p7-13-water-in-the-wall width=1}
Water in the wall. Each ion that walks to the oxygen side takes water with it, and some of the water walks back by itself. The number of molecules at one ion is only an example.
:::

## One point, all the numbers {#sec:pwr-one-point}

Take one dot of the curve: 1.442 A/cm² at 0.655 V. The cell has 280 cm², so the current is 403 A. Now you need nothing but Faraday's law and @law:ent-heat-of-a-cell.

::: example ex:pwr-one-point (Litres, grams and watts at one dot)
*Hydrogen.* Two electrons for each molecule: $403.8/(2\times96{,}485) = 2.09\times10^{-3}$ mol each second. That is 4.2 mg.

*Work.* $0.655\times403.8 = \qty{264}{W}$.

*Heat.* $(1.481 - 0.655)\times403.8 = \qty{333}{W}$, if the water leaves as a liquid.

*Water.* As many moles as hydrogen: $2.09\times10^{-3}\times60\times18.02 = \qty{2.26}{g}$ each minute.
:::

| In one minute | goes in | comes out |
| --- | --- | --- |
| hydrogen | 3.1 L | none, if the gas goes round again |
| oxygen | 1.6 L | what the cell does not use |
| water | what the gases bring | 2.3 g more |
| energy | 35.9 kJ in the hydrogen | 15.9 kJ of work and 20.0 kJ of heat |

Table: One cell of the stack at 403 A. Volumes at 25 °C and 1 bar. Computed from the charge.

Look at the last row. This good cell is a better heater than a motor. A car with it needs a large radiator, and a house can use the heat.

The danger is in the first row. Hydrogen has no smell. In air it catches fire from 4 to 75 percent by volume, the smallest spark is enough, and its flame is hard to see [@wikipediahydrogensafety2026]. In a closed space such a mixture explodes. So hydrogen is work for plants and laboratories with sensors and moving air. In this book nobody makes it, collects it or lights it.

## Most power or best use? {#sec:pwr-most-or-best}

The ladder gives 1.18 V, and the cell gives 0.655 V. How good is that? You must say first what you compare with.

::: definition def:pwr-efficiency (Efficiency of a cell) {lean="none: a definition, with nothing to prove"}
The [efficiency]{.idx} of a working cell is its electric work divided by the heat that the same reaction would give if it only made heat. For one cell this is
$$ \frac{\text{work}}{\text{heat of the reaction}} = \frac{U}{E_\mathrm{tn}}, $$ {#eq:pwr-efficiency}
with the voltage without heat $E_\mathrm{tn} = -\Delta H/zF$. For hydrogen and oxygen it is 1.481 V, when the water is counted as a liquid.
:::

With 0.655 V this is 44 percent. If somebody counts the water as steam, 1.253 V stand below the line, and the same cell has 52 percent. We take the liquid here, and we say so each time.

Now ask for power. The power for each square centimetre is $jU$. A larger current gives more of it, and a larger current also pulls $U$ down. Who wins?

::: derivation der:pwr-power-peak (Where the power is highest) {lean="none: the highest point of a parabola"}
*A simple source.* Take a cell with the voltage $U_0$ at rest and one constant resistance $R$. So $U = U_0 - IR$, and the current is $I = (U_0 - U)/R$.

*Its power.*
$$ P = UI = \frac{U\,(U_0 - U)}{R}. $$ {#eq:pwr-power}

*The top.* This is a parabola in $U$ with zeros at $U = 0$ and at $U = U_0$. Its top lies in the middle, at $U = U_0/2$, and
$$ P_\mathrm{max} = \frac{U_0^2}{4R}. $$

*The price.* At the top half of the volts stay inside. The cell heats itself with as much power as it gives you.
:::

So the answer to the question in Predict is **B**. The efficiency goes with $U$, and $U$ falls all the way. At the point of the largest power it is lower than at any smaller current.

::: example ex:pwr-power (The fuel cell at three loads)

| $j$, A/cm² | $U$, V | Power, W/cm² | Share of the heat of reaction |
| --- | --- | --- | --- |
| 0.033 | 0.872 | 0.029 | 0.59 |
| 1.442 | 0.655 | 0.945 | 0.44 |
| 1.80 | 0.617 | 1.11 | 0.42 |

From the first row to the last the power grows by a factor of 38, and the share falls from 0.59 to 0.42.
:::

::: figure fig:pwr-power-and-efficiency {fig=p7-13-power-and-efficiency width=1}
Power and efficiency of the same cell. Dots: from the measured voltages. Thin lines after the last dot: two fits that agree on the dots within 5 mV, and that put the top at 2.2 or at 5.0 A/cm². Data: [@fensterle2026].
:::

Where is the top of this cell? The last dot has not reached it. The fit with a ceiling puts it at 2.2 A/cm², and the fit without one at 5.0 (@fig:pwr-power-and-efficiency). Both go through the dots. So nobody can say it from these data. A curve is worth something between its dots, and little after the last one.

What does an owner choose? Two stacks at half the current use less hydrogen than one at full load, and they cost twice as much. It is the choice of @sec:cor-overvoltage once more, seen from the other side.

## The same cell backward {#sec:pwr-backward}

Push the current the other way, and the cell splits water. All three losses now stand on top of the 1.23 V. Volume P2 told the story of this machine and of its bill, 37 percent there and back (@sec:cor-there-and-back). In our picture it is one axis with two halves.

::: figure fig:pwr-same-cell-backward {fig=p7-13-same-cell-backward width=1}
One axis for the current, two directions. Right of zero the cell gives, left of zero it takes. Dots: the fuel cell of this chapter. Square: where membrane electrolysers stood in 2022 [@doe2026]. The dashed line is only a guide for the eye. The gap between the halves is what the way there and back costs.
:::

At about 2 A/cm² one electron pays 1.9 V on the way in and brings 0.6 V on the way out. That is a third. At a smaller current both halves come nearer to 1.2 V, and you get more of it back. Slow is cheap, on both sides.

::: check chk:a-cell-that-is-fed
1. A fuel cell works at 0.65 V and 100 A. How much electric power does it give, and how much heat? How much of the heat could no fuel cell avoid at 25 °C?
2. A friend says: "The car burns hydrogen, but without a flame." What is right, and what is wrong?
3. A stack has 100 cells in a row, and 400 A go through it. How much hydrogen does it need, compared with one cell? What else is 100 times larger, and what is not?
4. The makers say 60 percent, and you compute 51 percent from the same voltage. How can both be right?
:::
