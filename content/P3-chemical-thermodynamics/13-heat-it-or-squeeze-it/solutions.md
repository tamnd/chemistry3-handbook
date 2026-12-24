---
title: Solutions
---

## Check yourself

::: answer chk:k-and-temperature
1. Line B falls towards the cold, so its constant grows with warmth, and it takes up heat. Line A is the steepest one that climbs, so it gives off the most.
2. From (1.60, −1.0) to (2.10, 2.0) the slope is 3.0 for $0.50 \times 10^{-3}\,\unit{K^{-1}}$, so 6000 K. $\Delta H^\circ = -8.314 \times 6000 = \qty{-49.9}{kJ/mol}$.
3. Still 10, if the heat stays zero between the two temperatures. The entropy drives it: $\Delta S^\circ = R\ln 10 = \qty{19.1}{J/(K mol)}$.
4. The first half is true. A reaction has no needs. When it takes up heat $q$, the surroundings lose the entropy $q/T$. In a hot place this loss is smaller, so the balance moves to the products.
:::

::: answer chk:pressure-moves
1. Only under the piston. With fixed walls the partial pressures of $\ce{A2}$ and A stay. Under the piston both fall, two molecules stand above the line and one below, so the reaction goes to the right, to more single atoms.
2. Nothing. Two molecules become two, and the common factor drops out of the quotient.
3. All partial pressures are halved, so $Q_\mathrm{r}$ becomes $(1/2)^{-2} = 4$ times as large. Ammonia breaks up until $Q_\mathrm{r}$ is back at $K$.
4. $K$ is the same at both pressures. Right after the squeeze it is $Q_\mathrm{r}$ that is a quarter of $K$, and so more ammonia forms, until $Q_\mathrm{r} = K$ again.
:::

::: answer chk:ammonia-ideal
1. The highest line is 300 atmospheres, the lowest is 10. So R is 300, P is 100 and Q is 10 atmospheres.
2. About 400 °C at 100 atmospheres, and about 490 °C at 300 atmospheres. Three times the pressure buys 90 degrees.
3. At low pressure $y$ is nearly $q$, and doubling works. At 300 atmospheres $q$ is 0.69. Doubled, it is 1.38, and $y$ goes only from 32 to 44 percent. The left side of the equation climbs steeply, since little nitrogen and hydrogen are left.
4. The line of the speed moves to the left. The ammonia at balance does not change.
:::

::: answer chk:ammonia-real
1. $K_\phi = 0.80/(1.10 \times 1.05) = 0.69$. It is below 1, so $Q_x$ must be larger than in an ideal mixture: more C.
2. By $1/\sqrt{0.219} = 2.1$.
3. Too large. It gives $5.04 \times 10^{-5}$, and with $K_\phi = 0.891$ it is $4.49 \times 10^{-5}$.
4. One hit at one pressure is no proof. Another error in the sum has the opposite sign. At 10 and at 50 atmospheres the ideal law misses, and with a steady error of 5 percent in the heat part removed, only the real gas fits at all pressures.
:::

::: answer chk:how-sure
1. Repair the first one: its miss changes with the pressure, so look at the part that depends on pressure, the gas. The second has a steady miss, and one constant can be the cause.
2. $\mathrm{e}^{0.70/2.479} = 1.33$, so 33 percent, against 12 at 450 °C. The same energy is divided by a smaller $RT$.
3. Plan 1, low pressure, where $\phi$ has no say. Plan 2 changes the pressure only, and it tests $\phi$. Plan 3, a wide range of temperatures, tells a heat from an entropy, because an entropy moves $\ln K$ equally at all temperatures. Plan 1 has been done: two of the tubes in @fig:sqz-three-values-of-one-heat stood at 1 atmosphere, and their heats lie beside ours. Plan 4 repeats a known point and tells neither.
4. A fit with one free number always finds a best value, and that by itself proves nothing. But this fit could have failed: one shift had to serve 28 points at eight temperatures and four pressures, and with ideal gases it did fail.
:::

## Problems

::: answer exr:sqz-four-changes
It gives off heat, and there are fewer molecules at the end. Hotter: less. Doubled pressure: more. Argon at constant volume: no change. Argon at constant pressure: less.
:::

