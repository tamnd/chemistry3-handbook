---
title: The mean energy is a slope
---

You have the shares. So you can find the mean energy of a molecule, as you find the mean mark of a class. Then we throw the shares away, keep only the sums of the strip, and find the same energy a second time.

## The long way: from the shares {#sec:prt-from-shares}

For a mean you multiply each value by its share and add. For energies this is
$$ U = N\sum_i p_i\,\varepsilon_i $$ {#eq:prt-mean}
for $N$ molecules. We count the energy from the lowest level, so $U$ is the energy above the state in which all molecules are at the bottom. The energy that the sample has even there is left out. No measured heat tells you about it.

::: figure fig:prt-mean-from-shares {fig=p6-03-mean-from-shares width=1}
The mean energy of the levels 0, 1 and 3, line by line. Factor, share, and the share multiplied by the energy. The last column adds up to 1.000 unit.
:::

@fig:prt-mean-from-shares does it for the ladder 0, 1, 3 in four lines. The mean comes out as one unit for each molecule. It has to, because in @sec:bol-one-unit we *gave* the crowd one unit for each molecule, and we found the factor 0.794 from that. Now we go the other way, from the factor to the energy, and the circle is closed.

For two states the sum has only one term that is not zero. At 300 K and 1 kJ/mol the energy of a mole is $0.401\times\qty{1000}{J} = 401$ J.

## The short way: from the strip {#sec:prt-from-slope}

Now cover the shares with your hand. You have a list of $q$ for some temperatures and nothing else.

::: derivation der:prt-energy (Where the energy sits in the sum) {lean="none: calculus, the derivative of a sum of exponentials"}
1. How does one term change when it gets warmer? The level stays where it is, and only $T$ moves:
$$ \frac{\partial}{\partial T}\,g_i\,\mathrm{e}^{-\varepsilon_i/(kT)} = \frac{\varepsilon_i}{kT^2}\;g_i\,\mathrm{e}^{-\varepsilon_i/(kT)}. $$
Each term grows, and it grows in step with its energy. The term of the lowest level does not grow at all.
2. Add all terms, and divide by $q$. On the right stand the shares of @eq:prt-share:
$$ \frac1q\,\frac{\partial q}{\partial T} = \frac{1}{kT^2}\sum_i p_i\,\varepsilon_i. $$
3. The left side is the derivative of $\ln q$. The sum on the right is the mean energy of one molecule. So
$$ \sum_i p_i\,\varepsilon_i = kT^2\,\frac{\partial \ln q}{\partial T}. $$ {#eq:prt-energy-one}
:::

::: law law:prt-energy (The energy from the sum) {lean="none: the derivation before it, for a sample of N molecules or for a whole sample"}
For $N$ molecules that do not feel each other, at a fixed volume,
$$ U = NkT^2\left(\frac{\partial \ln q}{\partial T}\right)_V. $$ {#eq:prt-energy}
:::

Look at step 1 again, for it is the whole secret. Take one door and look how wide it is open. When it gets a little warmer, by which *part of itself* does it grow? For a dear door this part is large, though the door may still be nearly shut. For a cheap door it is small. A door that costs nothing is open already and does not move. So the growth of the doors tells you what they cost. The receipt with one number was hopeless. A receipt for each temperature is not.

You can say it with percents. When the sample gets one percent warmer, $q$ grows by $U/(NkT)$ percent. At 300 K our mole has $U = 401$ J and $RT = 2494$ J. So $q$ grows by 0.16 %.

::: figure fig:prt-slope {fig=p6-03-slope-of-ln-q width=1}
The logarithm of $q$ for two states against the temperature, with the tangent at 300 K. The slope is $5.36\times10^{-4}$ for each kelvin. Multiplied by $RT^2$ it is the energy of a mole.
:::

::: example ex:prt-three-ways-to-one-energy (Three ways to 401 joules)
Two states lie 1 kJ/mol apart, and $T = \qty{300}{K}$. We want the energy of a mole.

*From the shares.* The upper share is 0.4011, so $U = 0.4011\times\qty{1000}{J/mol} = \qty{401.1}{J/mol}$.

*From the strip.* At 299 K the logarithm of $q$ is 0.512 113, and at 301 K it is 0.513 185. The slope is
$$ \frac{\qty{0.513185}{} - \qty{0.512113}{}}{\qty{2}{K}} = \qty{0.000536}{1/K}, $$
and $U = \qty{8.3145}{J/(mol.K)}\times(\qty{300}{K})^2\times\qty{0.000536}{1/K} = \qty{401}{J/mol}$.

*From the derivative.* With $x = \varepsilon/(kT) = 0.4009$ the formula of the next example gives $\qty{1000}{J/mol}/(\mathrm{e}^{0.4009}+1) = \qty{401.1}{J/mol}$.

*Look back.* The second way uses nothing but two sums. But it takes the difference of two numbers that are nearly equal. With only three digits, 0.512 and 0.513, you would find 374 J. A slope from a table needs many digits.
:::

::: figure fig:prt-two-roads {fig=p6-03-two-roads-to-the-energy width=1}
Two roads from the levels to the energy at 300 K. The upper road goes over the shares. The lower one goes over the sums at 299 and 301 K.
:::

@fig:prt-two-roads has both roads in one picture. Why should you want the lower one, if the upper one is so simple? Because for a gas of many molecules nobody can list the shares, and yet we shall find the sum with one formula. And because a computer or a table often gives you only $\ln q$.

## Two states and a ladder {#sec:prt-two-energies}

Put the sums of the first section into @eq:prt-energy, and you get two formulas that come back in many chapters.

::: example ex:prt-energies (The energy of two states and of a ladder)
*Two states.* Here $q = 1 + \mathrm{e}^{-x}$ with $x = \varepsilon/(kT)$. The upper share is $\mathrm{e}^{-x}/(1+\mathrm{e}^{-x})$. Multiply above and below by $\mathrm{e}^{x}$, and the mean energy of one molecule is
$$ \frac{\varepsilon}{\mathrm{e}^{\varepsilon/(kT)} + 1}. $$ {#eq:prt-energy-two}
*A ladder.* The sum is $1/(1-\mathrm{e}^{-x})$. Its logarithm is $-\ln(1-\mathrm{e}^{-x})$, and its slope gives
$$ \frac{\varepsilon}{\mathrm{e}^{\varepsilon/(kT)} - 1}. $$ {#eq:prt-energy-ladder}
*Look back.* The two differ in one sign. For $\ce{I2}$ at 298 K the ladder has the energy $\varepsilon/1.80$, which is 171 K when you divide it by $k$. @exr:prt-ladder-energy asks you to do the step with the slope.
:::

In the cold $\mathrm{e}^x$ is huge, and the 1 beside it does not matter. Then a ladder and two states are the same: almost nobody is up, and whoever is up sits on the first step. In the heat $\mathrm{e}^x$ is close to 1. Then the sign decides everything. Two states get $\varepsilon/2$ at most. The ladder divides by a number near zero, and its energy grows without end.

::: figure fig:prt-climbs-to-half {fig=p6-03-energy-climbs-to-half width=1}
The mean energy of two states against the temperature, for a gap of 1 kJ/mol. The dashed line is half the gap.
:::

@fig:prt-climbs-to-half has the curve of two states. The first 100 K bring 231 J into the mole. The second 100 K bring 123 J, and the third bring 47 J. The sample gets full, although it is only half full. In @fig:prt-move-the-gap you can change the gap and watch three curves at once.

::: figure fig:prt-move-the-gap {fig=p6-03-move-the-gap width=1 interactive=move-the-gap}
The sum, the energy and the heat capacity of two states for the gaps 0.5, 1 and 2 kJ/mol. A larger gap moves each curve to the right.
:::

::: pitfall pit:prt-zero (Where is your zero?)
Suppose that you count all energies from another floor, and each becomes larger by $c$. Then each factor becomes smaller by $\mathrm{e}^{-c/(kT)}$, and so does $q$. The shares stay the same (@exr:bol-add-constant). The energy of each molecule becomes larger by just $c$. The heat capacity does not notice. So before you compare two values of $q$ from two books, ask where their zero is. Ours is the lowest level. Then $q$ is never below 1, and it means open doors.
:::

::: check chk:prt-hot-limit
@fig:prt-check-hot shows the mean energy of three molecules against the temperature. All three have the same first step. One has two states, one has three states at 0, 1 and 2 steps, and one has a ladder without an end. Which curve is which, and where does each end?
:::

::: figure fig:prt-check-hot {fig=p6-03-check-hot-limit width=1}
The mean energy of three molecules, in steps, against $kT$ in steps.
:::
