---
title: Two lines to measure from
---

How high is a mountain? You can give its height above the sea or above the village at its foot. The two numbers differ, both are right, and the mountain is the same. But a height without the word "above" means nothing.

A substance in a mixture has the same problem. For chloroform among acetone we have two straight lines, both from this chapter (@fig:mix-two-reference-lines). One is Raoult's line, which goes to pure chloroform. The other is Henry's line, which fits when chloroform is rare. The measured curve touches Raoult's line at one end and Henry's line at the other, and in between it follows neither. We want one number that says how strong chloroform is in any mixture. So first we must say from which line we count.

::: figure fig:mix-two-reference-lines {fig=p3-10-two-reference-lines width=1 interactive=two-reference-lines}
One measured curve and two lines [@zawidzki1900]. At $x = 0.4934$ the pressure is 111.6 mmHg. Raoult's line has 144.6 there, and Henry's line has 73.0. So the same liquid is weaker than one line says and stronger than the other says.
:::

## Keep the equation, give up the fraction {#sec:mix-keep-the-form}

Look again at @eq:mix-ideal-mu, $\mu_\mathrm{B} = \mu_\mathrm{B}^* + RT\ln x_\mathrm{B}$. It is wrong for real mixtures, and it is so convenient that nobody will give it up. Gilbert Lewis found the way out in 1907. Most laws of mixtures, he wrote, rest on the idea that a vapour is perfect or a solution is perfect, and probably none of them is ever strictly true. He asked for equations of the same form as those in use, but rigorously exact [@lewis1907]. The idea is to keep the logarithm and to put into it the number that makes the equation true.