::: solution exr:sqz-four-changes
Each line falls with the temperature, so $K$ falls, and the reaction gives off heat. At one temperature the share grows with the pressure, so $\Delta\nu$ is negative. Argon at constant volume leaves the partial pressures as they are. At constant pressure it thins the reacting gases, as a lower pressure would, and the share falls. The torn equation was $\ce{2SO2 + O2 <=> 2SO3}$, with X as $\ce{SO2}$. The map was computed from the JANAF tables for two parts of $\ce{SO2}$ to one of $\ce{O2}$ [@janaf1998].
:::

::: answer exr:sqz-k-from-area
$\ln K = -9.93$ and $K = 4.9 \times 10^{-5}$. For the way back $K = 2.0 \times 10^{4}$.
:::

::: solution exr:sqz-k-from-area
@eq:sqz-van-t-hoff-t says that the area is the change of $\ln K$: $13.20 - 23.13 = -9.93$, and $\mathrm{e}^{-9.93} = 4.9 \times 10^{-5}$. The equation of the way back is ours multiplied by −1, so its constant is $1/K = 2.0 \times 10^4$. The area for it is +23.13, since its heat has the other sign.
:::

::: answer exr:sqz-map-to-table
350 °C: 37, 49, 55 percent. 450 °C: 16, 26, 32. 550 °C: 7, 12, 16.
:::

::: solution exr:sqz-map-to-table
The computed values are

| | 100 atm | 200 atm | 300 atm |
| ------ | ------ | ------ | ------ |
| 350 °C | 37.0 | 48.8 | 55.4 |
| 450 °C | 16.2 | 25.5 | 32.0 |
| 550 °C | 6.8 | 12.1 | 16.4 |

Your readings should be within one or two units of them. In the new picture all three lines fall. They lie far apart in the cold and close together in the hot. A works that can change only the temperature looks along one line, and in the new picture that is one line and not a jump between several. @fig:sqz-check-read-the-map has this form.
:::

::: answer exr:sqz-two-argon
$\xi = 0.207$ mol. The share is 7.4 percent of the whole gas and 11.6 percent of the gas without argon. The second one belongs to a mixture without argon at 64 atmospheres.
:::

::: solution exr:sqz-two-argon
There are $6 - 2\xi$ moles in all:
$$ \frac{(2\xi)^2(6-2\xi)^2}{(1-\xi)(3-3\xi)^3}\,\frac{1}{\qty{101.325}{}^2} = \qty{4.90}{} \times 10^{-5}. $$
With $\xi = 0.20$ the left side is $4.4 \times 10^{-5}$ and with 0.21 it is $5.1 \times 10^{-5}$. The value 0.207 fits. There are 0.415 mol of ammonia in 5.585 mol of gas, 7.4 percent. Without argon it is 0.415 in 3.585 mol, 11.6 percent. The reacting gases have $3.585/5.585 = 64$ percent of the pressure, 64 atmospheres. For them the argon does not exist, so they stand as a mixture at 64 atmospheres would.
:::

::: answer exr:sqz-half-equation
$K = 7.00 \times 10^{-3}$.
:::

::: solution exr:sqz-half-equation
All $\nu_\mathrm{B}$ are half as large. $\Delta G^\circ$ and $\Delta H^\circ$ are sums with the $\nu_\mathrm{B}$ as factors, so both are halved. $\ln K = -\Delta G^\circ/RT$ is halved, and the slope $-\Delta H^\circ/R$ too. $K$ is the root: $\sqrt{4.90 \times 10^{-5}} = 7.00 \times 10^{-3}$. The quotient of their equation is the root of ours. If $Q_\mathrm{r} = K$ holds for one of them, it holds for the other, and so the mixture is the same.
:::

::: answer exr:sqz-most-from-hydrogen
$n_0 = h$, one part to one part.
:::

::: solution exr:sqz-most-from-hydrogen
Start with $n_0$ moles of $\ce{N2}$ and $h$ of $\ce{H2}$. At balance there are $n_0 - \xi$ moles of nitrogen, and $n_0 + h - 2\xi$ in all. Nitrogen is half of the gas if
$$ n_0 - \xi = \tfrac12(n_0 + h - 2\xi). $$
The $\xi$ drops out on both sides, and $n_0 = h$ remains. Nothing was said about $K$ or $p$. With less nitrogen than that, one more drop of it still helps. With more, it harms. So the maximum is there, at three moles of nitrogen in @fig:sqz-add-nitrogen-and-lose.
:::

::: answer exr:sqz-heat-from-yields
$1.60 \times 10^{-4}$ and $1.40 \times 10^{-5}$, so about −106 kJ/mol. With 1.22 percent it is −104 kJ/mol.
:::

