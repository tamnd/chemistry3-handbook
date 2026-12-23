---
title: From a resistance to one mole
---

A friend sends you a message: "My salt water has 500 ohm. Is that a lot?" You cannot answer. He did not say how large his plates are, or how far they stand from each other. He measured his box as much as his water. How do you get the box out of the number?

## Longer and wider {#sec:mob-length-and-area}

Take a cell like the one in @fig:mob-conductance-cell, with two flat plates that face each other. The current goes straight from plate to plate.

::: figure fig:mob-conductance-cell {fig=p7-01-conductance-cell width=1}
A cell for the resistance of a liquid. Two plates of platinum with the area $A$ stand at the distance $l$. The source gives a voltage that changes its sign some thousand times in each second. Not to scale.
:::

Make the way twice as long. Now each ion meets twice the length of liquid under the same voltage, so the resistance doubles. Make the plates twice as large. Now two streams run side by side, and the resistance is halved. @fig:mob-length-and-area shows both steps. So $R$ is proportional to $l/A$, and the factor in front belongs to the liquid. People like large numbers for good conductors, so they use the factor from below the line.

::: figure fig:mob-length-and-area {fig=p7-01-length-and-area width=1}
The same liquid in three boxes. Twice the way gives twice the resistance. Twice the area gives half of it. The conductivity is the same in all three.
:::

