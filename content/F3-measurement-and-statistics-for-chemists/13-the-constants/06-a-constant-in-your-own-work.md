---
title: A constant in your own work
---

You have a syringe with 50 mL of gas on the bench, and you would like to know how much gas it is. You read the volume, the pressure and the temperature. Then you need $R$, and the table offers you ten digits. How many of them do you copy? And from now on, does $R$ belong in your budget?

## Put it in the budget {#sec:con-in-the-budget}

::: example ex:con-gas-in-a-syringe (Is the gas constant my problem?)
The syringe has 50.0(5) mL of gas at 101.3(2) kPa and 295.0(5) K. How many moles are in it, and which line of the budget rules?

*Value.* The volume is $50.0\times10^{-6}$ m³, so
$$ n = \frac{pV}{RT} = \frac{\qty{101.3e3}{}\times\qty{50.0e-6}{}}{\qty{8.314463}{}\times\qty{295.0}{}} = \qty{2.065e-3}{}\ \text{mol}. $$

*Budget.* All four stand in a product, so we need the relative uncertainties. The volume has 1.00 percent, the pressure 0.20, the temperature 0.17, and $R$ has 0. The root of the sum of the squares is 1.03 percent.

*Result.* 2.065(21) mmol.

*Look back.* The volume makes almost the whole uncertainty. If you would like a better result, you need a better syringe. A better value of $R$ does not exist, and it would not help.
:::

::: figure fig:con-constant-in-a-budget {fig=f3-13-constant-in-a-budget width=1}
The budget of the gas in a syringe. The gas constant has a line, and the line has no length.
:::

Write the line with the zero down all the same. It shows that you have thought of it. And one day the constant in this line may be a molar mass or a density, and then it is not zero.

## How many digits? {#sec:con-how-many-digits}

An exact number can still bring an error into your result: the one that you make when you cut it. $R$ cut to 8 is wrong by 4 percent. Cut to 8.3 it is wrong by 0.17 percent, and then each digit makes it better (@fig:con-which-digits).

::: figure fig:con-which-digits {fig=f3-13-which-digits width=1}
What it costs to cut the gas constant. Look at the line for your kind of work. A cut is good enough when its bar ends a whole step to the left of this line. Each step of the scale is a factor of ten.
:::

This error is not like the others. It does not scatter. It pushes every result of the day in the same direction, and no mean takes it away. So it should be so small that nobody has to think of it.

::: algorithm alg:con-digits (How many digits of a constant)
1. Find the largest relative uncertainty in your own data.
2. Take a tenth of it.
3. Copy digits until the rest that you cut off is smaller than this.
4. Copy one more digit, because it costs nothing.
5. Round only at the end, and only the result.
:::

For the syringe, a tenth of 1.03 percent is 0.1 percent. 8.3 is not enough, and 8.31 is. With one more digit you take 8.314. For a weighing with a good balance the tenth is 10 parts in a million, and there 8.314 would be too short: it is off by 56. A calculator or a program has all the digits, and it costs nothing to use them. The rule is for the day on which you type.

Why a tenth? A line that is a tenth of the largest one makes the total longer by only half a percent of itself, because the squares are added. That is the rule of @sec:the-largest-line-rules, used in the other direction: here we *make* a line that we can forget.

## When does a constant matter? {#sec:con-when-it-matters}

@fig:con-doubts-on-one-axis puts some measured constants and some instruments on one scale. A constant matters for you when its dot lies near the dot of your instrument, or to the right of it.

::: figure fig:con-doubts-on-one-axis {fig=f3-13-doubts-on-one-axis width=1}
Relative uncertainties of constants, blue, and of the tools of a chemist, brown. Each line across is a factor of a hundred. Data: [@mohr2025], and the atomic weights of @sec:the-sure-and-the-unsure.
:::

The mass of the electron is known 300,000 times better than a good balance measures a gram. Even $G$, the bad child of the tables, is known better than that gram. There is only one blue dot that you should worry about: lithium. Its molar mass depends on where the bottle comes from, and it is uncertain by 0.25 percent. A good pipette is better than that. So if you make a solution of a lithium salt for exact work, the largest line of your budget may be a number from a table.

## Numbers that only look like constants {#sec:con-only-look-like}

"The density of water is 1.00 g/mL." Many people carry this number about as if it were a constant. At 4 °C it is good to 3 parts in 100,000. At 20 °C water has 0.9982 g/mL, and at 30 °C only 0.9957 [@nistfluid2026]. If you test a pipette by weighing water, this is a line of 0.2 or 0.4 percent, and your pipette is better than that.

So before you copy a number, ask what kind of number it is:

- *Exact by definition.* $N_\mathrm{A}$, $R$, $F$, the speed of light. It has no uncertainty and no year.
- *Agreed upon.* The standard pressure $p^\circ$ = \const{p_std}, or the standard value of the acceleration of a falling body, $g_\mathrm{n}$ = \const{g_n}. It is exact because it was chosen, and it says nothing about the pressure in your room or the pull in your town.
- *Measured, and the same everywhere.* $G$, the mass of the electron, the molar mass of carbon-12. It has an uncertainty, and the next table may have another value.
- *Measured, and different from case to case.* The density of water, the boiling point of ethanol, the volume of a mole of gas, the molar mass of lithium. It is not complete without its conditions.

Most mistakes with constants are made in the last group, and not with too few digits. @fig:con-four-kinds-of-numbers says what to write beside each kind of number.

::: figure fig:con-four-kinds-of-numbers {fig=f3-13-four-kinds-of-numbers width=1}
One number of each kind, and under it what belongs beside it when you copy it. For water there are two values, because one is not enough. Data: [@mohr2025] and [@nistfluid2026].
:::

## Name the year {#sec:con-name-the-year}

You may use the tables of 2022 for a result of today. In ten years somebody will read it and want to know if it still holds. That person can repeat your sum with new constants, but only if you wrote down what you used. One line is enough: "Constants: CODATA 2022. Atomic weights: IUPAC, read in 2026."

It also protects you from mixing. In @sec:con-a-net the constants of one table pull on each other. If you take the mass of the electron from one table and the atomic mass constant from another, you may tear a tie that was sound in both. So take them all from the same year.

And if a new table comes? Compare the step of the constant with your own uncertainty. Nearly always it is far smaller, and then your result stays as it is. If it is not, you need not go back to the bench. Multiply by the ratio of the new constant to the old one, and write the new year beside it.

::: check chk:a-constant-in-your-own-work
1. You measure a gas with an uncertainty of 0.02 percent. Is $R = 8.314$ enough?
2. A pipette of 10 mL is tested by weighing water at 30 °C. Somebody divides the mass by 1.000 g/mL. How large is the error, and in which direction?
3. Which kind is each of these: the charge of the electron, the standard atmosphere, the melting point of iron, the mass of the proton?
4. Your result rests on a constant that has moved by 3 of its uncertainties from one table to the next. Do you have to do the experiment again?
:::
