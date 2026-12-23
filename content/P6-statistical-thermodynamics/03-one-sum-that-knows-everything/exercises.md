---
title: Problems
---

The constant of Boltzmann and the gas constant are in the front of the volume. All energies are counted from the lowest level. Molecules are marked: they sit at fixed places. A gap in kJ/mol goes with $RT$, and a gap in kelvin goes with $T$.

::: exercise exr:prt-three-states {level=1 kind=computation}
**Count it first.** A molecule in a crystal has the three states of @fig:prt-problem-three, at 0, 1.0 and 2.5 kJ/mol.

*(a)* Before you compute: between which two numbers must the sum lie at every temperature?

*(b)* Compute $q$ and the three shares at 300 K.

*(c)* What is the energy of a mole at 300 K?

*(d)* At 50 K the shares are 91.5, 8.3 and 0.2 %, and at 1000 K they are 38.1, 33.8 and 28.2 %. Which share only falls, and which one only grows? What does the middle one do in the end?
:::

::: figure fig:prt-problem-three {fig=p6-03-problem-three-states width=1}
A molecule with three states. The energies are in kJ/mol.
:::

::: exercise exr:prt-limits {level=1 kind=context views=true}
@fig:prt-problem-limits shows the sums of four molecules against the temperature.

*(a)* One molecule has two states with a gap. One has three states with the same energy. One has one state below and five above it. One has a ladder without an end. Which curve belongs to which?

*(b)* Where does each curve start, and what does the start say?

*(c)* Where does each curve end?
:::

::: figure fig:prt-problem-limits {fig=p6-03-problem-limits width=1}
The sum $q$ of four molecules against $kT$, in units of the first gap.
:::

::: exercise exr:prt-gap-from-hump {level=1 kind=computation}
The heat capacity of a salt has a hump with its top at 12 K.

*(a)* How large is the gap, in kelvin and in J/mol?

*(b)* The hump is only 0.22 $R$ high. How can this be, if two states always give 0.44 $R$?

*(c)* Another salt has a hump of 1.02 $R$. What do you say about its upper level?
:::

::: exercise exr:prt-co-doors {level=1 kind=estimation}
A molecule of CO that turns has the levels $J(J+1)\times2.77$ K, with $J$ = 0, 1, 2 and so on [@huberherzberg2026]. The level $J$ has $2J+1$ states (@law:vib-rotor).

*(a)* Which levels lie below $kT$ at 300 K?

*(b)* How many states do these levels have together? Take this as an estimate of $q$.

*(c)* The full sum is 108.8. Why does such a rough count come so near?

*(d)* The first step of the shaking is 3084 K. How many states of the shaking are open?
:::

::: exercise exr:prt-ladder-energy {level=2 kind=derivation}
A ladder without an end has $q = 1/(1-\mathrm{e}^{-x})$, with $x = \varepsilon/(kT)$.

*(a)* Find the energy of one molecule from the slope of $\ln q$. You should get @eq:prt-energy-ladder.

*(b)* For a small $x$ use $\mathrm{e}^x \approx 1 + x + \tfrac12x^2$. Show that the energy is nearly $kT - \tfrac12\varepsilon$.

*(c)* Test (b) with $x = 0.1$.

*(d)* What is the heat capacity of a hot ladder? What does it have to do with the size of the step?
:::

::: exercise exr:prt-minus-p-ln-p {level=2 kind=derivation}
A molecule has one state at zero and two states with the energy $\varepsilon$. The temperature is such that the factor of an upper state is one half.

*(a)* Find $q$ and the three shares.

*(b)* Compute the entropy of a molecule from the shares, with $-k\sum p_i\ln p_i$.

*(c)* Compute it again from $U/T + k\ln q$. For this you need $\varepsilon/(kT)$. What is it?

*(d)* A friend puts only *two* terms into (b), one for each level, with the shares one half and one half. What does he get, and what did he forget?
:::

::: exercise exr:prt-oxygen-room {level=2 kind=data}
**Is this a test?** The tables of the National Bureau of Standards give the heat capacity of oxygen at 25 °C as 7.016 cal/(mol K), with 4.184 J for a calorie [@wagman1968].

*(a)* Write it in $R$, and take away $\tfrac72R$.

*(b)* Compute the part of the shaking for a ladder with 2239 K at 298.15 K. How well do they agree?

*(c)* The tables do not say on this line if the value was measured with a heater or computed from a spectrum. Is the agreement a test of the Boltzmann factor? What would you have to find out?
:::

::: exercise exr:prt-two-shapes {level=2 kind=computation}
A chain molecule has a stretched shape and a bent one. The bent shape costs 3.0 kJ/mol, but there are two ways to bend: to the left and to the right. (The numbers are round ones, for this problem.)

*(a)* Compute $q$ and the share of the bent molecules at 300 K.

*(b)* At which temperature are half of the molecules bent?

*(c)* Compute the energy and the entropy of a mole at 300 K.

*(d)* Give the bent shape its own Helmholtz energy, $\varepsilon - kT\ln g$, for a mole. What is it at 300 K, and at the temperature of (b)?
:::

::: exercise exr:prt-box-one {level=2 kind=derivation}
One helium atom is in the lowest state of a box with a length of 1.0 nm. It moves only along the box. Its energy is $\varepsilon = h^2/(8mL^2)$ (@eq:box-levels).

*(a)* You push the wall in. Show that the wall pushes back with the force $2\varepsilon/L$.

*(b)* Compute $\varepsilon/k$ and the force. The mass is 4.0026 u.

*(c)* A ball of the same energy flies to and fro between the walls. How often does it hit one wall in a second, and what is its mean push? Compare with (a).

