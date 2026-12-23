---
title: Solutions
---

## Answers to the checks

::: answer chk:fug-map
1. A is the gas that pressing makes liquid: it lies to the right of the dome and below the upper line. You see a border in B, under the dome.
2. $(0.293 - 0.12)/(0.293 - 0.0526) = 0.72$.
3. The same as before. As long as liquid and gas are both there, the pressure depends only on the temperature.
4. "What do you see that makes you call it a gas?" At 100 bar and 35 °C it is as dense as many liquids, and at 1 bar it is thin. No border separates the two. One word for both hides this.
:::

::: answer chk:fug-areas
1. It lies too high: the area below it is the larger one. So $\mu$ of the gas is above that of the liquid. The gas goes over into the liquid until none is left.
2. One. 48 °C is above the critical temperature, so there is no loop.
3. $335/304.1 = 1.10$, so 165 K.
4. Because a squeeze lowers its pressure. A place that is a little denser by chance gets pressed together more, and the substance falls into two parts.
:::

::: answer chk:fug-b
1. A. Some of its molecules are caught in pairs, so the pull wins. In B they are spread evenly.
2. Negative. $B$ grows with the temperature here, so it is lower at 50 °C.
3. By 50 cm³, at 1 bar and at 2 bar. But at 2 bar the volume is half as large, so in percent the error is twice as large.
4. For sure: $B$ is positive. Only a good guess: it gets warmer. The sign behind a valve belongs to $T\,\mathrm{d}B/\mathrm{d}T - B$ and not to $B$. Nitrogen at 400 K has a positive $B$ and still gets colder.
:::

::: answer chk:fug-phi
1. B has $\phi > 1$, and A has $\phi < 1$. C has $\phi < 1$ too. Its line is above zero at the dashed line, but the area before it was below zero for a long way.
2. $\ln\phi = -0.050 \times 10/24.94 = -0.020$, so $\phi = 0.98$.
3. No. $\phi$ counts the way from zero pressure. A gas that comes from below 1 has $\phi < 1$ at this point.
4. 35 bar. The same $\mu$ means the same $f$.
:::

::: answer chk:fug-crowd
1. In the one with few dark molecules. A dark molecule seldom meets another dark one there.
2. Ten: four with two of the same kind, and six with two different ones.
3. $0.971/0.994 = 0.977$. It is 2.3 percent too low.
4. No. The bracket is $2B_{12} - B_{22} = -B_{22}$, so $\phi_1 < 1$. The reason: gas 2 needs more room than an ideal gas, so at the same pressure there is more volume for each mole. Gas 1 is thinner in it than $x_1p/(RT)$ says.
:::

## First steps

::: answer exr:fug-four-points
1. Gas. 2. Both, with 60 percent of the molecules in the liquid. 3. Liquid. 4. A fluid with no name of its own, above the critical point.
:::

::: solution exr:fug-four-points
1. 40 bar is below the flat piece at 48.6 bar, so the point lies to the right of the dome. Draw 12 dots, spread thinly.
2. The volume 0.15 lies between 0.0526 and 0.293. The share of the liquid is $(0.293-0.15)/(0.293-0.0526) = 0.59$. Draw 7 dots close together at the bottom and 5 far apart above, with a border. The liquid fills about one fifth of the tube.
3. At 21.5 °C the flat piece lies at 59 bar. 100 bar is far above it, so the point is to the left of the dome. Draw 12 dots close together, and no gas.
4. 40 °C is above 31 °C. Draw 12 dots spread over the tube, closer than in 1, and no border.
:::

::: answer exr:fug-phi-from-b
1. $\phi = 0.990$, $f = 49.5$ bar. 2. $\phi = 1.060$, $f = 106$ bar. 3. $\phi = 0.949$, $f = 4.75$ bar.
:::

::: solution exr:fug-phi-from-b
With $RT = 24{,}790$ cm³ bar/mol:

1. $-4.74 \times 50/24{,}790 = -0.0096$.
2. $14.53 \times 100/24{,}790 = 0.0586$.
3. $-258.5 \times 5/24{,}790 = -0.0521$.

Ammonia near 10 bar is close to its dome. There meetings of three and more molecules count, and they are not in $B$. Above 10 bar it is a liquid, and a formula that starts at the thin gas knows nothing of that.
:::

