---
title: Solutions
---

## Check yourself

::: answer chk:gue-below
1. 0.36 eV is wrong, because it lies below the lowest level. The value 3.4 eV looks silly and is possible. A bad curve can have any energy above the line.
2. It is $0.90 \times 1 + 0.10 \times 16 = 2.5$.
3. The bar with 0.93. It ends below the line, and no curve has such an energy. The bars with 1.01 and 1.22 belong to the parabola and the tent. The curve with waves would need a much longer bar.
4. The curve breaks a rule. A jump is a slope that is steep without end, so the energy has no limit. (That also lies above the line, but it tells you nothing.)
:::

::: answer chk:gue-square
1. $0.03^2 \times (4 - 1) = 0.0027$, or 0.27 percent.
2. It falls to a ninth.
3. All of the error 0.02 would have to come from state 2, which costs 3 for each unit of chance. So the chance is at most $0.02/3 = 0.0067$.
:::

::: answer chk:gue-knob
1. The motion costs 1.5 and the pull gives $-2\sqrt{2/\pi} = -1.596$. The sum is −0.096 $E_\mathrm{h}$. The motion is too large, so the bell is too narrow.
2. A is too narrow. It has the largest pull, but the motion eats up most of it. B is too wide. Its motion is cheap, and its pull is weak. C is the best one, because its pull is just twice its motion.
3. $\tfrac12 \times 1.21 - 1.1 = -0.495$. This is 1 percent too high, for an error of 10 percent in the knob.
4. It is the right function. The equality in @law:gue-variational holds only for a state with the lowest energy.
:::

::: answer chk:gue-mixture
1. The coupling becomes $+0.8488$, and nothing else in the table changes. The energies stay. The best mixture has $c_2 = -0.2633\,c_1$, and the cloud leans to the right.
2. The first function by itself, with the energy 2. Without a coupling nothing is won by mixing.
3. Cloud B leans to the left. It belongs to the box whose right half is raised. Cloud C has two hills and belongs to the box with a high bump in the middle. Cloud A leans to the right and belongs to none.
4. Higher. With the wrong sign the mixture leans to the expensive side. Its energy is 2.613.
:::

::: answer chk:gue-elements
1. Pair B, the states 1 and 2. The bump is symmetric about the middle. One of the two functions keeps its sign there and the other changes it, so the two halves of the product cancel.
2. There are $12 \times 13/2 = 78$.
3. The high states get only small shares. A coupling of the same size works against a larger and larger gap.
:::

::: answer chk:gue-overlap
1. The two functions are the same. The two rows of the equation say the same thing, and you have one function and not two. Throw one out.
2. Because the area under $\phi^2$ has a third part, $2c_1c_2S$, which belongs to both bells. The chance does not split into two.
3. Try $c_1 = c_2 = 1$. Both rows of @eq:gue-two-with-overlap then say $H_{11} + H_{12} = E(1 + S)$. Try $c_1 = 1$ and $c_2 = -1$. Both rows say $H_{11} - H_{12} = E(1 - S)$.
4. $S_{12}$ has no unit. $H_{12}$ is an energy.
:::

::: answer chk:gue-hidden
1. The distance itself, computed with a growing set of functions. It must stand still. The energy says little about it.
2. The energy is $1 + 0.0025 \times 3/1.0025 = 1.0075$. On the left it is in $\tfrac12 + 2 \times 0.05 \times 0.4244/1.0025 = 0.542$ of all measurements.
3. None. Each of them stays or falls, and a fourth one appears.
:::

## First steps

::: solution exr:gue-impossible
*(a)* 0.33 eV is wrong. The right function has the lowest level itself, 0.376 eV.

*(b)* All bars stand on the line at 0.376 eV, and only the wrong one ends below it. The curve for 0.38 is one smooth hill. For 1.50 eV, four times the lowest level, a good choice is a hill and a valley, the second state. The curve for 12 eV has many waves or a steep place. The clouds are the squares: one hill, two hills, and many hills.

*(c)* The average is 2.3 eV. It is worse than five of the seven numbers. All errors go up, so they do not cancel in an average. The best value is the *lowest* possible one, here 0.376 eV.
:::