::: definition def:mix-activity (Activity and standard state) {lean="none: a definition, with nothing to prove"}
Choose a state of B at the temperature of the mixture and call it the standard state. Its chemical potential is $\mu_\mathrm{B}^\circ$. The **activity** $a_\mathrm{B}$ of B in any other state is the number that makes
$$ \mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln a_\mathrm{B} $$ {#eq:mix-activity}
true. In the standard state the activity is 1.
:::

Read it as Lewis did: the activity is not measured and then put into the equation. It is *defined* by the equation. That is why the equation cannot fail. All that is unknown about the mixture has moved into $a_\mathrm{B}$, and now it must be measured. @eq:mix-mu-from-pressure tells us how. In the standard state the vapour pressure of B has some value $p_\mathrm{B,ref}$, and then

$$ a_\mathrm{B} = \frac{p_\mathrm{B}}{p_\mathrm{B,ref}}. $$ {#eq:mix-activity-from-pressure}

An activity is a ratio of two pressures, the one over your liquid and the one over the liquid from which you count. It is a pure number. For a vapour that is not ideal, the two pressures become two fugacities (Chapter 8), and nothing else changes.

## Two choices for one liquid {#sec:mix-two-choices}

Where shall the standard state be? You may put it where you like. Two places have proved useful, and they are the two straight lines.

**First choice: count from Raoult's line.** The standard state is pure B. Then $p_\mathrm{B,ref} = p_\mathrm{B}^*$. This is the custom for a solvent and for two liquids that mix in all proportions.

**Second choice: count from Henry's line.** Then $p_\mathrm{B,ref} = K_\mathrm{H}$, the pressure where Henry's line arrives at $x_\mathrm{B} = 1$. No real liquid has this pressure. It would be pure B in which each molecule still feels only strangers. You cannot fill a glass with it, and that does not matter, because you need only its number. This is the custom for a solute.

In an ideal mixture the activity by the first choice is the mole fraction itself. In a real one it is not, and the factor between them has a name.

::: definition def:mix-activity-coefficient (Activity coefficient) {lean="none: a definition, with nothing to prove"}
The **activity coefficient** $\gamma_\mathrm{B}$ is the activity divided by the mole fraction, so that
$$ a_\mathrm{B} = \gamma_\mathrm{B}\,x_\mathrm{B}. $$ {#eq:mix-gamma}
With the first choice $\gamma_\mathrm{B}$ goes to 1 when B becomes pure. With the second choice $\gamma_\mathrm{B}$ goes to 1 when B becomes rare.
:::

The coefficient says how far the measured curve is from the line that you chose: $\gamma_\mathrm{B}$ is the measured pressure divided by the pressure on the line. A value of 1 means "on the line".

::: example ex:mix-one-liquid-two-numbers (Chloroform, counted twice)
At $x_\mathrm{B} = 0.4934$ and $T = \qty{308.32}{K}$ chloroform in acetone has the pressure $p_\mathrm{B} = \qty{111.6}{mmHg}$. Pure chloroform has $p_\mathrm{B}^* = \qty{293.1}{mmHg}$, and Henry's constant is $K_\mathrm{H} = \qty{148}{mmHg}$.

*From Raoult's line:*
$$ a_\mathrm{B} = \frac{p_\mathrm{B}}{p_\mathrm{B}^*} = \frac{\qty{111.6}{}}{\qty{293.1}{}} = \qty{0.381}{}, $$
$$ \gamma_\mathrm{B} = \frac{a_\mathrm{B}}{x_\mathrm{B}} = \frac{\qty{0.381}{}}{\qty{0.4934}{}} = \qty{0.77}{}. $$

*From Henry's line,* with the index H for "counted from the line of Henry":
$$ a_\mathrm{H} = \frac{p_\mathrm{B}}{K_\mathrm{H}} = \frac{\qty{111.6}{}}{148} = \qty{0.754}{}, $$
$$ \gamma_\mathrm{H} = \frac{a_\mathrm{H}}{x_\mathrm{B}} = \frac{\qty{0.754}{}}{\qty{0.4934}{}} = \qty{1.53}{}. $$

*Which one is right?* Both. The two standard states are apart by
$$ RT\ln\frac{p_\mathrm{B}^*}{K_\mathrm{H}} = \const{R}\,T\ln\frac{p_\mathrm{B}^*}{K_\mathrm{H}} = \qty{1.75}{kJ/mol}, $$
and the two terms $RT\ln a$ are apart by the same amount in the other direction. The sum, which is $\mu$ of chloroform in this glass, is one and the same (@fig:mix-same-mu-two-zeros).
:::

::: figure fig:mix-same-mu-two-zeros {fig=p3-10-same-mu-two-zeros width=0.9}
The mountain of chloroform. The level of $\mu$ is a fact about the liquid. The two zeros and the two distances to them are our choice.
:::

::: misconception mis:mix-activity-is-a-repair (Activity is concentration with a small error in it)
*"The activity is the effective concentration. It is the true concentration with a small correction, and for most purposes you can forget it."*

In @ex:mix-one-liquid-two-numbers the liquid has one mole fraction, 0.4934, and two activities, 0.381 and 0.754. A corrected concentration could not be two numbers. The activity tells you how high $\mu$ stands above the level that you chose. It has a simple value, equal to the mole fraction, only near the line. And the difference need not be small: @sec:mix-below-above has a substance with an activity six times as large as its mole fraction. We found no study that says how many learners hold this idea.
:::

## A table of reference states {#sec:mix-reference-states}

Now collect what chemists have agreed on. Each row of the table answers one question: above what do we count? @fig:mix-reference-states draws four of the answers.

| B is | Standard state, where $a_\mathrm{B} = 1$ | $a_\mathrm{B}$ in general | $a_\mathrm{B}$ in simple cases |
| --- | --- | --- | --- |
| a gas | ideal gas at $p^\circ$ | $f_\mathrm{B}/p^\circ$ | $p_\mathrm{B}/p^\circ$ |
| a solvent, or a liquid in a mixture | the pure liquid | $\gamma_\mathrm{B}x_\mathrm{B}$ | $x_\mathrm{B}$, about 1 for a thin solution |
| a solute, by mole fraction | Henry's line at $x_\mathrm{B} = 1$ | $\gamma_\mathrm{B}x_\mathrm{B}$ | $x_\mathrm{B}$ |
| a solute, by molality | Henry's line at 1 mol in 1 kg of solvent | $\gamma_\mathrm{B}b_\mathrm{B}/b^\circ$ | $b_\mathrm{B}/b^\circ$ |
| a solute, by concentration | Henry's line at 1 mol/L | $\gamma_\mathrm{B}c_\mathrm{B}/c^\circ$ | $c_\mathrm{B}/c^\circ$ |
| a pure solid or liquid | the pure substance at $p^\circ$ | near 1 | 1 |

::: figure fig:mix-reference-states {fig=p3-10-reference-states width=1}
Four glasses, four zeros. For each substance the picture shows the state from which its activity is counted.
:::

The molality $b$ is the amount of solute for 1 kg of solvent, with $b^\circ = \qty{1}{mol/kg}$, and Chapter 11 will use it. The three rows for a solute all count from the same line, Henry's, and stop at three different places on it. So the same solute has three standard values, and you can go from one to another.

::: example ex:mix-three-scales (From one scale to the next)
A solute in water at $T = \qty{298.15}{K}$ is so rare that Henry's law holds. How far apart are its standard values for the mole fraction and for the molality?

In 1 kg of water there are 55.51 mol. A solution with molality $b$ has $x \approx b/\qty{55.51}{mol/kg}$. The chemical potential is one number, so
$$ \mu^\circ_x + RT\ln x = \mu^\circ_b + RT\ln\frac{b}{b^\circ}. $$
Put in $x$. The unknown $b$ drops out, because both logarithms hold it. With $r = 55.51$ there remains
$$ \mu^\circ_b - \mu^\circ_x = RT\ln\frac{1}{r} = -\const{R}\,T\ln r = \qty{-9.96}{kJ/mol}. $$

*What does it mean?* Nothing about the solute. The same shift comes out for each solute in water at 25 °C, because it is the distance between two marks on one line. But if you mix two tables with different scales, you make an error of 10 kJ/mol, and that is a factor of 55 in an equilibrium constant.
:::

In water that is not warm, 1 L of a thin solution has about 1 kg of water, so the last two scales for a solute give nearly the same numbers. This is why Volume P2 could write concentrations into $K$, each divided by 1 mol/L. It had chosen Henry's line and the mark at 1 mol/L, and it did not say so.

## Why a crystal counts as one {#sec:mix-solids}

Volume P2 left solids and the solvent out of the equilibrium constant, and gave a reason with rates. Here is the reason with $\mu$. Think of a grain of salt at the bottom of a glass of salt water. Take a second grain, or a kilogram. The chemical potential is the price of *one more mole*, and this price is the same for a large heap and for a small one (@fig:mix-why-solids-count-one). So the amount does not enter. The substance is pure, so there is no fraction in it either. What is left is the temperature, which is the same in the standard state, and the pressure.

::: figure fig:mix-why-solids-count-one {fig=p3-10-why-solids-count-one width=1}
Two heaps of one crystal. One more unit has the same neighbours in both, so it has the same price. A heap has an amount, and $\mu$ does not ask for it.
:::

How much does the pressure do? For a pure substance $\mu$ rises with the pressure as the molar volume says, $\mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p$ (Chapter 7). A solid or a liquid hardly changes its volume, so from $p^\circ$ to $p$ the rise is $V_\mathrm{m}(p - p^\circ)$. This must be $RT\ln a$:

$$ \ln a = \frac{V_\mathrm{m}\,(p - p^\circ)}{RT}. $$ {#eq:mix-solid-activity}

::: example ex:mix-ice-under-load (Water under a high pressure)
Liquid water has the molar volume $V_\mathrm{m} = \qty{18.07}{cm^3/mol}$ at $T = \qty{298.15}{K}$. How large is its activity at 100 bar, that is $\Delta p = \qty{99}{bar}$ above the standard pressure?
$$ \ln a = \frac{V_\mathrm{m}\,\Delta p}{\const{R}\,T} = \qty{0.0722}{}, \qquad a = e^{\qty{0.0722}{}} = \qty{1.07}{}. $$

*So* a hundred atmospheres move the activity of water by 7 %, and one atmosphere moves it by 0.07 %. The liquids of Zawidzki have about four times this molar volume. For them one atmosphere makes 0.3 %, and some hundred mmHg make less than 0.2 %. This is why we could forget the pressure over the liquids of Zawidzki, and why a solid in a beaker has the activity 1.
:::

This rule holds for a pure solid. When a second substance goes *into* the crystal, as gold goes into silver, the crystal is a mixture. Then it has a mole fraction, a $\gamma$ and an activity below 1, like any liquid in this chapter. A crystal that is only a few hundred molecules wide is another exception, because many of its molecules sit at the surface. Volume P8 has it.

## The map {#sec:mix-map}

@fig:mix-activity-as-a-map shows the way from what is in the glass to the push. Each step has one question, and the second one, "which line?", is the one that people forget to answer aloud.

::: figure fig:mix-activity-as-a-map {fig=p3-10-activity-as-a-map width=1}
From what you weigh to what drives. Only the box in the middle needs a decision, and only the box after it needs an experiment.
:::

::: check chk:two-lines
1. Fill the four empty places of @fig:mix-check-reference: from which state do you count, and about how large is the activity?
2. Somebody tells you that a substance has the activity 0.5 in a certain solution. What must you ask before you can compute its chemical potential?
3. For chloroform among much acetone, which of the two activity coefficients is near 1? What are both at $x_\mathrm{B} = 0.0595$, where $p_\mathrm{B}$ is 9.3 mmHg?
:::

::: figure fig:mix-check-reference {fig=p3-10-check-reference width=0.9}
For the questions. Four substances and four empty places.
:::
