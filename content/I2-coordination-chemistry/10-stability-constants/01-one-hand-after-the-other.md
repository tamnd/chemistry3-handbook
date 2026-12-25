---
title: One Hand after the Other
---

Six molecules do not come at the same moment. For them to do so, seven particles would have to meet in one place. They come one by one, and each time a water molecule goes.

## Six steps {#sec:stb-six-steps}

The first ammonia does this:

$$\ce{[Ni(H2O)6]^2+ + NH3 <=> [Ni(NH3)(H2O)5]^2+ + H2O}$$

The second does the same to the ion that the first one left behind, and so on to the sixth. In the end no water is left at the metal, and the ion is $\ce{[Ni(NH3)6]^2+}$.

::: figure fig:stb-three-views {fig=i2-10-three-views-nickel-ammonia width=1}
Nickel with ammonia in three views. (a) What you see: a solution with one colour. The colour of the drawing is no measured one. (b) What is in it: ions with different numbers of ammonia, side by side. (c) What the symbols say: six steps, each with its own constant.
:::

The water that leaves is one more water molecule among a great many. Its amount hardly changes, so nobody writes it into the constant. For short one leaves it out of the formula too, and writes M for the metal ion with its water and L for the ligand.

An equilibrium constant that says how far a metal ion takes up ligands is called a **stability constant**. There is one for each step.

<!-- chb:allow Q003 M stands for any metal ion and L for any ligand -->
::: definition def:stb-stepwise-constant (Stepwise constant) {lean="none: a definition, with nothing to prove"}
The **stepwise constant** $K_n$ belongs to the step that brings the ligand number $n$:

$$\ce{ML_{n-1} + L <=> ML_n} \qquad K_n = \frac{[\ce{ML_n}]}{[\ce{ML_{n-1}}]\,[\ce{L}]}$$

$[\ce{L}]$ is the ligand that is *free* in the water. It is not all the ligand that somebody put in. Each concentration is divided by 1 mol/L, so $K_n$ has no unit.
:::

These are the six of nickel(II) with ammonia [@bjerrum1945]:

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $\log K_n$ | 2.795 | 2.24 | 1.73 | 1.19 | 0.75 | 0.03 |

::: figure fig:stb-six-constants {fig=i2-10-six-constants width=1}
The six constants of nickel(II) with ammonia. Upwards is $\log K_n$, so one line of the grid is a factor of ten. Each ammonia is held less firmly than the one before. The last constant is $10^{0.03}$, that is 1.07.
:::

What does such a number mean? Turn the definition round: $[\ce{ML_n}]/[\ce{ML_{n-1}}] = K_n[\ce{L}]$. The first constant is 624. So when 0.0016 mol/L of ammonia is free, there are as many ions with one ammonia as with none. For the sixth step this happens only at 0.93 mol/L. *The number $1/K_n$ is the free concentration at which step $n$ stands half-way.*

## All steps at once {#sec:stb-all-steps}

Often one wants the whole, from the ion with water to the ion with $n$ ligands.

::: definition def:stb-beta (Overall constant) {lean="none: a definition, with nothing to prove"}
The **overall constant** $\beta_n$ belongs to all steps from the first to number $n$ together:

$$\ce{M + n L <=> ML_n} \qquad \beta_n = \frac{[\ce{ML_n}]}{[\ce{M}]\,[\ce{L}]^n} = K_1 K_2 \cdots K_n$$

With logarithms the product becomes a sum: $\log\beta_n = \log K_1 + \log K_2 + \dots + \log K_n$.
:::

Why is it a product? In $K_1K_2$ the concentration of $\ce{ML}$ stands once above the line and once below it, and falls out. The same happens to each ion on the way. That an ion falls out of the formula does not mean that it is not in the glass. This little accident of algebra is the reason why so many people forget it.

::: figure fig:stb-k-and-beta {fig=i2-10-k-and-beta width=1}
Steps and sum. Each $K$ goes from one floor to the next. Each $\beta$ starts at the ground floor.
:::

::: example ex:stb-six-steps (From six steps to one number)
*The question.* What is $\beta_6$ of nickel with ammonia, and how much energy belongs to it at 30 °C?

*The sum.* $2.795 + 2.24 + 1.73 + 1.19 + 0.75 + 0.03 = 8.735$. So $\beta_6 = 10^{8.735} = 5.4 \times 10^8$.

<!-- chb:allow N007 the temperature is that of the table by Bjerrum, cited above -->
*The energy.* At 30 °C one power of ten is worth $2.303\,RT = 5.80$ kJ/mol. $\Delta G^\circ = -5.80 \times 8.735 = -50.7$ kJ/mol.

*Test, step by step.* The six steps give $-16.2$, $-13.0$, $-10.0$, $-6.9$, $-4.4$ and $-0.2$ kJ/mol. Their sum is $-50.7$.

*What does it say?* The whole goes far to the right, and the last step hardly goes at all. One number for six steps hides that.
:::

::: figure fig:stb-stair {fig=i2-10-six-steps-on-a-stair width=1}
The same six steps as a stair of energy. $\Delta G^\circ$ of each step stands at its side, in kJ/mol, for 1 mol/L of free ammonia at 30 °C.
:::

::: check chk:stb-beta-three
Look at @fig:stb-check-beta. It has numbers for nickel(II) with ethane-1,2-diamine, "en" for short, which holds with two nitrogen atoms. (On paper it is harmless. The liquid burns the skin and the eyes, see @sec:stb-hazards.) Three en fill the six places. Two fields are empty.

1. Fill the empty fields.
2. How much free en is needed so that as many ions have three en as have two?
3. Somebody writes $\ce{Ni^2+ + 3 en <=> [Ni(en)3]^2+}$ with $K = 10^{4.55}$. What went wrong?
:::

::: figure fig:stb-check-beta {fig=i2-10-check-beta-three width=1}
For @chk:stb-beta-three. Steps and sums for nickel(II) with en in 1 mol/L of a potassium salt, at 30 °C [@bjerrum1945].
:::

## The small print {#sec:stb-small-print}

Bjerrum did not measure in pure water. All his solutions with ammonia had 2 mol/L of an ammonium salt in them, and those with en 1 mol/L of a potassium salt. That was no carelessness. The ions of such a salt fill the water with charges, always the same number of them, and then the activity coefficients stay the same while everything else changes. Without the salt his "constants" would not have been constant.

But a number that was measured in salt water belongs to salt water. Here is the same constant from two tables:

::: figure fig:stb-two-tables {fig=i2-10-two-tables-two-numbers width=1}
Nickel(II) with en in two tables. The upper row was measured in 1 mol/L of a potassium salt at 30 °C. The lower one is for an ionic strength of 0 and 25 °C [@bjerrum1945; @phreeqcminteq2024].
:::

18.61 and 17.6. That is a factor of ten for one and the same reaction. Nobody made a mistake. Could it be the five degrees? No. The reaction gives heat, so in warmer water the constant is smaller, and the first number would have to be the smaller one. It is the salt.

::: law law:stb-name-the-ionic-strength (Name the water) {lean="none: a rule for writing down numbers"}
A stability constant belongs to one ionic strength (@def:act-ionic-strength), one temperature and one salt. Write them beside the number. Compute a difference only from two numbers for the same water.
:::

With ammonia one can be lucky. For six ammonia on nickel a table for the ionic strength 0 has 8.73 [@phreeqcllnl2026], and Bjerrum has 8.735. This looks like perfect agreement, and it is an accident. The two numbers are for different water and different temperatures, and they *should* not be equal. When two numbers agree, ask whether they had a reason to.