::: solution exr:sqz-heat-from-yields
@eq:sqz-one-equation: $q = 0.0385/0.9615^2 = 0.04164$ and $0.0120/0.9880^2 = 0.01229$. Divide by $0.3248 \times 10.1325 = 3.291$ and square: $K = 1.60 \times 10^{-4}$ and $1.40 \times 10^{-5}$. The ratio is 11.5 and its logarithm 2.44. The step in $1/T$ is $1/673.15 - 1/773.15 = \qty{1.921e-4}{K^{-1}}$. So $\Delta H^\circ = -8.314 \times 2.44/(1.921 \times 10^{-4}) = \qty{-105.6}{kJ/mol}$. This is the mean heat between 400 and 500 °C, and the table has −105.7 at 450 °C.

The agreement is partly luck. With 1.22 the second constant grows by 3.4 percent, the logarithm falls by 0.033, and the heat becomes −104.2. The last digit of one reading is worth 1.4 kJ/mol.
:::

::: answer exr:sqz-tonnes-in-a-pass
About 3800 tonnes a day. A molecule of hydrogen goes through the catalyst nearly four times.
:::

::: solution exr:sqz-tonnes-in-a-pass
The mean mass of the rest is $(28.0 + 3 \times 2.016)/4 = \qty{8.51}{g/mol}$, and ammonia has 17.03. In 100 moles there are $15 \times 17.03 = \qty{255}{g}$ of ammonia and $85 \times 8.51 = \qty{724}{g}$ of the rest. So ammonia is 26 percent of the *mass*, and $1000/0.261 = 3830$ tonnes pass each day. In each pass 26 percent of the gas becomes ammonia. A molecule needs $1/0.261 = 3.8$ passes on average. If you took 15 percent for the mass too, you found 6700 tonnes. Mole percent and mass percent differ most where a heavy molecule is made from light ones.
:::

::: answer exr:sqz-wrong-table
The sign in the exponent is wrong. The right numbers are about 320, 0.61 and 0.010.
:::

::: solution exr:sqz-wrong-table
The reaction gives off heat, so $K$ must *fall* when it gets hotter. In the table it grows. The step is $\ln(K_2/K_1) = -(\Delta H^\circ/R)(1/T_2 - 1/T_1)$. Two minus signs and a bracket that is negative make three signs, and one got lost. With $11\,041\,\unit{K}$ for $-\Delta H^\circ/R$ and $\ln K = 13.20$ at 25 °C: at 100 °C $13.20 - 7.44 = 5.76$ and $K = 320$. At 200 °C $13.20 - 13.70 = -0.49$ and $K = 0.61$. At 300 °C $13.20 - 17.77 = -4.57$ and $K = 0.010$.

They are still too large, because the heat is not constant. With the heat of each temperature $K$ at 300 °C is 0.0045. Any table of this kind deserves one look before you use it: does it move in the direction of the heat?
:::

::: answer exr:sqz-loop
3 percent of the fresh gas, and 2.7 percent of the hydrogen.
:::

::: solution exr:sqz-loop
What comes in must go out, or it collects. For 100 mol of fresh gas 0.30 mol of argon come in. The gas at the exit has 10 percent of argon, so 3.0 mol must leave. They take 2.7 mol of nitrogen and hydrogen along, and that is 2.7 percent of what came in (99.7 mol). So 2.7 percent of the hydrogen is lost.

With 20 percent of argon only 1.5 mol leave, and 1.2 percent of the hydrogen. But now argon fills a fifth of the loop. The reacting gases have 80 percent of the pressure in the place of 90, and the ammonia in each pass falls. To get it back, he needs more pressure or more rounds.
:::

::: answer exr:sqz-ammonia-at-300
32.0 percent for ideal gases, 35.4 percent for real ones.
:::

::: hint exr:sqz-ammonia-at-300
Compute $q$ for ideal gases first. The $\phi$ change it by one factor, $1/\sqrt{K_\phi}$, and hydrogen counts three times in $K_\phi$.
:::

::: solution exr:sqz-ammonia-at-300
Ideal: $q = 0.3248 \times 303.98 \times 7.00 \times 10^{-3} = 0.691$, and @eq:sqz-root gives 0.320. Real:
$$ K_\phi = \frac{\qty{0.971}{}^2}{\qty{1.126}{} \times \qty{1.082}{}^3} = \qty{0.661}{}, \qquad q = \frac{\qty{0.691}{}}{\sqrt{\qty{0.661}{}}} = \qty{0.850}{}, \qquad y = \frac{\qty{2.700}{} - \sqrt{\qty{4.400}{}}}{\qty{1.700}{}} = \qty{0.354}{}. $$
Without the given numbers you go round, as in @ex:sqz-real: start with 32.0 percent, compute $\phi$, find 35.3, compute $\phi$ again, find 35.4. If the third round had still moved the answer, you would go on. We have no measured value at this pressure to compare.
:::

