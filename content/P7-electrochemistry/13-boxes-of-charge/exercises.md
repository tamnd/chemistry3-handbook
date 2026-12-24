---
title: Problems
---

You need $F = \qty{96485}{C/mol}$, which is 26.80 Ah/mol. One watt-hour is 3600 J. At 25 °C $RT/F$ is 25.69 mV. A cell with hydrogen and oxygen has 1.481 V without heat when the water is a liquid, and 1.253 V when it is steam. Molar masses in g/mol: hydrogen gas 2.016, lithium 6.94, water 18.02, zinc 65.38, $\ce{MnO2}$ 86.94. All work here is on paper, and no cell is needed.

## Short ones {#sec:pwr-short-ones}

::: exercise exr:pwr-ten-grams {level=1 kind=computation}
A dry cell holds 10 g of zinc that can react as in $\ce{Zn + 2MnO2 + H2O -> ZnO + 2MnOOH}$. How many ampere-hours is that? How many grams of $\ce{MnO2}$ must be in the cell?
:::

::: exercise exr:pwr-telephone {level=1 kind=computation}
A telephone battery has 5000 mAh printed on it, at 3.85 V. How many watt-hours does it hold? How many grams of lithium change sides from full to empty? The telephone needs 3 W with a bright screen. How long does it last?
:::

::: exercise exr:pwr-two-readings {level=1 kind=data}
A battery shows 1.52 V at 20 mA and 1.40 V at 320 mA. The numbers are invented. How large is the resistance inside, and what is the voltage at rest? Which of the three losses is in your number?
:::

::: exercise exr:pwr-at-seven-tenths {level=1 kind=computation}
A fuel cell gives 50 A at 0.70 V. Compute its efficiency, once with the water as a liquid and once as steam. How many watts of heat must the cooling take away when the water is a liquid? How many milligrams of hydrogen go in each second?
:::

## Two ideas in each {#sec:pwr-two-ideas}

::: exercise exr:pwr-half-is-the-top {level=2 kind=computation}
A source has 1.60 V at rest and 0.40 ohm inside. Compute the power that it gives at 0.5, 1, 2 and 3 A. Where is the top, and how much power stays inside there? At which current do you get three quarters of the top power, and which share of the energy is lost then? There are two answers. Which one would you take?
:::

::: exercise exr:pwr-kilogram-on-the-road {level=2 kind=estimation}
A car with a fuel cell needs 16 kWh of electricity for 100 km, as the car of the opening does. Its cells work at 0.655 V. How much hydrogen does it need for 100 km? How much at 0.75 V? How much water leaves the car? What must the maker change to go from 0.655 to 0.75 V with the same power?
:::

::: exercise exr:pwr-volts-at-one-and-a-half {level=2 kind=computation}
**Where are the volts?** Use @eq:pwr-whole-curve with $U_1 = \qty{0.7514}{V}$, $b = \qty{84.3}{mV}$, $R = 0.0343$ ohm cm² and a ceiling of 2.41 A/cm². Take the fuel cell of the text at 1.5 A/cm². Compute its voltage and the three losses, counted from 1.18 V. How much heat does each square centimetre give? The maker can halve the resistance, or double the ceiling, or make the step ten times faster. Which change brings most at this current?
:::

::: exercise exr:pwr-build-a-pack {level=2 kind=estimation}
A pack for a car shall have about 400 V and 60 kWh. The cells have 3.7 V and 5.0 Ah each. How many stand in a row, and how many rows stand side by side? How many cells is that? One cell weighs 70 g, and the pack weighs 400 kg. Which share of the weight are the cells? What happens to the voltage and to the charge of the pack when one row has a bad contact? This is arithmetic only: 400 V of direct current can kill, and only trained people build or open such a pack.
:::

::: exercise exr:pwr-five-hundred {level=2 kind=computation}
A cell has 90 percent of its charge after 500 cycles. Assume first that it returns the same share each time. Find this share, and what is left after 1500 cycles. Now assume the root law of a skin, and compute it again. Which measurement at 1000 cycles would tell the two apart?
:::

::: exercise exr:pwr-three-drawings {level=2 kind=data views=true}
An invented cell has 1.20 V at rest. At 0.10 A/cm² its losses are: step 0.320 V, resistance 0.010 V, way 0.002 V. At 1.0 A/cm² they are 0.400, 0.100 and 0.024 V. The ceiling is 2.0 A/cm².