::: solution exr:gue-flat-table
*(a)* Take the height one. The ramps have the slope $1/a$ over the total width $2a$, so $\int\phi'^2\,\mathrm{d}x = 2/a$. Each ramp gives $a/3$ to the area under $\phi^2$, and the flat part gives $1 - 2a$. Together this is $1 - \tfrac43a$. The rest is @eq:gue-steepness.

*(b)* The energy is lowest where $a\left(1 - \tfrac43a\right) = a - \tfrac43a^2$ is largest. Its slope $1 - \tfrac83a$ is zero at $a = \tfrac38$. The energy is $\frac{2}{\pi^2 \times 0.375 \times 0.5} = 1.081$. So the slow ramp wins, and 0.4 was the best of the three guesses.

*(c)* It gives $12/\pi^2 = 1.216$. The flat part is gone, and the table is the tent.
:::

::: solution exr:gue-two-rooms
*(a)* It is $8/(3\pi\sqrt2) = 0.600$. You would find it there in $0.600^2 = 36$ percent of all measurements.

*(b)* The second state of the long box has one full hill in the left half, and this hill has exactly the shape of the old function. The lowest state of the long box is largest where the old function is already zero. The second state gets $\tfrac12$ of the chance.

*(c)* It is higher. The old function is a trial function for the long box, and not its lowest state. (Its energy is four times the lowest level of the long box. The wall was gone too fast to take any energy away.)
:::

::: solution exr:gue-mixture-from-graph
*(a)* At 0° there is only the first function, so $H_{11} = 1.0$. At 90° there is only the second, so $H_{22} = 3.0$.

*(b)* The lowest place is near −18°, with 0.75. The highest one is at 72°, with 3.25. The sum is $H_{11} + H_{22} = 4$, as it must be.

*(c)* It is positive, because the best mixture has two coefficients with opposite signs. At 45° the energy is $\tfrac12(H_{11} + H_{22}) + H_{12} = 2.75$. So $H_{12} = 0.75$.
:::

::: solution exr:gue-below-hydrogen
*(a)* It lies below −0.5 $E_\mathrm{h}$. No trial function for hydrogen can do this.

*(b)* He forgot the overlap. He solved $\mathsf{H}\mathbf{c} = E\,\mathbf{c}$, but the two bells have $S$ = 0.561. So the area under $\phi^2$ is not $c_1^2 + c_2^2$, and he divided by a number that is too small.

*(c)* It matters by 2 eV. The energy of a function by itself says little about its help in a mixture. The coupling and the overlap decide.
:::

## Two ideas

::: solution exr:gue-fin
*(a)* The slope is $2x - 3x^2$. It is zero at $x = \tfrac23$.

*(b)* The square of the slope is $4x^2 - 12x^3 + 9x^4$, with the area $\tfrac43 - 3 + \tfrac95 = \tfrac{2}{15}$. The square of the height is $x^4 - 2x^5 + x^6$, with the area $\tfrac15 - \tfrac13 + \tfrac17 = \tfrac{1}{105}$. The ratio is 14, and the energy is $14/\pi^2 = 1.418$. That is 42 percent too high.

*(c)* They give $0.874 + 4 \times 0.123 = 1.366$. The rest of the chance is only 0.003, but it sits in high states and brings the missing 0.05.

*(d)* Its mirror image, $x(1 - x)^2$. The sum of the two is $x(1 - x)$, the parabola, with an error of 1.3 percent.
:::

::: solution exr:gue-bell-for-a-spring
*(a)* The energy is $\frac g2 + \frac1{8g}$. The slope $\frac12 - \frac1{8g^2}$ is zero at $g = \tfrac12$, and the energy is $\tfrac14 + \tfrac14 = \tfrac12$. This is the right value. So the bell with $g = \tfrac12$ *is* the lowest function of the spring.

*(b)* The energy is $\frac g2 + \frac{3}{16g^2}$. The slope $\frac12 - \frac{3}{8g^3}$ is zero at $g^3 = \tfrac34$, so $g = 0.909$. The energy is $0.4543 + 0.2271 = 0.6814$.

*(c)* It is $0.0134/0.6680 = 2.0$ percent too high. The wall $x^4$ is lower than a spring near the middle and much steeper outside. So the right function is flatter at the top and falls faster at the sides.
:::