::: answer exr:fug-reduced
Ammonia 1.78 and 1.76, nitrogen 5.73 and 5.88. The map gives about 0.90 for ammonia, 5 percent too low.
:::

::: solution exr:fug-reduced
$723.15/405.6 = 1.783$ and $200/113.6 = 1.761$. For nitrogen $723.15/126.2 = 5.73$ and $200/34.0 = 5.88$.

The map holds for $\omega = 0$. Ammonia has $\omega = 0.256$. In @eq:fug-pr-a a larger $\omega$ gives a larger $\kappa$, and above $T_\mathrm{c}$ the pull $a$ then falls faster with the temperature. So hot ammonia pulls less than the map thinks, and its $\phi$ is nearer to 1. With its own $\omega$ the equation gives 0.949, and measured is 0.944. For a first guess the map is good enough, and for a factory it is not.
:::

## Two ideas

::: answer exr:fug-three-eighths
1 and 2 are proofs. 3. $a = 2.30$ L² bar/mol² and $b = 0.0431$ L/mol.
:::

::: solution exr:fug-three-eighths
1. Divide $RT_\mathrm{c} = 8a/(27b)$ by $p_\mathrm{c} = a/(27b^2)$: $RT_\mathrm{c}/p_\mathrm{c} = 8b$. So $b = RT_\mathrm{c}/(8p_\mathrm{c})$. Then $a = 27b^2p_\mathrm{c} = 27R^2T_\mathrm{c}^2/(64p_\mathrm{c})$.
2. Put in $V_\mathrm{m} = 3bv$ and $RT = \dfrac{8a}{27b}\cdot\dfrac{T}{T_\mathrm{c}}$:
$$ p = \frac{8a}{27b}\cdot\frac{T/T_\mathrm{c}}{b(3v-1)} - \frac{a}{9b^2v^2} = \frac{a}{27b^2}\left[\frac{8\,T/T_\mathrm{c}}{3v-1} - \frac{3}{v^2}\right]. $$
The factor in front is $p_\mathrm{c}$.
3. $b = 0.083145 \times 190.6/(8 \times 46.0) = 0.0431$ L/mol, and $a = 27 \times 0.04306^2 \times 46.0 = 2.30$ L² bar/mol².
:::

::: answer exr:fug-steel-bottle
154.6, 121.7 and 125.2 bar. The errors are +21, −5 and −2 percent.
:::

::: solution exr:fug-steel-bottle
$1000/16.04 = 62.3$ mol, so $V_\mathrm{m} = 0.1604$ L/mol.

- Ideal: $24.79/0.1604 = 154.6$ bar, 21 percent too high.
- Van der Waals: $24.79/0.1174 - 2.303/0.02574 = 211.2 - 89.5 = 121.7$ bar, 5 percent too low.
- Peng and Robinson: $V_\mathrm{m}^2 + 2bV_\mathrm{m} - b^2 = 0.03362$, so $24.79/0.1336 - 2.029/0.03362 = 185.5 - 60.3 = 125.2$ bar, 2 percent too low.

Each real equation is the difference of two large numbers. An error of one percent in one of them is already an error of 2 bar in the end.
:::

::: answer exr:fug-b-from-slopes
About −36, −16, −4, +4 and +9 cm³/mol. The Boyle temperature is near 325 K.
:::

::: solution exr:fug-b-from-slopes
1. $B = (pV_\mathrm{m}/(RT) - 1) \times RT/p$. At 20 bar the lines are near 0.957, 0.984, 0.996, 1.002 and 1.006. This gives about −36, −16, −4, +4 and +9 cm³/mol at 200, 250, 300, 350 and 400 K. If you read with an error of 0.001, $B$ is wrong by about 1 cm³/mol.
2. The line crosses zero near 325 K.
3. $b - a/(RT)$ is a straight line against $1/T$. The real gas follows it only roughly: from 200 to 300 K the slope is larger than from 300 to 400 K.
:::

::: answer exr:fug-how-close
3.5 nm at 1 bar and 0.74 nm at 100 bar. The meetings of three molecules are missing.
:::

::: solution exr:fug-how-close
At 1 bar one molecule has $24.79/(6.022 \times 10^{23}) = 4.12 \times 10^{-23}$ L, which is 41 nm³. The edge of this cube is 3.5 nm, or 9 times $\sigma$. At 100 bar it has 0.413 nm³ and an edge of 0.74 nm, only 2 times $\sigma$.

