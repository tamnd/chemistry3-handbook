---
title: The constant from the Gibbs energy
---

Look up the Gibbs energies of formation for the splitting of $\ce{N2O4}$. You get $\Delta G^\circ = \qty{+4.73}{kJ/mol}$. Chapter 4 said that a change with a positive $\Delta G$ does not go by itself. But a tube filled with colourless $\ce{N2O4}$ turns brown by itself, in a blink. Is the table wrong, or the rule? Neither. The small circle has been waiting for this section.

## What more room does to a gas {#sec:far-more-room}

The circle in $\Delta G^\circ$ says that each gas is there at 1 bar. In the fresh tube there is no $\ce{NO2}$ yet. The first molecules that form have the whole tube for themselves, and that is far from 1 bar. So we have to know what room does to the Gibbs energy.

Chapter 4 counted it. When a mole of gas gets twice the volume, each molecule has twice as many places, and the entropy grows by $R\ln 2$. With ten times the room it grows by $R \ln 10$. At constant temperature the pressure falls by the same factor. So a gas at the pressure $p$ has, per mole, the entropy
$$ S = S^\circ - R \ln\frac{p}{\qty{1}{bar}}. $$ {#eq:far-entropy-pressure}
Below 1 bar the logarithm is negative, and $S$ is larger than $S^\circ$. The enthalpy of an ideal gas does not care about the room, because its molecules do not attract each other. With $G = H - TS$ we get
$$ G = G^\circ + RT \ln\frac{p}{\qty{1}{bar}}. $$ {#eq:far-gibbs-pressure}

@fig:far-gibbs-and-room draws this for 25 °C. Each factor of ten in the pressure is one step of the same height, 5.7 kJ/mol. On paper the line has no lower end. The first molecules in an empty tube stand far to the left on it, and so they are far down.

::: figure fig:far-gibbs-and-room {fig=p2-05-gibbs-and-room width=0.8}
The Gibbs energy of one mole of a gas at 25 °C, less its value at 1 bar. The scale of the pressure goes in factors of ten.
:::

In a mixture each gas has the vessel for itself, as if the others were not there. So $p$ is its partial pressure. For a dissolved substance the count is the same: more water means more places, and $p/(\qty{1}{bar})$ becomes $c/(\qty{1}{mol/L})$. A pure solid or liquid has nothing to spread into. A bigger piece has more moles, but each mole of it has the same $G$. So it gets no logarithm.

## The equation of the chapter {#sec:far-equation}

::: derivation der:far-k-gibbs (From the Gibbs energies to the constant)
Take the general reaction $a\,\mathrm{A} + b\,\mathrm{B} \rightleftharpoons c\,\mathrm{C} + d\,\mathrm{D}$ of gases in a large mixture, and let one mole of it happen. The mixture is so large that its pressures stay as they are. The change of $G$ is that of the products minus that of the reactants, and each substance brings its term $RT\ln p$, with $p$ in bar:
$$ \Delta G = \Delta G^\circ + RT\,(c\ln p_\mathrm{C} + d\ln p_\mathrm{D} - a \ln p_\mathrm{A} - b \ln p_\mathrm{B}). $$
A factor before a logarithm is a power inside it, and a sum of logarithms is the logarithm of a product. The bracket is
$$ \ln \frac{p_\mathrm{C}^c\,p_\mathrm{D}^d}{p_\mathrm{A}^a\,p_\mathrm{B}^b} = \ln Q_\mathrm{r}. $$
So for each mixture
$$ \Delta G = \Delta G^\circ + RT \ln Q_\mathrm{r}. $$ {#eq:far-gibbs-quotient}
While $\Delta G$ is negative, the reaction goes on to the right. When it is positive, it goes to the left. At the end neither way is downhill, so $\Delta G = 0$, and there $Q_\mathrm{r}$ is $K$:
$$ \Delta G^\circ = -RT \ln K, \qquad K = \mathrm{e}^{-\Delta G^\circ/RT}. $$ {#eq:far-gibbs-constant}
:::

::: lean der:far-k-gibbs
**A computer checked this.** Lean checked @eq:far-gibbs-quotient for any number of substances. It also checked the last step in both directions: $\Delta G$ is zero exactly when $Q_\mathrm{r} = K$, below zero exactly when $Q_\mathrm{r}$ is smaller, and above zero exactly when it is larger. That each substance brings the term $RT\ln p$ went in as it is. An ideal gas does this, and a real one does it nearly.
:::

@fig:far-downhill-line is the line @eq:far-gibbs-quotient for the brown gas. Find $K$ on it: it is the place where the line goes through zero.

::: figure fig:far-downhill-line {fig=p2-05-downhill-line width=0.8}
The change of the Gibbs energy for the splitting of $\ce{N2O4}$ at 25 °C, for each quotient. The two coloured dots are the mixtures of @ex:far-which-way. At a quotient of 1 the value is $\Delta G^\circ$.
:::

The equation answers two old questions. @sec:far-power took the odd form of $Q_\mathrm{r}$, with its product and its powers, from experiments. Now you see where it comes from. Each molecule counts its places, logarithms add up, and the coefficients become powers. And @sec:why-gibbs-limits asked what the small circle hides. It hides the term $RT\ln Q_\mathrm{r}$, which is zero only if all substances are at 1 bar or 1 mol/L.

::: example ex:far-n2o4 (The brown gas from a table)
For the reaction
$$ \ce{N2O4(g) <=> 2NO2(g)} $$
the Gibbs energies of formation in [@wagman1968] give
<!-- chb:allow N006 from the Gibbs energies of the table; its enthalpies and entropies give a value 0.05 kJ/mol away -->
$$ \Delta G^\circ = (2 \times \qty{51.31}{} - \qty{97.89}{})\ \unit{kJ/mol} = \qty{4.73}{kJ/mol}. $$
At 25 °C $RT = \qty{8.314}{J/(mol K)} \times \qty{298.15}{K} = \qty{2.479}{kJ/mol}$, so
<!-- chb:allow N006 from the Gibbs energies of the table; its enthalpies and entropies give a value 0.05 kJ/mol away -->
$$ \ln K = -\frac{\qty{4.73}{}}{\qty{2.479}{}} = \qty{-1.908}{}, \qquad K = \mathrm{e}^{\qty{-1.908}{}} = \qty{0.148}{}. $$
This is the number that we have used all the time. With @eq:far-alpha it gives $\alpha = 0.19$ at 1 bar: 3 of 16 pairs are split, and 13 are whole.
:::

In Chapter 4 the same table gave 4.78 kJ/mol, from $\Delta H^\circ - T\,\Delta S^\circ$. The two do not agree in the last digits, because each printed value of the table is rounded. With 4.78 the constant would be 0.146. So do not trust the third digit of a $K$ from a table.

But the first two digits are there, and nobody had to look into the tube to find out how brown it gets. The table comes from heats and heat capacities, and from other reactions.

The riddle is solved too. At the start $Q_\mathrm{r}$ is almost zero, its logarithm is a large negative number, and $\Delta G$ is negative in spite of the $+4.73$. The gas must split a little. A positive $\Delta G^\circ$ means that $K$ is less than 1. It does not mean that nothing happens.

::: example ex:far-hi (The same with hydrogen iodide)
Now a reaction with a negative value:
$$ \ce{H2(g) + I2(g) <=> 2HI(g)}. $$
The table has 1.70 kJ/mol for $\ce{HI}$ and 19.33 kJ/mol for $\ce{I2(g)}$, and hydrogen has zero. So
<!-- chb:allow N006 from the Gibbs energies of the table; its enthalpies and entropies give a value 0.05 kJ/mol away -->
$$ \Delta G^\circ = (2 \times \qty{1.70}{} - \qty{19.33}{})\ \unit{kJ/mol} = \qty{-15.93}{kJ/mol}, $$
<!-- chb:allow N006 from the Gibbs energies of the table; its enthalpies and entropies give a value 0.05 kJ/mol away -->
$$ K = \mathrm{e}^{\qty{15.93}{}/\qty{2.479}{}} = 618. $$
From one mole of each the way of @sec:far-one-unknown leads to $x = 0.926$, which is 1.85 mol of $\ce{HI}$. At 700 K the end was 1.58 mol. So $K$ changes with the temperature, and @sec:far-heat finds out how. At 25 °C the result is one on paper, because the reaction is far too slow there. Months are needed even at 265 °C [@nernst1904, p. 435].
:::

@fig:far-k-against-gibbs is worth a minute, because the scale of $K$ goes by factors of ten. Some kilojoules decide between a reaction that goes halfway and one that goes to the end. A weak attraction between two molecules can be as large as that. It is also a warning: an error of 1 kJ/mol in the table changes $K$ by the factor $\mathrm{e}^{1/2.479} = 1.5$.

::: figure fig:far-k-against-gibbs {fig=p2-05-k-against-gibbs width=0.8}
@eq:far-gibbs-constant as a line. At 25 °C each 5.7 kJ/mol more makes $K$ ten times smaller. The dots are reactions of this chapter.
:::

In @fig:far-k-scale the range is absurd, more than 140 powers of ten. This is why some reactions look like one-way streets. For $\ce{2H2 + O2 <=> 2H2O}$ $K$ is about $10^{83}$. There is a backward reaction, but you would find no molecule of hydrogen left over. And for the making of ozone from oxygen $K$ is about $10^{-57}$, so ozone in the air needs another source of energy, which is sunlight.

::: figure fig:far-k-scale {fig=p2-05-k-scale width=1}
Constants at 25 °C on a scale with powers of ten, all from the table [@wagman1968] but the ester, which is measured. Most reactions sit far out on one of the two sides.
:::

::: example ex:far-shift (The oxygen of the water changes hands)
In a chemical works, carbon monoxide and steam make hydrogen:
$$ \ce{CO(g) + H2O(g) <=> CO2(g) + H2(g)}. $$
From the table,
$$ \Delta G^\circ = (\qty{-394.36}{} + \qty{137.17}{} + \qty{228.57}{})\ \unit{kJ/mol} = \qty{-28.62}{kJ/mol}, $$
$$ K = \mathrm{e}^{\qty{28.62}{}/\qty{2.479}{}} = \qty{1.0e5}{}. $$
If the two gases come in equal amounts, the ratio of $\ce{CO2}$ to $\ce{CO}$ at the end is $\sqrt{K} = 320$, so 0.3 percent of the poisonous $\ce{CO}$ is left. This is for 25 °C. The works need a hot catalyst, and there $K$ is smaller.
:::

## A wet towel {#sec:far-towel}

@eq:far-gibbs-quotient also works for changes that never reach their end. A wet towel hangs in a room at 25 °C. For
$$ \ce{H2O(l) <=> H2O(g)} $$
the table gives $\Delta G^\circ = \qty{8.56}{kJ/mol}$, and $K = 0.032$. So water and vapour are at rest with each other at 0.032 bar, and the measured value is 3.17 kPa [@iapws1992]. When the weather report says 50 percent humidity, the air has half of that, 0.016 bar. Then
$$ \Delta G = \qty{8.56}{kJ/mol} + \qty{2.479}{kJ/mol} \times \ln \qty{0.016}{} = \qty{-1.7}{kJ/mol}. $$
Negative, so the towel dries. At 100 percent $\Delta G$ is zero, and it stays wet for ever. Above 100 percent the sign turns, and there is dew on the grass. @fig:far-wet-towel has the whole range of the weather.

::: figure fig:far-wet-towel {fig=p2-05-wet-towel width=0.8}
The change of the Gibbs energy when one mole of water goes from the towel into the air at 25 °C. The drier the air, the further it is downhill.
:::

## The valley {#sec:far-valley}

Now follow $G$ on the whole way, on paper. One mole of $\ce{N2O4}$ is under a piston at 25 °C and 1 bar, and it splits step by step. @fig:far-gibbs-valley shows the Gibbs energy of all that is under the piston.

::: figure fig:far-gibbs-valley {fig=p2-05-gibbs-valley width=1 interactive=gibbs-valley}
The Gibbs energy under a piston at 25 °C and 1 bar, from one mole of $\ce{N2O4}$ to two moles of $\ce{NO2}$. The straight line is for gases that are kept apart, each at 1 bar. The curve is for the mixture. It has its lowest point at $\alpha = 0.19$.
:::

If the two gases were kept in separate boxes, each at 1 bar, $G$ would follow the straight line. It climbs by 4.73 kJ/mol, and the best place would be the start. But the gases mix, and in a mixture each has more room. That lowers $G$, and it lowers it most steeply at the two edges, where the first few molecules of a new kind appear among many others. So the curve leaves both edges downward, and the lowest point lies between them. A reaction in a gas or a solution never goes all the way, and it never does nothing. It rolls to the bottom of the valley and stops there, from whichever side it comes.

How near is the bottom to an edge? In @fig:far-valley-three-reactions it lies near the left, in the middle, and so close to the right edge that no drawing can show the gap.

::: figure fig:far-valley-three-reactions {fig=p2-05-valley-three-reactions width=1}
Three valleys at 25 °C. The gases are at 1 bar. Zero is the start before the substances are mixed, so the second and the third curve begin below it. The third reaction leaves about one $\ce{NO}$ in ten thousand, so its lowest point seems to lie on the edge.
:::

Limestone in a kiln is different, and now you can say why. Calcium carbonate and lime are two solids. They do not mix, so they gain no room from each other. The one gas has a fixed $K = p(\ce{CO2})$. If the pressure is held below $K$, the stone falls apart to the last crumb. If it is held above, none of it does.

::: check chk:k-from-gibbs
1. $\Delta G^\circ$ of a reaction is zero. What is $K$? Does that mean that nothing happens?
2. For $\ce{2NO(g) + O2(g) <=> 2NO2(g)}$ $\Delta G^\circ = \qty{-70.52}{kJ/mol}$. Find $K$ at 25 °C.
3. In a mixture of the brown gas both partial pressures are 0.5 bar. Compute $\Delta G$ at 25 °C. Which way does it go?
4. Why does the curve of @fig:far-gibbs-valley start with a steep way down?
:::