::: solution exr:gue-helium-ion
*(a)* Only the pull gets the factor: $E/E_\mathrm{h} = \tfrac32g - 2Z\sqrt{2g/\pi}$.

*(b)* The slope is zero at $\sqrt g = \tfrac{2Z}{3}\sqrt{2/\pi}$, or $g = \frac{8Z^2}{9\pi}$. The energy is $-\frac{4Z^2}{3\pi}$. For $Z = 2$ this is $g$ = 1.132 and −1.698 $E_\mathrm{h}$.

*(c)* It is $\frac{4}{3\pi}\big/\frac12 = 0.849$ for both. The two atoms have the same shape at another scale. If you measure lengths in $a_0/Z$, nothing is left that knows about $Z$.
:::

::: solution exr:gue-two-wells
*(a)* By question 3 of @chk:gue-overlap they are $(-1.0 - 0.8)/1.5 = -1.2$ eV and $(-1.0 + 0.8)/0.5 = -0.4$ eV.

*(b)* They are −1.8 eV and −0.2 eV. The overlap makes the gain of the lower level much smaller, from 0.8 to 0.2 eV. The upper level sinks a little.

*(c)* The upper one. It goes up by 0.6 eV, and the lower one goes down by 0.2 eV. This is a rule for all pairs with an overlap, and in Chapter 10 it says why two helium atoms do not bind.
:::

::: solution exr:gue-bump
*(a)* Your guess stands on your paper. Do not change it.

*(b)* $H_{11} = 1 + 4 \times 0.6090 = 3.436$, $H_{33} = 9 + 4 \times 0.3333 = 10.333$ and $H_{13} = -1.654$. The middle is 6.885 and half of the gap is 3.449. So
$$ \frac{E}{E_1} = \qty{6.885}{} - \sqrt{\qty{3.449}{}^2 + \qty{1.654}{}^2} = \qty{3.060}{}. $$
State 2 is odd about the middle, and the bump is even. Its coupling to both states is zero.

*(c)* The first row gives $c_3 = \frac{3.436 - 3.060}{1.654}\,c_1 = 0.227\,c_1$, and normalized (0.975, 0.222). At the middle the function is $\sqrt2\,(0.975 - 0.222) = 1.065$. At 0.29 it is $\sqrt2\,(0.975 \times 0.790 + 0.222 \times 0.397) = 1.214$. The cloud there is 1.47, and in the middle it is 1.14. So B is right: two hills with a shallow dip.

*(d)* The energy 3.06 lies below the top of the bump at 4. A ball would have to be on one side. The electron is still often in the middle, as in the walls of Chapter 2. With many functions the energy comes to 3.048.
:::

::: solution exr:gue-energy-against-density
*(a)* The points lie nearly on a straight line.

*(b)* From the first point to the last the slope is $\log(76.0/6.2)/\log(75.6/0.054) = 0.35$. A factor of 1000 in the energy gives $1000^{0.35} = 11$ in the density.

*(c)* From 6.2 to 1 percent is a factor of 6.2. The energy needs $6.2^{1/0.35} = 180$. So you would need an error of about $3 \times 10^{-7}E_\mathrm{h}$.

*(d)* For example: "On this line an energy error of $10^{-5}E_\mathrm{h}$ still leaves 3 to 4 percent in the density at the nucleus, so do not take that density from our function."
:::

## An evening each

::: hint exr:gue-how-much-is-right
Start with @eq:gue-excess. All levels from the second one on lie at $E_2$ or higher. What happens to the sum if you put $E_2$ in place of each of them?
:::

::: solution exr:gue-how-much-is-right
*(a)* In @eq:gue-excess each bracket is at least $E_2 - E_1$. So $E[\phi] - E_1 \ge (c_2^2 + c_3^2 + \cdots)(E_2 - E_1)$, and the sum in the bracket is $1 - c_1^2$. Divide by $E_2 - E_1$.

*(b)* The chance of all wrong states is at most $0.0132/3 = 0.0044$, so $c_1^2$ is at least 0.9956. The computed value is $960/\pi^6 = 0.99856$. The promise holds, and the truth is better.

*(c)* A symmetric curve has no share of state 2. The first state that can be mixed in is the third, with $E_3 - E_1 = 8$. So their chance is at most $0.0132/8 = 0.0017$, and $c_1^2$ is at least 0.9983.