At this distance a molecule that meets one neighbour often has a third one close by. $B$ counts pairs only. The meetings of three, in $C$, are missing, and here they add 0.023.
:::

::: answer exr:fug-one-more-condition
Three unknown numbers, two equations. The third is $\mu_\mathrm{l} = \mu_\mathrm{g}$.
:::

::: solution exr:fug-one-more-condition
1. Three unknown numbers. The equation of state gives two equations: the pressure at $V_\mathrm{l}$ is $p_\mathrm{s}$, and the pressure at $V_\mathrm{g}$ is $p_\mathrm{s}$.
2. $\mu_\mathrm{l} = \mu_\mathrm{g}$. It comes from the second law: matter goes to the lower $\mu$, and only at equal $\mu$ is there no net change. It becomes the rule of the equal areas.
3. The same pressure means that no wall moves. It does not say that no matter goes over. At 0.62 the area above is the larger one, so $\mu$ of the gas is lower, and the liquid boils away.
:::

::: answer exr:fug-two-paths
A: 0.822. B: 0.810. Path B is the better one.
:::

::: solution exr:fug-two-paths
*Path A:* $\ln\phi = -0.1045 \times 50/26.61 = -0.196$, $\phi = 0.822$.

*Path B:* the function is −3.93 at the start, then −4.02, −4.13, −4.26, −4.40 and −4.57, all in $10^{-3}$ for each bar. The five strips of 10 bar have together $-0.2106$, so $\phi = 0.810$.

Path B is the better one. Path A takes the first value for the whole way. But the function goes on falling, because more than pairs meet at 50 bar.
:::

::: answer exr:fug-z-to-phi
2. $\phi$ is 1.043, 1.088, 1.137 and 1.189.
:::

::: solution exr:fug-z-to-phi
1. In $10^{-4}$ for each bar: 4.16 at the start, 4.16, 4.23, 4.29, 4.34, 4.38, 4.43, 4.46 and 4.50 at 400 bar.
2. The strips add up to 0.0418, 0.0846, 0.1285 and 0.1731. So $\phi$ is 1.043, 1.088, 1.137 and 1.189.
3. The graph is nearly a level line, so nitrogen at this temperature is a gas of small hard balls that need a fixed extra room, about 25 to 27 cm³ for each mole.
:::

## Three stars

::: hint exr:fug-five-percent
Make a small table with the shares 0.05, 0.2375 and 0.7125. First compute $\sum_j x_jB_{ij}$ for ammonia, then $B$ of the whole. At the end put zero for the share of ammonia and look at which $B_{ij}$ are left.
:::

::: answer exr:fug-five-percent
$\phi = 0.999$. With no ammonia left it goes to 1.003, so ammonia does not become ideal.
:::

::: solution exr:fug-five-percent
For ammonia $2\sum_j x_jB_{ij} = 2 \times (-0.98 + 2.53 + 5.19) = 13.48$ cm³/mol. The mixture has $B = 13.96$. The bracket is −0.48, so $\ln\phi = -0.0008$ and $\phi = 0.999$. The whole equation gives 1.001.

With no ammonia, $2\sum_j x_jB_{ij} = 2 \times (0.25 \times 10.66 + 0.75 \times 7.28) = 16.25$, and the mixture of nitrogen and hydrogen has $B = 14.67$. The bracket is $+1.58$ cm³/mol, and $\phi = 1.003$. Only pairs of ammonia with the others are left, and pairs of the others with each other. Ammonia does not become ideal. It gets a $\phi$ above 1, because it finds its place in a gas of small balls.
:::

::: hint exr:fug-name-the-gas
The dome has its top where the dots meet. For the second question compute 0.307 and 0.375 of $RT_\mathrm{c}/p_\mathrm{c}$ and see which volume is on the map.
:::

::: answer exr:fug-name-the-gas
1. Ammonia. 2. 0.307, the equation of Peng and Robinson.
:::

