---
title: Push the balance
---

A mixture at rest stays at rest until somebody changes something. You press on the piston, add a substance, or heat the bath. Then $Q_\mathrm{r}$ and $K$ are no longer equal, and the reaction runs until they are. So each question of this section has the same answer in two steps. What does the change do to $Q_\mathrm{r}$, and what does it do to $K$?

## The piston {#sec:far-piston}

In the opening you were asked to predict something. A cylinder holds the brown gas at rest. The piston goes down until the gas has half the room. Does it become darker or paler?

::: example ex:far-piston (Half the room for the brown gas)
At 25 °C and 1 bar the settled gas has $p(\ce{NO2}) = \qty{0.318}{bar}$ and $p(\ce{N2O4}) = \qty{0.682}{bar}$. In half the room both pressures double at once, before any molecule has reacted:
$$ Q_\mathrm{r} = \frac{\qty{0.636}{}^2}{\qty{1.364}{}} = \qty{0.297}{}. $$
The temperature is the same, so $K$ is still 0.148. The quotient is twice as large as that, and the reaction must run to the left. Let $y$ bar of $\ce{N2O4}$ form. It takes $2y$ of $\ce{NO2}$:
$$ \frac{(\qty{0.636}{} - 2y)^2}{\qty{1.364}{} + y} = \qty{0.148}{}. $$
The halving method gives $y = 0.086$. So the gas settles with $p(\ce{NO2}) = \qty{0.463}{bar}$ and $p(\ce{N2O4}) = \qty{1.451}{bar}$.
:::

So both guesses have a part of the truth. The brown gas has less room, and the cylinder goes dark at once. Then it fades a little, because some brown molecules pair up. From the side it ends darker than before, 0.463 against 0.318, and paler than at the first moment. The gauge shows it too. It jumps to 2 bar and creeps back to 1.91. @fig:far-pressure-boxes counts the atoms.

::: figure fig:far-pressure-boxes {fig=p2-05-pressure-boxes width=1}
The same 32 nitrogen atoms three times. At rest, right after the piston came down, and at rest again. One pair more has formed, and there is one molecule less in the box.
:::

Why does the quotient change at all, when both pressures grow by the same factor? Because $\ce{NO2}$ counts twice in it. The square brings a factor 4, the lower line only 2. In a reaction with the same number of gas molecules on both sides, like @eq:far-iodide, the factors cancel, and you can press as hard as you like. In general, squeezing favours the side with fewer gas molecules.

## More of one substance {#sec:far-more-of-one}

Add one of the reactants, and it stands in the lower part of $Q_\mathrm{r}$. The quotient falls below $K$, and more product forms. We saw it with iodine in @sec:far-quadratic. Take a product away, and the upper part gets smaller. The reaction runs on to replace it. If you take it away all the time, a reaction with a small $K$ can go to its end. A lime kiln does this with its chimney (@fig:far-kiln).

::: figure fig:far-kiln {fig=p2-05-kiln width=0.8}
The same hot limestone twice. In the closed oven the gas gets to the pressure $K$, and the splitting comes to rest. The chimney carries the gas away, so rest never comes while any stone is left. A drawing, and nothing in it is computed.
:::

