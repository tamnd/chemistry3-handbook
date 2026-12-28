---
title: The error of a barrier
---

One constant belongs to one temperature. A vessel that gives out heat has many temperatures, and Chapters 4 to 6 will need all of them. So you measure at two or more, and you put the line of Arrhenius through the constants (@eq:fas-arrhenius-line). Its slope is $-E_\mathrm{a}/R$. How good is this slope?

## Two points {#sec:rfd-two-temperatures}

::: figure fig:rfd-arrhenius-two-points {fig=t6-02-arrhenius-two-points width=1}
Two constants, each with 5 percent of error, 10 K apart. All lines in the fan agree with both. The axis at the bottom is $1/T$, and the one on top says the kelvins.
:::

Two points always have a line. The error shows itself when you ask which *other* lines would do. In @fig:rfd-arrhenius-two-points it is a whole fan.

::: derivation der:rfd-error-of-ea (The error of an activation energy from two constants) {lean="none: a rule of independent errors with a numerical estimate"}
*Set-up.* The constants $k_1$ and $k_2$ belong to $T_1 < T_2$. (Here the numbers 1 and 2 are temperatures, not steps.) Each has the same share of error $\rho = \Delta k/k$. The temperatures are exact for now.

*Idea.* The formula has the logarithm of $k$ in it, and a share of error becomes a plain error there.

*Steps.*