::: solution exr:fug-name-the-gas
1. The top lies near 405 K and 114 bar. This is ammonia.
2. The top is at 0.091 L/mol. $113.6 \times 0.091/(0.083145 \times 405.6) = 0.307$. So the equation of Peng and Robinson drew it. Van der Waals would have put the top at 0.111 L/mol. (Real ammonia has 0.073.)
3. The tube has gas in it, and the pressure climbs as you press. At 72 bar and 0.27 L/mol the first drop appears. You go on pressing, the pressure stays, and the liquid grows. At 0.047 L/mol the last bubble is gone. From there each small turn of the screw costs many bar.
:::

::: hint exr:fug-judge-two-equations
Look at the curves and not at the point. Does the curve of van der Waals follow the measured points near 0.10, or does it only cross them?
:::

::: answer exr:fug-judge-two-equations
His numbers are right, and his conclusion is not. At 0.08 L/mol van der Waals is wrong by 37 bar.
:::

::: solution exr:fug-judge-two-equations
1. Yes, all three.
2. In bar:

| $V_\mathrm{m}$, L/mol | measured | van der Waals | error | Peng and Robinson | error |
| --- | --- | --- | --- | --- | --- |
| 0.08 | 111.0 | 147.6 | +36.6 | 118.2 | +7.2 |
| 0.10 | 101.6 | 101.7 | +0.1 | 103.7 | +2.1 |
| 0.12 | 96.1 | 92.3 | −3.8 | 96.6 | +0.5 |
| 0.15 | 89.2 | 86.8 | −2.4 | 88.7 | −0.5 |
| 0.20 | 78.9 | 78.5 | −0.4 | 77.8 | −1.1 |

3. For example: "At 0.10 your curve crosses the measured one, and at a crossing each curve is right. A little to the left it is wrong by 37 bar. Compare the whole range that you need." He has a point too: at 0.20 and above, van der Waals is as good as the younger equation or better. One good point says little when the curve only passes through it. A test needs points that lie on both sides, and best of all points that nobody used to choose the constants.
:::

::: hint exr:fug-lever-in-the-tube
Work at constant pressure is $p$ times the change of the volume. 1 L bar is 0.1 kJ. The gas gives way, so think about who pushes whom. In the last step both signs matter.
:::

::: answer exr:fug-lever-in-the-tube
1. 0.29, 0.52, 0.70, 0.85, 0.93, 0.96. 2. 1.17 kJ go in. 3. 8.1 kJ go out. 4. −6.9 kJ/mol.
:::

::: solution exr:fug-lever-in-the-tube
1. With $(220.3 - v)/181.8$:

| $v$ | 168.2 | 125.5 | 92.7 | 66.3 | 52.0 | 46.3 |
| --- | --- | --- | --- | --- | --- | --- |
| liquid | 0.29 | 0.52 | 0.70 | 0.85 | 0.93 | 0.96 |

2. $48.6 \times (0.293 - 0.0526) = 11.7$ L bar, or 1.17 kJ for one mole. The mercury does this work on the carbon dioxide, so it goes in.
3. $\Delta H = T\,\Delta V\,\mathrm{d}p/\mathrm{d}T = 286.25 \times 0.2404 \times 1.18 = 81.2$ L bar $= 8.1$ kJ/mol for boiling. Here the gas becomes liquid, so 8.1 kJ go out. The flowing water around the tube takes them away. If the water stood still, the tube would get warmer and the flat piece would climb.
4. $\Delta U = -8.1 + 1.2 = -6.9$ kJ/mol. The molecules in the liquid are closer to each other and lower in energy.
:::

::: hint exr:fug-coffee
For the second question compare 100 bar and 60 bar. What happens to something that is dissolved when the fluid gets thin?
:::

::: answer exr:fug-coffee
1. 26 times; an ideal gas 10 times. 2. Lower the pressure to 60 bar. 3 and 4: see the solution.
:::

::: solution exr:fug-coffee
1. $448/17 = 26$ times. An ideal gas would be 10 times as dense.
2. Let the pressure go from 100 to 60 bar. The density falls to less than one third, from 448 to 139 g/L. The thin gas cannot hold the caffeine, and it falls out. Then the gas is pressed again and goes round. No heat for boiling is needed.
3. There is no border in the tank. A liquid can boil when the pressure falls a little, and bubbles then stand between the beans. Above $T_\mathrm{c}$ one fluid fills each gap at all pressures.
4. The tank must hold 100 bar and more, so its walls are thick. And the gas has to be pressed again on each round, which costs work.
:::