::: answer exr:sqz-constant-dcp
$3.9 \times 10^{-5}$ and $5.9 \times 10^{-5}$.
:::

::: hint exr:sqz-constant-dcp
Write $\Delta H^\circ(T) = \Delta H^\circ_1 + \Delta C_p\,(T - T_1)$, put it into @eq:sqz-van-t-hoff-t, and split the integral into terms with $1/T^2$ and with $1/T$.
:::

::: solution exr:sqz-constant-dcp
$$ \ln\frac{K_2}{K_1} = \int_{T_1}^{T_2}\frac{\Delta H^\circ_1 - \Delta C_p T_1}{RT^2}\,\mathrm{d}T + \int_{T_1}^{T_2}\frac{\Delta C_p}{RT}\,\mathrm{d}T = -\frac{\Delta H^\circ_1 - \Delta C_p T_1}{R}\left(\frac1{T_2}-\frac1{T_1}\right) + \frac{\Delta C_p}{R}\ln\frac{T_2}{T_1}. $$
The part with $\Delta C_p T_1$ is $(\Delta C_p/R)(T_1/T_2 - 1)$, and the formula is there. For our temperatures the bracket is $0.8860 + 0.4123 - 1 = 0.2983$. With −44.3 the second term is −1.59, so $\ln K = 13.20 - 21.76 - 1.59 = -10.15$ and $K = 3.9 \times 10^{-5}$. With −32.8 it is −1.18, and $K = 5.9 \times 10^{-5}$.

Both are far better than the constant heat with $1.92 \times 10^{-4}$, and they lie on both sides of $4.90 \times 10^{-5}$. The mean over the way does not hit, because what happens at the cold end of the way acts on the heat at all later temperatures. An early $\Delta C_p$ counts more.
:::

::: answer exr:sqz-two-paths
Path 1: $1.80 \times 10^{-4}$. Path 2: $1.80 \times 10^{-4}$ without $\phi$ and $1.54 \times 10^{-4}$ with them. The shift is +0.43 kJ/mol.
:::

::: hint exr:sqz-two-paths
Solve @eq:sqz-one-equation for $K$: $K = K_\phi\,\bigl(q/(0.3248\,p/p^\circ)\bigr)^2$.
:::

::: solution exr:sqz-two-paths
*Path 1.* $\Delta G^\circ = -104.62 + 673.15 \times 0.2271 = \qty{48.25}{kJ/mol}$, and with $RT = \qty{5.597}{kJ/mol}$ $\ln K = -8.62$, $K = 1.80 \times 10^{-4}$.

*Path 2.* $q = 0.2491/0.7509^2 = 0.4418$, and $0.4418/(0.3248 \times 101.325) = 0.013425$. The square is $1.80 \times 10^{-4}$. With $K_\phi = 0.980^2/(1.038 \times 1.027^3) = 0.854$ it becomes $1.54 \times 10^{-4}$.

Without $\phi$ the two paths agree to three digits, and it is worth nothing. At 10 atmospheres and the same temperature the measured 3.85 percent give $1.60 \times 10^{-4}$, where the gas is nearly ideal. A constant cannot be 1.60 at one pressure and 1.80 at another. With $\phi$ the two are 1.58 and 1.54, and now they belong together. So we believe the difference between the paths. In energy it is $\tfrac12 \times 5.597 \times \ln(1.80/1.54) = \qty{0.44}{kJ/mol}$ for one mole of ammonia, or 0.43 with more digits. The heat of formation would be about −45.5 kJ/mol. The other 27 points say −45.55 with it.
:::

::: answer exr:sqz-line-to-map
$\Delta H^\circ = \qty{+58}{kJ/mol}$. At 294, 333 and 385 K $\alpha$ is 0.12, 0.45 and 0.90 at 1 bar, and 0.04, 0.16 and 0.54 at 10 bar.
:::

::: hint exr:sqz-line-to-map
From one mole of A, $1-\alpha$ of A and $2\alpha$ of B are there, and $1+\alpha$ in all. Write the quotient with $p_\mathrm{B} = x_\mathrm{B}\,p$.
:::