*(d)* The error is 0.0756 and the gap 0.375. So their chance is at most 0.202, and $c_1^2$ is at least 0.798. The computed 0.957 is well above.
:::

::: hint exr:gue-odd-state
What is the area under the product of an odd and an even function? Which states of the box are even?
:::

::: solution exr:gue-odd-state
*(a)* The states with an odd number are even about the middle. An odd guess has no share of them. Its energy is an average of $E_2, E_4, \ldots$ only, and none of these lies below $E_2$.

*(b)* $\phi = x - 3x^2 + 2x^3$ has the slope $1 - 6x + 6x^2$. The area under the square of the slope is $\tfrac15$, and under the square of the height $\tfrac1{210}$. So $E/E_1 = 42/\pi^2 = 4.255$. The right value is 4, and the error is 6 percent.

*(c)* The step breaks the mirror. The states are then neither even nor odd, so an odd guess can have a share of the lowest one. The promise is gone. You must take the second eigenvalue of a matrix (@sec:gue-higher-levels).
:::

::: hint exr:gue-your-own-bells
Go through @ex:gue-two-bells line by line and keep five digits. To test your overlap, put in 0.2 and 1.3 first.
:::

::: solution exr:gue-your-own-bells
We take 0.2 and 1.5.

*(a)* $S = 0.5173$, $H_{11} = -0.4136$, $H_{22} = 2.25 - 1.9544 = 0.2956$ and $H_{12} = 0.5173\,(0.5294 - 1.4712) = -0.4872$, in hartree.

*(b)* The equation is $0.7324E^2 - 0.3859E - 0.3596 = 0$. Its lower root is −0.4851.

*(c)* It is 3.30 to 1 for the wide bell.

*(d)* It is worse by 0.0007 $E_\mathrm{h}$, or 0.019 eV. Some other choices: 0.15 and 1 give −0.4824, 0.25 and 2 give −0.4827, and 0.15 with 2 gives −0.4594. The valley is flat near the best place, so round numbers do well. Far from it the energy rises faster and faster.
:::

::: hint exr:gue-no-use
Two blocks without overlap make a matrix with two rows. Write its lower energy with @eq:eig-levels, and use $\sqrt{1 + x} \approx 1 + \tfrac x2$ for a small $x$.
:::

::: solution exr:gue-no-use
*(a)* When the coupling $H_{\phi\chi}$ is zero. The table is then already diagonal, and $E$ stays the lowest energy as long as $H_{\chi\chi}$ is above it.

*(b)* With the gap $D = H_{\chi\chi} - E$ the lower energy is $E + \tfrac D2 - \sqrt{\tfrac{D^2}4 + H_{\phi\chi}^2}$. The root is $\tfrac D2\sqrt{1 + 4H_{\phi\chi}^2/D^2} \approx \tfrac D2 + H_{\phi\chi}^2/D$. What is left is $E - H_{\phi\chi}^2/D$.

*(c)* The gain is $0.130^2/8.22 = 0.0021$, and $1.7765 - 0.0021 = 1.7744$. It agrees.

*(d)* A function of the wrong symmetry: state 2 for the box with a bump in the middle. A function that repeats what is there: the bell with 0.21 beside the one with 0.20. A function with a high energy and a weak coupling: a sine with many waves in the box with the step.
:::

::: hint exr:gue-learning-machine
Look at the third line of the list each time before you say anything about the second.
:::

::: solution exr:gue-learning-machine
*(a)* The rule "lower is better" is enough, because nothing lies below the right energy. The net needs the operator $\hat H$, and no example.

*(b)* No. The printed number is the average over a sample. It has a statistical error of 0.0006, and it lies 0.0007 below the line. Such a distance is common. The *true* average energy of the function lies above the line. A number that stayed below by ten of its errors would be a sign of a fault in the program.

*(c)* The energy is good. By @exr:gue-how-much-is-right only a small chance is left for the other states. You do not know the density at the nucleus or far outside. Ask for one of these quantities, at several stages of the learning.

*(d)* The first one. If both programs have the same $\hat H$ and no fault, the lower average belongs to the better guess, and 0.014 is about ten times the error of the difference. For a method without the principle a lower number may also be a worse one. (Lower means better for the energy. For other questions, see @mis:gue-right-everywhere.)
:::
