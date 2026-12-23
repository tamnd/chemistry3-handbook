---
title: Ten degrees
---

"Ten degrees warmer, twice as fast." You can hear this rule in kitchens, in laboratories and in talks about batteries. It is short, it has no unit in it, and it names no substance. That should make you careful. A rule about *all* reactions would say that they all have the same barrier.

## Where the two comes from {#sec:war-where-two}

Write the law for two temperatures and divide. The factor $A$ drops out:
$$ \frac{k(T_2)}{k(T_1)} = \exp\!\left[\frac{E_\mathrm{a}}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)\right]. $$ {#eq:war-factor}

For a step of ten degrees we call this number the **ten-degree factor** of the reaction. It depends on two things, the slope and the place where you stand. For which slope is it 2?

::: derivation der:war-barrier-of-two (The barrier that doubles) {lean="none: the logarithm of a quotient, solved for one number"}
Set the left side of @eq:war-factor to 2 and take the logarithm:
$$ E_\mathrm{a} = \frac{R\ln 2}{\frac{1}{T_1} - \frac{1}{T_2}} = R \ln 2\;\frac{T_1T_2}{T_2 - T_1}. $$ {#eq:war-barrier-of-two}
From 25 to 35 °C the bracket is $1.0884 \times 10^{-4}\ \mathrm{K}^{-1}$, and $8.314 \times 0.6931/(1.0884 \times 10^{-4})$ is 52.9 kJ/mol. From 200 to 210 °C it is $4.374 \times 10^{-5}\ \mathrm{K}^{-1}$, and the same sum gives 131.7 kJ/mol.
:::

So the rule belongs to *one* barrier and *one* place. Near room temperature it needs 53 kJ/mol. In an oven it needs 132.

::: figure fig:war-ten-degree-map {fig=p4-05-ten-degree-map width=0.85}
The factor for ten degrees against the activation energy, at three places on the scale of temperature. The dashed line is the old rule. Each curve crosses it at one single barrier.
:::

Why has the rule lived so long? It is a rule of people. Think of the reactions that you can watch in a kitchen. One with a barrier of 20 kJ/mol is over before you look. One with 150 does not begin in a year. The ones that take minutes or days at room temperature often have a barrier somewhere near the middle, and for a barrier of 40 to 80 kJ/mol the factor lies between 1.7 and 2.8. So "two" is a fair guess for things that you had the patience to watch.

::: figure fig:war-where-two {fig=p4-05-where-two-comes-from width=1}
Time for half of a substance at 25 °C against the barrier, for reactions of order one with $A = 10^{13}\ \mathrm{s}^{-1}$. A model with one factor for all. The band is what people watch, from a second to a month.
:::

But look at what that figure needs. With $A = 10^{13}$ per second, the barriers of the things that take a second to a month lie between 75 and 112 kJ/mol, and for these the factor is 2.7 to 4.3, not 2. The ester with lye in the paper of 1889 has 47 kJ/mol, and people could follow it with a clock all the same. So its $A$ must be far smaller than $10^{13}$. A patient person selects a *rate*, and a rate has two numbers in it.

::: example ex:war-ten-degrees (Ten degrees at five barriers)
How large is the factor for ten degrees more, near the ice point, in a room and in an oven?

With @eq:war-factor:

| $E_\mathrm{a}$, kJ/mol | 0 to 10 °C | 25 to 35 °C | 200 to 210 °C |
| --- | --- | --- | --- |
| 30 | 1.59 | 1.48 | 1.17 |
| 53 | 2.28 | 2.00 | 1.32 |
| 80 | 3.47 | 2.85 | 1.52 |
| 103 | 4.96 | 3.85 | 1.72 |
| 170 | 14.1 | 9.3 | 2.45 |

Read one line from left to right. The barrier is the same, and still the factor gets smaller. Ten degrees are a larger step in $1/T$ when $T$ is small. Read one column from top to bottom, and you see why there cannot be one rule for all.
:::

::: figure fig:war-ten-degree-dial {fig=p4-05-ten-degree-dial width=1 interactive=ten-degree-dial}
Slide the barrier and the temperature. The curve is the law, and the step of ten degrees moves along it. Look for all the pairs that give a factor of two.
:::

## Milk, fever, oven {#sec:war-milk}

Now use it. Each of these is a guess with a barrier that somebody must supply, so we give each one a range.

*Milk.* The refrigerator is at 5 °C and the kitchen at 25. With 50 kJ/mol the factor is 4.3, with 80 it is 10, and with 100 it is 18. So "ten degrees doubles" would give 4, and a common barrier of 80 gives ten. This is the first answer to the question on the first page of the chapter: four belongs to a barrier of 50 kJ/mol and ten to one of 80. A factor of two would need 24 kJ/mol, and few reactions have so little. What you need is the slope. (Milk that smells good can still make a person ill. A nose does not count bacteria, so the date and the refrigerator decide, and not a formula.)

*Fever.* A body goes from 37 to 40 °C. With 50 kJ/mol its reactions would go 1.2 times as fast, and with 80 kJ/mol 1.35 times. This is far from a doubling. It is also not small, for a body in which thousands of reactions are tuned to each other.

*Oven.* From 200 to 210 °C, a barrier of 100 kJ/mol gives 1.7. A crust that needs 30 minutes at 200 °C would need 18 at 210. That ten degrees matter here at all is due to the large barrier.

::: figure fig:war-milk-fever-oven {fig=p4-05-milk-ice-engine width=1}
Three steps on the scale of temperature. The bars are the factors for a barrier of 50 and of 100 kJ/mol. For the same barrier the warm end of the scale is the lazy one.
:::

You may ask why a refrigerator is worth its price, if it only wins a factor of four to eighteen. Turn it around. A single reaction that needs one day outside needs four to eighteen days inside. This is no rule for food. How long a food keeps in the refrigerator stands on its package, and @sec:war-living shows why no single slope can tell you.

::: check chk:ten-degrees
1. A reaction gets 3 times as fast from 25 to 35 °C. Is its barrier larger or smaller than 53 kJ/mol? Then compute it.
2. The same reaction, with the same barrier, goes from 100 to 110 °C. Is the factor 3, more, or less?
3. Somebody measured a factor of 2 from 25 to 35 °C and says: "So from 25 to 75 °C it is $2^5 = 32$." Is this number too high or too low?
4. In @fig:war-check-ten-degrees one of the three curves has the barrier of 80 kJ/mol. Which one?
:::

::: figure fig:war-check-ten-degrees {fig=p4-05-check-ten-degrees width=0.85}
For the check question 4. Three reactions that are equally fast at 25 °C.
:::

All of this took the slope as known. But a slope comes from points, and points have scatter.