::: solution exr:sqz-line-to-map
*The heat.* The line goes from +2.8 at 2.6 to −2.8 at 3.4. The slope is $-5.6/(0.8 \times 10^{-3}) = \qty{-7000}{K}$, so $\Delta H^\circ = +8.314 \times 7000 = \qty{58}{kJ/mol}$. The reaction takes up heat.

*The share.* The partial pressures are $2\alpha p/(1+\alpha)$ for B and $(1-\alpha)p/(1+\alpha)$ for A. So
$$ K = \frac{4\alpha^2}{(1+\alpha)(1-\alpha)}\,\frac{p}{p^\circ} = \frac{4\alpha^2}{1-\alpha^2}\,\frac{p}{p^\circ}, $$
and solving for $\alpha^2$ gives the formula.

| $1000/T$ | $T$ in K | $\ln K$ | $K$ | $\alpha$ at 1 bar | $\alpha$ at 10 bar |
| ------ | ------ | ------ | ------ | ------ | ------ |
| 3.4 | 294 | −2.8 | 0.061 | 0.12 | 0.04 |
| 3.0 | 333 | 0 | 1.0 | 0.45 | 0.16 |
| 2.6 | 385 | +2.8 | 16.4 | 0.90 | 0.54 |

The sketch has an S-shaped line for each pressure, and higher pressure moves it to the hot side. The straight line hides that $\alpha$ depends on the pressure at all, and it hides the two ends, where $\alpha$ cannot go below 0 or above 1. The sketch hides the heat: you cannot read 58 kJ/mol from an S.
:::

::: answer exr:sqz-a-thousandth
0.38 kJ/mol, 14 percent in $K$, and 0.8 percentage points. For 0.1 points the heat of burning must be good to about 0.05 kJ/mol, one part in 7700.
:::

::: hint exr:sqz-a-thousandth
The heat of formation is the difference of the heat of the water that forms and the heat of burning. So the whole error goes over. The equation of the reaction makes *two* molecules.
:::

::: solution exr:sqz-a-thousandth
One thousandth of 382.8 is 0.38 kJ/mol. The water has its own small error, which we leave out, so $\Delta_\mathrm{f}H^\circ$ is wrong by 0.38: a thousandth of the large heat is 0.8 percent of the small one. For the reaction it is 0.77 kJ/mol, and $K$ is wrong by $\mathrm{e}^{0.77/6.013} = 1.14$. The factor in $q$ is the root, 1.066. Seven tenths of 6.6 percent of 16.9 are 0.8 points. The full equation gives 16.1 and 17.6.

For 0.1 points you may have an error of $0.38 \times 0.1/0.78 = \qty{0.05}{kJ/mol}$ in the heat of formation. In the heat of burning this is one part in 7700. The CODATA value is good to 0.35.
:::

::: answer exr:sqz-more-at-the-end
0.41 and 0.64. It goes to 1. Yes, a lower pressure does the same.
:::

::: hint exr:sqz-more-at-the-end
Count the moles: $1-\alpha$, $\alpha$, $\alpha$ and $m$. Then multiply out and solve a quadratic equation.
:::

::: solution exr:sqz-more-at-the-end
There are $1 + \alpha + m$ moles. Each partial pressure is $p$ times the amount over this total, and the quotient is
$$ \frac{\alpha\cdot\alpha}{1-\alpha}\,\frac{1}{1+\alpha+m}\,\frac{p}{p^\circ}. $$
For $m = 0$ and 1 bar $\alpha^2/(1-\alpha^2) = 0.20$, so $\alpha = \sqrt{0.2/1.2} = 0.408$. For $m = 4$ we get $1.2\alpha^2 + 0.8\alpha - 1 = 0$ and
$$ \alpha = \frac{-\qty{0.8}{} + \sqrt{\qty{0.64}{} + \qty{4.8}{}}}{\qty{2.4}{}} = \qty{0.639}{}. $$
For large $m$ the left side can stay at $K$ only if $1-\alpha$ becomes small, so $\alpha$ goes to 1. Here the inert gas *helps*, because there are more molecules at the end. With $m = 4$ the reacting gases have only 1.64 of 5.64 parts of the pressure, 0.29 bar. A pump that holds pure gas at 0.29 bar gives the same $\alpha$. The inert gas lets you do it without a vacuum, and air cannot leak in. The price is that you must separate it afterwards.
:::