With two ions the same rule looks almost like a trick. In water a few molecules are split:
$$ \ce{H2O(l) <=> H+(aq) + OH-(aq)}, \qquad K = \qty{1.0e-14}{}. $$ {#eq:far-water-ions}
Water itself is not in the quotient, so the product of the two concentrations is fixed at $10^{-14}$. In pure water both are $10^{-7}$ mol/L. Now something else brings in $\ce{H+}$ until there is $10^{-3}$ mol/L of it. Then $\ce{OH-}$ must go down to $10^{-11}$ mol/L. When one partner goes up ten thousand times, the other goes down ten thousand times. @fig:far-water-ions shows it, and Chapter 8 lives on this line.

::: figure fig:far-water-ions {fig=p2-05-water-ions width=0.8}
The two ions of water at 25 °C. Each mixture is a point on the line, because the product of the two concentrations is fixed. Both scales go in factors of ten and are in mol/L.
:::

## Heat changes the constant {#sec:far-heat}

Pressure and amounts change $Q_\mathrm{r}$. Only the temperature changes $K$. We know enough to find out how.

::: derivation der:far-van-t-hoff (The constant at another temperature)
Put $\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ$ into @eq:far-gibbs-constant and divide by $RT$:
$$ \ln K = -\frac{\Delta H^\circ}{R}\,\frac{1}{T} + \frac{\Delta S^\circ}{R}. $$ {#eq:far-line}
Take $\Delta H^\circ$ and $\Delta S^\circ$ as constant, as in @sec:why-turning-point. Then $\ln K$ against $1/T$ is a straight line with the slope $-\Delta H^\circ/R$. Write it down for two temperatures and subtract. The entropy drops out:
$$ \ln\frac{K_2}{K_1} = -\frac{\Delta H^\circ}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right). $$ {#eq:far-van-t-hoff}
:::

::: lean der:far-van-t-hoff
**A computer checked this.** Lean checked @eq:far-van-t-hoff for any two temperatures above zero kelvin. It also checked which way the balance moves: $K$ is larger at the higher temperature exactly when $\Delta H^\circ$ is above zero. It took $\Delta H^\circ$ and $\Delta S^\circ$ as constant. How far this holds for a real reaction, only a measurement can tell.
:::

This is the equation of [van 't Hoff]{.idx}, who built the theory of moving equilibria in the 1880s [@vanthoff1896]. A reaction that takes in heat has a line that falls with $1/T$, so its $K$ grows when it gets warmer. A reaction that gives out heat does the opposite. In short, *warm favours the direction that takes in heat*. Chapter 4 has the reason. The surroundings pay or gain the entropy $\Delta H^\circ/T$, and the same heat counts for less when it is warmer.

::: example ex:far-warm-tube (The tube at 50 °C) {assume="constant-H-S"}
The splitting
$$ \ce{N2O4(g) <=> 2NO2(g)} $$
takes in
$$ \Delta H^\circ = (2 \times \qty{33.18}{} - \qty{9.16}{})\ \unit{kJ/mol} = \qty{57.20}{kJ/mol}. $$
From 25 °C to 50 °C the difference of $1/T$ is $-2.595\times10^{-4}$ per kelvin, so
$$ \ln\frac{K_2}{\qty{0.148}{}} = \frac{\qty{57200}{}}{\qty{8.314}{}} \times \qty{2.595e-4}{} = \qty{1.785}{}, \qquad K_2 = \qty{0.88}{}. $$
:::

That is six times as large, for 25 degrees. And it can be tested. The brothers Natanson measured the density of the gas at 49.7 °C, and their five points gave 0.88 in @fig:far-alpha-against-pressure. The table on which we stand was made from heats and entropies at 25 °C. The two agree, and @fig:far-van-t-hoff-line shows it for more points.

::: figure fig:far-van-t-hoff-line {fig=p2-05-van-t-hoff-line width=1}
$\ln K$ against $1/T$. The lines are computed from the table for 25 °C and from nothing else. The dots are measured densities of the brown gas, by Deville and Troost at 26.7 °C and 111.3 °C [@vanthoff1896, p. 154] and by the Natansons at 49.7 °C. Splitting $\ce{N2O4}$ takes in heat, and its line falls to the right. Making ammonia gives out heat, and its line rises.
:::

You can also use the line the other way round. Take $K$ at two temperatures, and the slope gives you $\Delta H^\circ$ without a calorimeter. The two points of Deville and Troost give 56.5 kJ/mol. The calorimeter value is 57.20.

## The rule of thumb and its limits {#sec:far-rule-limits}

Many books put all of this into one sentence. *If you disturb a mixture at rest, it shifts so that the disturbance gets smaller.* This is the principle of [Le Chatelier]{.idx}. It is short, and it is right for the piston and for the hot bath. But it does not say what "the disturbance" is, and so it can mislead you. Look at @fig:far-lechatelier-fails. The first row is the piston. In the four others somebody adds a gas or a solid.

::: figure fig:far-lechatelier-fails {fig=p2-05-lechatelier-fails width=1}
What a disturbance does to $Q_\mathrm{r}/K$ in five cases. At 1 the mixture stays at rest. Below 1 it runs to the right, above 1 to the left.
:::

- **Argon goes into the bulb of the brown gas, and the volume stays.** The total pressure grows. Does the reaction fight against it? The partial pressures of the two gases are the same as before, so $Q_\mathrm{r}$ is the same. Nothing happens.
- **Argon goes in, and the piston gives way so that the total pressure stays.** Now both gases have more room, and more $\ce{N2O4}$ splits.
- **More limestone goes into the kiln.** Solids are not in the quotient. The pressure of $\ce{CO2}$ stays.
- **Nitrogen goes into a mixture that makes ammonia, at constant pressure.** One expects more ammonia. As long as nitrogen is less than half of the gas, that is right. But take 6 mol of nitrogen, 2 mol of hydrogen and 2 mol of ammonia at rest, and add 1 mol of nitrogen. The gas swells, and this thins the hydrogen, which counts three times. $Q_\mathrm{r}$ goes *up* by 4 percent, so ammonia falls apart and makes still more nitrogen.

The last case always happens when more than half of the gas is nitrogen already. The problems show why. The rule of thumb gives the wrong direction there, and $Q_\mathrm{r}$ and $K$ give the right one. So use the rule for a first guess, and the quotient for the answer.

One thing changes neither $Q_\mathrm{r}$ nor $K$, a [catalyst]{.idx}. It is in no quotient, and it does not change the Gibbs energies of the substances. It makes the way in both directions faster, by the same factor. The mixture gets to the same place, only sooner.

::: check chk:push-the-balance
1. The volume of a bulb with $\ce{H2}$, $\ce{I2}$ and $\ce{HI}$ at rest is halved at constant temperature. What happens to $Q_\mathrm{r}$?
2. For $\ce{CO(g) + H2O(g) <=> CO2(g) + H2(g)}$ $\Delta H^\circ$ is $\qty{-41.2}{kJ/mol}$. Is $K$ larger or smaller at 400 °C than at 25 °C?
3. The bath of the brown tube goes from 25 °C to 0 °C. Compute $K$ with @eq:far-van-t-hoff.
4. Somebody says: a catalyst helps more ammonia to form at the end. What is wrong?
:::