Make three drawings of the same cell. First two rows of blocks, each 1.20 V long. Then the curve of voltage against current with these two dots, and with bands for the losses. Then a sketch of the spectrum at 1.0 A/cm². It needs widths in ohm cm². The left end is at $R$. The arc of the step has the width $b/(2.303\,j)$, and the arc of the way $b/\bigl(2.303\,(j_\mathrm{lim} - j)\bigr)$, with $b = \qty{80}{mV}$. Compare the way with the step in the row and in the spectrum. Why do the two drawings disagree?
:::

::: exercise exr:pwr-slope-at-half {level=2 kind=derivation}
Take @eq:pwr-host-voltage and find the slope $\mathrm{d}E/\mathrm{d}x$ at $x = \tfrac12$. For which $\Omega$ is it zero? What does the curve do there when $\Omega$ is larger still? The oxide of @fig:pwr-flat-or-sloping falls from 3.858 V at 40 percent to 3.767 V at 60 percent. Which $\Omega$ do you get from this slope? The text found −21 kJ/mol between 20 and 80 percent. What does the difference tell you about the model?
:::

## Longer ones {#sec:pwr-longer-ones}

::: exercise exr:pwr-one-night {level=3 kind=context}
A house in the mountains has solar cells and no wire to the village. It needs 10 kWh from evening to morning, and never more than 2 kW at once. Compare four stores: lead with 35 Wh/kg and 180 W/kg; lithium iron phosphate with 130 Wh/kg and 300 W/kg; AA cells of zinc and $\ce{MnO2}$, 2.6 Wh and 24 g each; hydrogen from water, with a fuel cell at 0.70 V. For each one find the mass, and say which number decides. For the hydrogen compute also the electricity that must go in at 1.9 V. How good must the return of charge be if the lithium store shall keep 70 percent after ten years with one cycle each day? Now answer a second question: the same house wants to bring 1000 kWh from summer to winter. Which of your answers changes?
:::

::: exercise exr:pwr-thick-or-thin {level=3 kind=data}
**Which part is slow?** Layers of grains can be thick or thin. An invented cell has, for each square centimetre and each 100 µm of thickness, 3.0 mAh and 30 mg. Metal, wall and case add 25 mg for each square centimetre. The voltage at rest is 3.7 V, constant. The resistance is 10 ohm cm² and another 10 ohm cm² for each 100 µm.

Compute the energy for each kilogram at 50, 100, 200, 300 and 400 µm, when the cell gives its whole charge in 10 hours, in 1 hour and in 20 minutes. Draw three lines against the thickness. Where is the best thickness each time? Find a formula for the share of energy that stays inside. Which part of the real cell is left out by this model, and would it move the best thickness up or down?
:::

::: exercise exr:pwr-one-number-too-many {level=3 kind=data}
Test a fit in a way in which it cannot cheat. Use only rows 1 to 12 of @lab:pwr-where-the-volts-go. Let a spreadsheet fit three formulas to them:

- (P) $U = a_0 + a_1\lg j$;
- (Q) the same with $a_2\,j$ added;
- (R) the same with $a_2\,j$, $a_3\,j^2$ and $a_4\,j^3$ added.

For each one write down the largest miss in the twelve rows. Then compute what it says for rows 13, 14 and 15, and how far it is off. Which formula is best inside, and which one outside? Is there anything in the twelve rows that tells you of the way?
:::

::: exercise exr:pwr-half-the-lithium {level=3 kind=data}
A cell has the oxide and the graphite of @fig:pwr-flat-or-sloping. When it is new and charged, the oxide is 10 percent full and the graphite 90 percent. When it is empty, the numbers are 90 and 10. Its electronics stop the charging when the oxide is at 10 percent, and the use when the graphite is at 10 percent. In five years the skin takes half of the lithium that commutes.

| Share that is full | 10 % | 30 % | 50 % | 70 % | 90 % |
| --- | --- | --- | --- | --- | --- |
| oxide, V | 4.149 | 3.934 | 3.805 | 3.734 | 3.649 |
| graphite, V | 0.190 | 0.111 | 0.100 | 0.075 | 0.061 |

How full are the two hosts now at the end of charging and at the end of use? Draw the two curves again with the new shares below each other. What are the voltages at both ends, before and after? How could you see from the voltage at rest that lithium is lost? Now think of a cell that lost no lithium and half of its *rooms in the graphite*. What would happen at the end of charging, and why is this the more dangerous way to grow old?
:::