1. Two temperatures give $E_\mathrm{a} = R\,\dfrac{\ln k_2 - \ln k_1}{1/T_1 - 1/T_2}$ (@eq:fas-arrhenius-two-point).
2. The error of $\ln k$ is $\rho$ (@eq:hon-error-of-a-log).
3. The difference of two logarithms has the error $\sqrt2\,\rho$.
4. Divide by the known distance:
$$ \Delta E_\mathrm{a} = \frac{\sqrt2\,R\,\rho}{1/T_1 - 1/T_2} \approx \frac{\sqrt2\,R\,T^2\rho}{\Delta T}. $$ {#eq:rfd-error-of-ea}
Here $\Delta T = T_2 - T_1$, and $T$ is in the middle.

*Check.* The error does not depend on $E_\mathrm{a}$ itself. It falls when the temperatures are further apart, as the slope of a longer lever should.
:::

::: example ex:rfd-ea-from-two (Ten kelvins or thirty)
Each constant has an error of 5 percent. How well do you know $E_\mathrm{a}$ from 315 and 325 K, and how well from 305 and 335 K?

*Ten kelvins.* $1/315 - 1/325 = \qty{9.77e-5}{1/K}$, so $\Delta E_\mathrm{a} = \sqrt2 \times 8.314 \times 0.05/(9.77 \times 10^{-5}) = \qty{6.0}{kJ/mol}$.

*Thirty kelvins.* $1/305 - 1/335 = \qty{2.94e-4}{1/K}$, and the error is $\qty{2.0}{kJ/mol}$.

*Look back.* Three times the distance gives a third of the error. To get the same with 10 K you would have to repeat each of the two runs nine times (@exr:rfd-how-many-for-two).
:::

## Ten points {#sec:rfd-ten-temperatures}

::: figure fig:rfd-arrhenius-ten-points {fig=t6-02-arrhenius-ten-points width=1}
Ten invented constants between 305 and 335 K, each with 5 percent of error. The fan is narrow where the points are, and it opens on both sides.
:::

Ten points spread over the 30 K bring the error down to 1.4 kJ/mol (@eq:fas-slope-error). You could also put five of them at 305 and five at 335 K. Then it is 0.9 kJ/mol, which is better still. For the slope by itself the middle is wasted.

Would you do it? Only if you are sure that the line is straight. Points at two ends cannot show a bend. This is an old bargain: the best plan for one number is a bad plan for finding out that the number is a fiction.

::: example ex:rfd-how-far-out (What the fan costs at 360 K)
The vessel shall work at 360 K, and nobody has measured there. How well do you know the constant?

*From 305 and 335 K.* Write $x = 1/T$. The line through two points gives at $x_3$ the value $\ln k_3 = u\ln k_1 + (1 - u)\ln k_2$ with $u = (x_3 - x_2)/(x_1 - x_2)$. Here $u = -0.71$. The error of $\ln k_3$ is $0.05\sqrt{0.71^2 + 1.71^2} = 0.09$, so about 9 percent.

*From 315 and 325 K.* Now $u = -3.06$, and the error is $0.05\sqrt{3.06^2 + 4.06^2} = 0.25$. That is a factor of 1.3 in either direction.

*Look back.* And this is only the noise. A bend of the true line would come on top, and no formula warns you of it.
:::

## One degree {#sec:rfd-one-degree}

::: example ex:rfd-one-degree (A thermometer that is wrong by one kelvin)
The activation energy is 80 kJ/mol. By how much does the rate change from 320 to 321 K?

*Computation.* The logarithm of the rate changes by $E_\mathrm{a}\Delta T/(RT^2) = 80{,}000/(8.314 \times 320^2) = 0.094$. The rate changes by the factor $\mathrm{e}^{0.094} = 1.10$.

*Look back.* One kelvin is worth 10 percent. If your readings are good to 1 percent and your bath to 1 K, then the bath decides the error of $k$. Repeat the bath, not the reading.
:::

What does a thermometer that always reads 1 K too high do? Every constant gets the wrong label, and the error of $k$ is about 9 percent. But all points move together, and $E_\mathrm{a}$ hardly changes, by half a kilojoule. It is worse when only *one* of two baths is wrong. With 10 K between them, one false kelvin changes $E_\mathrm{a}$ by about a tenth. The common error hides in the constant, and the single one in the slope.

## A line that bends {#sec:rfd-bend}

::: figure fig:rfd-bend-means {fig=t6-02-bend-means width=1}
Two lines of Arrhenius that are no lines. Warm is on the left. The left curve gets flat where it is warm, and the right one gets steep there.
:::

Warm is on the left in this picture, for the axis is $1/T$.

If the curve gets *flat* where it is warm, something slower has taken over. The reaction is now faster than what feeds it, and that step has nearly no barrier: molecules that travel into a grain, or to its surface. Chapter 9 shows that the slope falls to a half first. A catalyst that dies when it is warm looks the same (@sec:war-dying).

If the curve gets *steep* where it is warm, a second way has opened, with a higher barrier. It was always there, and it was too slow to see (@law:war-two-ways).

The rule fits in one sentence. Steps in a row: the slowest rules, and the line bends down to it. Ways side by side: the fastest rules, and the line bends up.

A bend is no failure of your work. It is the first sign of what the vessel does to the reaction. But an $E_\mathrm{a}$ from two points, one on each side of a bend, is the barrier of nothing.

## When the order changes with the temperature {#sec:rfd-ea-needs-one-law}

Here is a true case, and it can happen to anybody. A paper on a fading dye gives two constants, 7.2 at 21 °C and 1.9 at 6 °C [@salahudeen2020]. Two temperatures give an activation energy, and the authors get 60.57 kJ/mol. The arithmetic is right.

But the two constants belong to two *laws*. At 21 °C the paper has the order 0.76 in hydroxide, and at 6 °C the order 0.62. So the constants have different units. You cannot divide them.

What happens if you do it all the same? We took the measured fading rates of Table 1 at 0.016 mol/L of hydroxide, 0.230 and 0.147 per minute. With concentrations in mol/L and the two orders of the paper we get constants of 5.3 and 1.9. (We could not find out how the paper has 7.2.) They give 47 kJ/mol. Now count the same concentrations in *milli*moles per litre. The same data give 2.7 kJ/mol!

A barrier that depends on the unit of a concentration is no barrier. Compare rates at the *same* mixture instead. At 0.016 mol/L the ratio is $0.230/0.147$, and this gives 20 kJ/mol. At 0.024 it is 23. These two do not change with the unit.

So our numbers are not the number of the paper. Here is how far they lie apart.

| What is compared | $E_\mathrm{a}$, kJ/mol |
| --- | ---: |
| the two constants of the paper, 7.2 and 1.9 | 60.57 |
| our constants from its Table 1, with its orders, in mol/L | 47 |
| the same, in mmol/L | 2.7 |
| the fading rates at 0.016 mol/L of hydroxide | 20 |
| the fading rates at 0.024 mol/L of hydroxide | 23 |

Between the first line and the second stands the constant 7.2, and we do not know the cause. The slip may be ours. Between the second line and the last two the cause is plain: constants with two units were divided.

What may you conclude? In one mixture the dye fades 1.6 to 1.7 times as fast at 21 °C as at 6 °C. That was measured. A barrier of 60.57 kJ/mol would ask for 3.8 times. So do not use this barrier to carry a fading rate to another temperature. You may *not* conclude that the readings are poor. And you may not call 20 kJ/mol the barrier of one step, because two temperatures cannot show a bend. The paper itself names an earlier study with 15.60 kJ/mol, at 25 and 40 °C and with less hydroxide. We did not open that study.

::: pitfall pit:rfd-one-law-for-all-temperatures (One law for all temperatures)
Before you compute an activation energy, look at the units of the constants. They must be the same. Fit all temperatures with one order, or compare rates at one mixture.
:::