*(d)* A chemist says: "A force needs a hit." What do you answer?
:::

::: exercise exr:prt-balance {level=2 kind=context views=true}
Take @fig:prt-a-u-ts, which has $U$, $TS$ and $A$ of a mole with two states.

*(a)* Which curve is higher at each temperature, $U$ or $TS$? What does this say about the sign of $A$?

*(b)* There are two ways to write $A$ here: $U - TS$ and $-RT\ln q$. Which one shows that two things pull against each other? Which one do you take for a computation?

*(c)* How steep is the curve of $A$ in the great cold, and in the great heat?

*(d)* Above 300 K the curve of $U$ is nearly flat, but $A$ goes on down. Where does this come from?
:::

::: exercise exr:prt-cold-thermometer {level=2 kind=context}
You want to measure a temperature near 1 K. You have a crystal whose molecules have two states with a gap of 2.4 K, and you can measure its heat capacity.

*(a)* Where is the top of the hump?

*(b)* You measure 0.30 $R$. Show with @eq:prt-hump that 0.62 K and 1.77 K both fit. How do you find out which one is true?

*(c)* One percent more in the heat capacity means 0.004 K at the lower temperature and 0.015 K at the higher one. Which side of the hump is better for a thermometer?

*(d)* Why is the top itself a bad place?
:::

::: exercise exr:prt-spread {level=3 kind=derivation}
The energies of single molecules are spread around their mean. Call the mean energy $\langle\varepsilon\rangle$ and the mean of the squares $\langle\varepsilon^2\rangle$. The square of the spread is $\sigma^2 = \langle\varepsilon^2\rangle - \langle\varepsilon\rangle^2$.

*(a)* Write $\langle\varepsilon\rangle$ as a quotient of two sums. Take its derivative with $T$, and show that the heat capacity of one molecule is
$$ \frac{\sigma^2}{kT^2}. $$

*(b)* What is $\sigma^2$ for two states with the share $p$ in the upper one?

*(c)* Test it for 1 kJ/mol at 300 K. The heat capacity is 0.0386 $R$.

*(d)* Explain the hump once more, now with the spread.
:::

::: exercise exr:prt-two-humps {level=3 kind=data}
A crystal has two kinds of molecules, as many of one as of the other. Each kind has two states. The heat capacity for one mole of each kind together is in the table. (It was computed for this problem.)

| $T$ in K | 1 | 1.5 | 2 | 2.5 | 3 | 4 | 5 | 7 |
| ------------ | -----: | -----: | -----: | -----: | -----: | -----: | -----: | -----: |
| $C/R$ | 0.089 | 0.283 | 0.407 | 0.439 | 0.420 | 0.336 | 0.257 | 0.168 |

| $T$ in K | 10 | 15 | 20 | 25 | 30 | 40 | 60 |
| ------------ | -----: | -----: | -----: | -----: | -----: | -----: | -----: |
| $C/R$ | 0.171 | 0.321 | 0.429 | 0.453 | 0.430 | 0.341 | 0.199 |

*(a)* Draw the points against the logarithm of $T$. Find both gaps.

*(b)* The second top is a little higher than 0.439. Why?

*(c)* A friend measures only from 5 K upwards and takes the area under $C/T$. Which part of the entropy of the first hump does he miss?

*(d)* What would the curve look like if both kinds had the *same* gap?
:::

::: exercise exr:prt-gap-and-pressure {level=3 kind=derivation}
In the upper of two states a molecule needs a little more room. In a crystal under the pressure $p$ it must push the others away, so the gap grows with the pressure: $\Delta E(p) = \Delta E_0 + p\,\Delta V$.

*(a)* Write the quotient of the two shares at the pressure $p$.

*(b)* Take the logarithm of this quotient, and its slope with $p$ at a constant temperature. Do you know this rule from P3?

*(c)* $\Delta E_0$ is 3.0 kJ/mol and $\Delta V$ is 5 cm³/mol. How large is the share of the upper state at 300 K without pressure, and at 1000 bar? (The numbers are round ones, for this problem.)

*(d)* In which direction does pressure push a balance? Say it in one sentence.
:::

::: exercise exr:prt-hidden-hump {level=3 kind=estimation}
A crystal takes up heat by the motion of all its atoms too. In the cold this part is about $1944\,(T/\theta)^3$ in J/(mol K), where $\theta$ is a temperature that belongs to the crystal. (Chapter 8 finds this formula. Take it here as given.)

*(a)* The top of a hump of two states is 3.65 J/(mol K) high. At which $T/\theta$ is the part of the crystal as large as this?

*(b)* A crystal has $\theta$ = 150 K. Up to which temperature of the top is the hump the larger part?

*(c)* What gap belongs to this top? Is it large or small for a molecule?

*(d)* The top lies at 2 K. How large is the part of the crystal there?
:::

::: exercise exr:prt-wrong-row {level=3 kind=data}
Somebody computed the sum of a molecule with two states, and typed it into a table. One of the six numbers has two digits in the wrong order.

| $T$ in K | 50 | 100 | 150 | 200 | 300 | 400 |
| ------------ | -----: | -----: | -----: | -----: | -----: | -----: |
| $q$ | 1.0183 | 1.1353 | 1.3636 | 1.3679 | 1.5134 | 1.6065 |

*(a)* You do not know the gap. Find a quantity that must be the same for all six, if they are right.

*(b)* Which number is wrong? How should it read?

*(c)* What energy would somebody find at 125 K and at 175 K, who takes the slope from this table without a look? The right values are about 279 and 402 J/mol.

*(d)* The molecule could also have a third state, far up. How would you see this in a table for higher temperatures?
:::
