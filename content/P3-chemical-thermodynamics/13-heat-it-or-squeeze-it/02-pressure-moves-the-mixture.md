---
title: Pressure moves the mixture
---

Take a mixture in balance and press the piston down until the pressure is double. Many of us learned what comes now: "the constant changes" or "the system defends itself". Neither is what happens. Let us look at the numbers first.

## The constant does not feel the gauge {#sec:sqz-k-stays}

@fig:sqz-k-stays has the ammonia reaction at 450 °C under three pressures. The mixtures are far apart. The last column is the same in all rows.

::: figure fig:sqz-k-stays {fig=p3-13-k-stays width=1}
One temperature, three pressures. The shares of the three gases change strongly, and the quotient of their partial pressures does not. Ideal gases, one part of nitrogen to three parts of hydrogen.
:::

You could have known it before the first sum. $K$ comes from $\Delta G^\circ$, and $\Delta G^\circ$ compares gases in their standard states, each at 1 bar. The pressure in your vessel does not stand in it. There is a pressure in the symbol ° and it is always the same one.

So what moves the mixture? The other side of the comparison, $Q_\mathrm{r}$.

## Squeeze it {#sec:sqz-squeeze}

::: derivation der:sqz-pressure (What the pressure does to the quotient) {lean="none: a product of powers, no new idea for a machine"}
*Line 1.* In a mixture of ideal gases $p_\mathrm{B} = x_\mathrm{B}\,p$. Put this into the quotient:
$$ Q_\mathrm{r} = \prod_\mathrm{B}\left(\frac{x_\mathrm{B}\,p}{p^\circ}\right)^{\nu_\mathrm{B}} = Q_x\left(\frac{p}{p^\circ}\right)^{\Delta\nu}, \qquad Q_x = \prod_\mathrm{B} x_\mathrm{B}^{\nu_\mathrm{B}}, \quad \Delta\nu = \sum_\mathrm{B}\nu_\mathrm{B}. $$ {#eq:sqz-pressure}

*Line 2.* Press the gas together so fast that no molecule reacts, and keep the temperature. The mole fractions stay, and so does $Q_x$. If the pressure grows by the factor $f$, the quotient grows by $f^{\Delta\nu}$.

*Line 3.* Before, the slope $\Delta G = RT\ln(Q_\mathrm{r}/K)$ was zero. Now it is
$$ \Delta G = \Delta\nu\,RT\ln f. $$ {#eq:sqz-slope-after}
For $f > 1$ this has the sign of $\Delta\nu$. The reaction goes to the side with fewer gas molecules, until $Q_\mathrm{r}$ is $K$ again.
:::

For ammonia $\Delta\nu = 2 - 1 - 3 = -2$. Double the pressure, and $Q_\mathrm{r}$ is a quarter of $K$. The slope is $-2 \times 6.013 \times \ln 2 = \qty{-8.34}{kJ/mol}$, so ammonia forms. From 100 to 200 atmospheres its share goes from 16.2 to 25.5 percent, and then $Q_\mathrm{r}$ is back at $4.90 \times 10^{-5}$.

All the chemistry is in one small number, $\Delta\nu$. You get it by counting molecules, as in @fig:sqz-count-molecules. In the water-gas reaction two molecules become two, $\Delta\nu = 0$, and the pressure drops out of @eq:sqz-pressure. A thousand atmospheres of ideal gas would not move that mixture at all.

::: figure fig:sqz-count-molecules {fig=p3-13-count-molecules width=1}
Count before you compute. On the left four molecules become two, and pressure moves the mixture. On the right two become two, and it does not.
:::

Do not count solids and liquids. When limestone breaks up, $\ce{CaCO3(s) <=> CaO(s) + CO2(g)}$, only one gas molecule is new, and $\Delta\nu = 1$. The two solids have their own small answer to pressure. Chapter 6 told you when to look at it again: at hundreds of atmospheres, and in this chapter all substances are gases.

You can now see a whole map with one finger. In @fig:sqz-press-ammonia choose a pressure and a temperature and read the share of ammonia. How we compute these curves is the subject of @sec:sqz-one-equation.

::: figure fig:sqz-press-ammonia {fig=p3-13-press-ammonia width=1 interactive=press-ammonia}
Ammonia at balance for each pressure up to 300 atmospheres, here for 450 °C. Heating takes ammonia away at each pressure, squeezing brings some of it back.
:::

## Argon, two ways {#sec:sqz-argon}

Now the question from the start of the chapter. Argon goes into the vessel, and the gauge rises from 100 to 129 atmospheres. Pressure helps ammonia, as we have seen. Does argon help?

::: derivation der:sqz-inert-gas (A gas that does not react) {lean="none: the same product as before with one more amount in the total"}
*Line 1.* The quotient has the partial pressures of the gases *in the equation*. Argon is not in it.

*Line 2, constant volume.* For ideal gases $p_\mathrm{B} = n_\mathrm{B}RT/V$. Argon changes neither $n_\mathrm{B}$ nor $V$ nor $T$. So each $p_\mathrm{B}$ stays, $Q_\mathrm{r}$ stays, the slope is still zero, and *nothing happens*.

*Line 3, constant pressure.* Now $p_\mathrm{B} = p\,n_\mathrm{B}/(n + n_\mathrm{Ar})$, where $n$ counts the reacting gases. All their partial pressures fall by the same factor $g = n/(n + n_\mathrm{Ar})$, so the quotient becomes
$$ Q_\mathrm{r} = K\,g^{\Delta\nu}. $$ {#eq:sqz-inert}
This is @eq:sqz-pressure with $g$ in the place of $f$. For the reaction it is the same as if somebody had *lowered* the pressure.
:::

So the answer to the question of the opening is C, it stays. The gauge went up, because it counts all molecules that hit its wall. The nitrogen, the hydrogen and the ammonia are exactly as crowded as before. What the reaction feels is the crowd of its own partners. In @fig:sqz-argon-two-ways you can press argon in on both ways.

::: example ex:sqz-inert-gas (One mole of argon, twice)
The system is one mole of $\ce{N2}$ and three moles of $\ce{H2}$, in balance at 450 °C and 100 atmospheres (101.325 bar), ideal gases with $K = 4.90 \times 10^{-5}$. The extent is 0.279 mol: 0.721 mol of $\ce{N2}$, 2.164 of $\ce{H2}$ and 0.557 of $\ce{NH3}$. One mole of argon comes in. What happens at constant volume, and what at constant pressure?

*Constant volume.* The vessel has 2.043 L. The pressure of the argon is $1 \times 0.083145 \times 723.15/2.043 = \qty{29.4}{bar}$, or 29 atm. The gauge shows 129 atm. The amounts stay.

*Constant pressure.* We look for the extent $\xi$ that makes the quotient equal to $K$, with $5 - 2\xi$ moles in all:
$$ \frac{(2\xi)^2\,(5-2\xi)^2}{(1-\xi)\,(3-3\xi)^3}\left(\frac{1}{\qty{101.325}{}}\right)^2 = \qty{4.90}{} \times 10^{-5}. $$
Trying values between 0 and 0.279 gives $\xi = 0.237$. So there are 0.474 mol of ammonia left, and 15 percent of it went back to the start.

*Second way.* Put the amounts in. The total is 4.526 mol. The partial pressures are 17.1, 51.2 and 10.6 bar, and $10.61^2/(17.08 \times 51.24^3) = 4.90 \times 10^{-5}$. The three gases together have 78 atmospheres. And a mixture without argon at 78 atmospheres has the same extent.
:::

::: figure fig:sqz-argon-two-ways {fig=p3-13-argon-two-ways width=1 interactive=argon-two-ways}
The same argon on two ways. With fixed walls the amount of ammonia does not change, whatever the gauge says. Under a piston with constant pressure each mole of argon costs ammonia.
:::

In real gases the first answer is not perfect. At 129 atmospheres argon changes the fugacity of its neighbours by a percent or so, and the mixture moves a little. For the question of the *main* effect this does not matter. @sec:sqz-factor says how to compute the rest.

The second case is no invention of teachers. The air that a works takes its nitrogen from has argon in it, and argon leaves with nothing. In a plant where the gas goes round and round, it stays behind and collects (@fig:sqz-argon-in-the-loop). The plant holds its pressure constant, so argon takes room from the others. Therefore a small part of the gas leaves the loop all the time.

::: figure fig:sqz-argon-in-the-loop {fig=p3-13-argon-in-the-loop width=1}
Why a loop needs an exit. If the fresh gas has 0.3 percent argon and the loop may have 10 percent, then 3 of each 100 parts must leave. The 10 percent are invented, the balance is not.
:::

## More nitrogen, less ammonia {#sec:sqz-nitrogen}

One more surprise. Put more of a *partner* in, and more product forms. That is a safe rule, isn't it?

It is safe at constant volume. There only $p(\ce{N2})$ grows, it stands below the line in $Q_\mathrm{r}$, and the quotient falls. At constant pressure the new nitrogen does two things. It raises its own share, and it thins out the hydrogen and the ammonia, as argon does. Which of the two wins? Write the quotient with amounts:
$$ Q_\mathrm{r} = \frac{n(\ce{NH3})^2\;n^2}{n(\ce{N2})\;n(\ce{H2})^3}\left(\frac{p^\circ}{p}\right)^2. $$
Add a little nitrogen $\delta$. In the logarithm $n^2$ brings $2\delta/n$ and $n(\ce{N2})$ brings $-\delta/n(\ce{N2})$. The sum is positive as soon as $n(\ce{N2}) > n/2$. *If more than half of the gas is nitrogen, more nitrogen makes less ammonia.*

Take a mixture of 6 mol $\ce{N2}$, 2 mol $\ce{H2}$ and 2 mol $\ce{NH3}$, in balance at some temperature and pressure. Put one mole of nitrogen in. The quotient changes by $(11/10)^2 \times 6/7 = 1.037$. It is too large now, and ammonia breaks up: from 2 mol to 1.988. The effect is small, and its *sign* is the lesson. @fig:sqz-add-nitrogen-and-lose has the whole curve for a fixed amount of hydrogen.

::: figure fig:sqz-add-nitrogen-and-lose {fig=p3-13-add-nitrogen-and-lose width=1}
Three moles of hydrogen at 450 °C and constant 100 atmospheres, with more and more nitrogen. The most ammonia comes with three moles of nitrogen. After that each further mole takes some away.
:::

## A rule and its edge {#sec:sqz-rule}

Volume P2 gave you the rule that is named after Henry Le Chatelier, and also its limits (@sec:far-rule-limits). In its short form it says that a disturbed system moves so that it weakens the disturbance. Now you own something better: the sign of $\ln(Q_\mathrm{r}/K)$ after the disturbance. @fig:sqz-rule-and-its-edge puts both side by side.

::: figure fig:sqz-rule-and-its-edge {fig=p3-13-rule-and-its-edge width=1}
Six disturbances of the ammonia mixture. The short rule is right in the simple cases. In the others you must know which of the two pressures it speaks of, or it fails.
:::

Are these rare corners, for examiners only? Two studies say that people fall into them. Juan Quílez-Pardo and Joan Solaz-Portolés gave a written test to 170 first-year students, and let 40 chemistry teachers solve a problem of this kind. They found the rule applied where it does not hold, and little use of the equilibrium law [@quilezpardo1995]. Derek Cheung asked 33 teachers in secondary schools in Hong Kong three open questions. Most of them failed, and he puts it down to trust in the rule [@cheung2009]. We could read only the abstracts of both.

So keep the rule as a memory aid. When somebody asks what happens, ask back: what stays constant? Then look at $Q_\mathrm{r}$.

::: check chk:pressure-moves
1. In @fig:sqz-check-argon a gas of pairs is in balance with single atoms, $\ce{A2 <=> 2A}$. Argon comes in on two ways. In which vessel does something happen, and in which direction?
2. Hydrogen and iodine vapour are in balance with $\ce{HI}$: $\ce{H2 + I2 <=> 2HI}$. Argon comes in at constant pressure. What happens?
3. You double the volume of the ammonia mixture of @ex:sqz-inert-gas at 450 °C. By which factor does $Q_\mathrm{r}$ change at once, and what does the reaction do?
4. "At 200 atmospheres $K$ is four times as large as at 100, so there is more ammonia." Put this right.
:::

::: figure fig:sqz-check-argon {fig=p3-13-check-argon width=1}
For question 1. The gas before, and right after the argon came in: with fixed walls, and under a piston with constant pressure.
:::