::: definition def:mob-conductivity (Conductivity) {lean="none: a definition"}
A liquid with the resistance $R$ between two flat plates of the area $A$ at the distance $l$ has the *conductivity*
$$ \kappa = \frac{1}{R}\cdot\frac{l}{A}. $$ {#eq:mob-kappa}
Its unit is $\mathrm{ohm^{-1}\,m^{-1}}$. One over an ohm is called a siemens, S, so the unit is S/m.
:::

There is a second way to say the same. The voltage divided by the distance is the electric field, $E = U/l$, and the current divided by the area is the current density, $j = I/A$. With $R = U/I$ the definition becomes
$$ j = \kappa E. $$ {#eq:mob-field}
This form knows nothing of a box. It holds at each point of a liquid, also when the current does not go straight. (In this section and in @sec:mob-speed the letter $E$ is a field, in V/m. From Chapter 2 on it is a potential, in V.)

Who measures $l/A$ of a real cell? The plates are never exactly flat, and some of the current goes around their edges. A ruler is a poor tool here. There is a better one: a liquid whose conductivity is known already.

## A known liquid {#sec:mob-known-liquid}

For this work somebody had to do it once with a ruler and great care. The standards institute of the United States built a cell with a glass tube of known length and width, and measured three solutions of potassium chloride in it [@shreiner2004, page 9]. @fig:mob-known-liquid has their values from 0 to 50 °C. At 25 °C they are 0.140823, 1.28246 and 10.862 S/m, for 0.01, 0.1 and 1 mol in a kilogram of water.

::: figure fig:mob-known-liquid {fig=p7-01-known-liquid width=1}
The conductivity of three solutions of potassium chloride, measured at the standards institute of the United States. Each step on the left scale is a factor of ten. Data from Table 4 of [@shreiner2004], a work of the United States government, drawn by us.
:::

All others can now do without a ruler. You fill your cell with one of the three, measure $R$, and compute $l/A$ backwards. This number is the *cell constant*. It stays the same for each later liquid, as long as nobody bends the plates.

::: example ex:mob-known-liquid (One cell, two liquids)
The system is one cell at 25 °C, with invented readings. It shows 713 ohm with the solution of 0.01 mol/kg, and 2150 ohm with a second liquid. What is the conductivity of the second liquid?

*The cell.* From @eq:mob-kappa, $l/A = \kappa R = 0.140823 \times 713 = \qty{100.4}{m^{-1}}$. This is a cell with plates of 1 cm² at a distance of 1 cm.

*The liquid.* $\kappa = 100.4/2150 = \qty{0.0467}{S/m}$.

*Check.* Three times the resistance is a third of the conductivity, and $0.1408/3 = 0.047$.
:::

Look at the temperature in @fig:mob-known-liquid, too. From 0 to 50 °C the conductivity of the two thin solutions grows by a factor of 2.7, and that of the strong one by 2.5. That is about 2 percent for each degree near 25 °C. So a number for a liquid without its temperature is half a number.

## Why the voltage has to swing {#sec:mob-why-a-wave}

Why not take a battery and read a steady current? Try it in thought. In the first moment the full voltage lies across the liquid, and the current is $U/R$. But at the plates the ions pile up, because platinum has nothing to offer them and no reaction runs at a low voltage. The heaps push back. Within a short time the current is almost gone, as in the upper part of @fig:mob-why-a-wave, and a meter would say that the liquid is a bad conductor. It would have measured the border.

::: figure fig:mob-why-a-wave {fig=p7-01-why-a-wave width=1}
Computed for a liquid of 500 ohm between two plates that store 0.1 mA s for each volt. Above, a steady voltage: the current fades while the plates charge. Below, a voltage with a thousand waves in a second: the current keeps the height that the liquid sets.
:::

The way out is to turn the voltage round before the heaps can grow. With a thousand waves in a second, ions swing to and fro by less than a hundredth of a micrometre and never build a heap. The plates are out of the sum, and the liquid stays. The heaps themselves are the subject of Chapter 4, and the swinging voltage becomes a tool of its own in Chapter 11.

There is a second way, and our home lab uses it. One pair of metals sends the current, and *another* pair, with no current through it, reads the voltage inside the liquid.

## Divide by the amount {#sec:mob-per-mole}

The box is out of the number. What about the salt? Take hydrochloric acid, for which Walter Hamer and Harold DeWane collected the measurements of many laboratories and drew one curve through them [@hamer1970, page 24]. With 0.1 mol/L the conductivity is 3.91 S/m, and with 1 mol/L it is 33.2 S/m. More acid, more carriers, more current. The left part of @fig:mob-per-mole looks as one would expect, up to 5 mol/L or so. There something odd happens. The curve bends and comes down. The most acid does not make the best conductor.

::: figure fig:mob-per-mole {fig=p7-01-per-mole width=1}
Hydrochloric acid at 25 °C. Left: the conductivity rises, bends near 5.5 mol/L and falls. Right: the share of one mole falls from the start. Points computed from Table 11 of [@hamer1970], a work of the United States government.
:::

To see what each mole does, divide by the concentration.

::: definition def:mob-molar-conductivity (Molar conductivity) {lean="none: a definition"}
The **molar conductivity** of a dissolved substance is the conductivity of its solution, without the part of the water, divided by the concentration:
$$ \Lambda = \frac{\kappa}{c}. $$ {#eq:mob-molar}
With $\kappa$ in S/m and $c$ in mol/m³ its unit is S m²/mol. The numbers are near 0.01, so tables give them in $10^{-4}$ S m²/mol. This is the same as S cm²/mol.
:::

Watch the unit of $c$. One mol/L is 1000 mol/m³, and to forget the 1000 is the most common slip of this chapter. For the acid with 0.1 mol/L, $\Lambda = 3.911/100 = 391.1\times10^{-4}$ S m²/mol.

A picture for $\Lambda$: put one mole of salt between two plates that are 1 m apart, and make the plates as large as the solution needs. The conductance of this giant box, in siemens, is $\Lambda$ in S m²/mol. If you add water, the plates must grow, but there is still one mole between them. If each ion went its way as if it were in the water with nobody else, nothing would change. The right part of @fig:mob-per-mole says that something does change. In 6 mol/L each mole carries only a third of what it carries in thin acid.

::: example ex:mob-potassium-chloride (Two laboratories, a hundred years apart)
The standard solution with 0.01 mol/kg of KCl has 0.140823 S/m at 25 °C. What is its molar conductivity? Compare with the measurements of 1908, which a table of 1920 gives as 141.5 for 0.01 mol/L [@fowle1920, page 349].

*The concentration.* A kilogram of thin salt water takes about 1.003 L at 25 °C. So 0.01 mol/kg are 0.00997 mol/L, or 9.97 mol/m³.

*The share of one mole.* $\Lambda = 0.140823/9.97 = 141.2\times10^{-4}$ S m²/mol.

*Compare.* The two numbers differ by 0.3 in 141, which is 0.2 percent. Nobody in 1908 had a digital meter.
:::

@fig:mob-where-the-question-stands shows how far you are. The box is gone and the amount is gone. In what is left, two kinds of ion are still mixed.

::: figure fig:mob-where-the-question-stands {fig=p7-01-where-the-question-stands width=1}
The way of this chapter. Each arrow takes one thing out of the number that a meter shows.
:::

::: check chk:from-a-resistance
1. A cell with plates of 2.0 cm² at a distance of 1.0 cm is filled with 0.1 mol/kg potassium chloride at 25 °C. Which resistance do you expect?
2. Somebody fills the same cell only halfway up the plates. What happens to the resistance? What happens to the conductivity that he computes with the old cell constant?
3. A solution of table salt with 0.010 mol/L has a conductivity of 0.102 S/m at 18 °C. Compute $\Lambda$.
4. You add water to a box with one mole of salt until the volume has doubled. $\Lambda$ rises a little. Does the liquid conduct better or worse than before?
:::
