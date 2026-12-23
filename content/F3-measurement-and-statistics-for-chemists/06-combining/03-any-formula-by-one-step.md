---
title: Any formula by one step
---

Your pH meter shows 4.30, and the maker says ±0.02. How well do you know the concentration of the hydrogen ions? It is $10^{-4.30} = \qty{5.01e-5}{mol/L}$. This is neither a sum nor a product, so neither rule fits.

Should we look for a third rule, for powers of ten? And a fourth for the logarithm, and a fifth for the sine? Many books have such a table. You do not need it. You can ask the formula itself.

## Ask the formula {#sec:prp-one-step}

If the pH is 4.32 and not 4.30, what comes out? Type it in: $10^{-4.32} = \qty{4.79e-5}{mol/L}$. And with 4.28 it is $\qty{5.25e-5}{mol/L}$. So a step of 0.02 in the pH moves the concentration by about $\qty{0.23e-5}{mol/L}$, or 4.6 percent. That was all.

You did not need to know what a logarithm does. You moved the input by its uncertainty, and looked how far the result moved (@fig:prp-ph-step).

::: figure fig:prp-ph-step {fig=f3-06-ph-step width=0.9}
From pH to concentration. The step on the lower axis is the uncertainty of the meter, and the step at the side is what becomes of it. On this short piece the curve is nearly a straight line.
:::

In words of Volume F1, the curve hands the step over with its slope (@sec:slo-rise-over-run). Where the curve is steep, a small step below becomes a large one at the side. Where it is flat, the doubt nearly disappears. In @fig:prp-slope-carries you can pull the point along a curve and watch it.

::: figure fig:prp-slope-carries {fig=f3-06-slope-carries width=0.95 interactive=slope-carries}
One curve, and the same step at two places. (a) On the steep part the step comes out large. (b) On the flat part hardly anything is left of it.
:::

## One input at a time {#sec:prp-one-at-a-time}

And if there are more inputs? Then ask the same question for each of them, while all others stay at their best values. Each answer is the piece that this input adds. The pieces have separate causes, so their squares add.

::: derivation der:prp-step (The step method) {lean="none: an approximation, because it takes a short piece of a curve for a line"}
1. Close to one point, a smooth curve is nearly a straight line. So if the input $x_1$ is off by a small error $e_1$, the result is off by $c_1 e_1$, where $c_1$ is the slope.
2. If several inputs are off, the pieces add: $e = c_1 e_1 + c_2 e_2 + \dots$ Each is so small that the slope for $x_1$ does not feel the error of $x_2$. That is the corner $ab$ of @fig:prp-area once more.
3. Now this is a sum of separate errors. By @law:prp-squares the squares add:
$$ u^2 = \left(c_1 u_1\right)^2 + \left(c_2 u_2\right)^2 + \dots $$ {#eq:prp-general}
4. We do not have to know the slope. The piece $c_1 u_1$ is how far the result moves when $x_1$ moves by $u_1$:
$$ c_1 u_1 = f(x_1 + u_1,\ x_2,\ \dots) - f(x_1,\ x_2,\ \dots). $$ {#eq:prp-step}
:::

This is the **propagation of uncertainty** in its general form. The guide to uncertainty prints @eq:prp-general with the signs of calculus [@jcgm2008, 5.1.2]. Then it adds in a note that you may find the pieces by steps, one up and one down [@jcgm2008, 5.1.3]. In a laboratory the computer does it, and the guide of the chemists builds its spreadsheets in this way [@ellison2012, E.2].

Is it right for the old rules? Try it for a difference: move $x$ by $u(x)$, and $x - y$ moves by $u(x)$. For a product, move $x$ by 1 percent, and $xy$ moves by 1 percent. The two rules of the last sections are what you get when you do the steps in your head.

## A sheet that never changes {#sec:prp-sheet}

So here is the last table that you have to learn for this, and it is one that you build yourself. @fig:prp-sheet shows it for the jug.

::: figure fig:prp-sheet {fig=f3-06-sheet width=1}
The step method in a spreadsheet, for the density of the water in the jug. Each column repeats all inputs, and only one of them, in colour, is moved by its uncertainty. The row "result" has the same formula in each column.
:::

1. Write the inputs in one column, with their best values, and the uncertainties beside them.
2. Under the column stands the formula. This is the result.
3. Copy the column once for each input. In each copy move one input by its $u$.
4. Subtract the result from each copy. These are the pieces.
5. Square the pieces, add, and take the root.

In @fig:prp-sheet the piece of the full jug is 0.0006 g/mL, that of the empty jug is $-0.0006$ g/mL, and that of the volume is $-0.0146$ g/mL. The signs do not matter, because we square. The total is 0.015 g/mL, as in @ex:prp-order. The largest piece shows itself, and you have the budget for nothing.

The sheet also escapes the trap of the last section. If $x$ stands above and below the line, the sheet moves both at once, because there is only one cell for $x$.

## How much argon was it? {#sec:prp-argon}

Now we can finish what the opening began. A globe holds the same number of molecules at the same pressure and temperature, whatever the gas is. If a part $X$ of the molecules is argon and not nitrogen, the mass grows. For the two masses $m_1$ (from the air) and $m_2$ (from compounds) this gives
$$ \frac{m_1}{m_2} = \frac{(1 - X)M_{\ce{N2}} + X M_{\ce{Ar}}}{M_{\ce{N2}}} = 1 + X\,\frac{M_{\ce{Ar}} - M_{\ce{N2}}}{M_{\ce{N2}}}, $$
and so
$$ X = \left(\frac{m_1}{m_2} - 1\right)\frac{M_{\ce{N2}}}{M_{\ce{Ar}} - M_{\ce{N2}}}. $$ {#eq:prp-argon}

::: example ex:prp-argon (The share of argon)
With $M_{\ce{N2}} = \qty{28.014}{g/mol}$ and $M_{\ce{Ar}} = \qty{39.95}{g/mol}$ the second factor is 2.347. The masses are those of @ex:prp-difference.

*The value.* $X = (2.31017/2.29947 - 1) \times 2.347 = 0.0109$, or 1.09 percent.

*The steps.*

| We move | by | $X$ becomes, percent | piece, percent |
| -------------------- | -------------- | ------ | ------ |
| nothing | | 1.092 | |
| $m_1$, from the air | +0.00004 g | 1.096 | +0.004 |
| $m_2$, from compounds | +0.00049 g | 1.042 | −0.050 |

*Together.* $\sqrt{0.004^2 + 0.050^2} = 0.050$. The share of argon is $1.09 \pm 0.05$ percent.
:::

The molar masses are known so much better that their steps would move nothing in the third digit.

Is it true? Dry air has 0.934 percent of argon and 78.08 percent of nitrogen [@noaa1976, Table 3]. Take the oxygen away, and the argon is $0.934/(78.08 + 0.934) = 1.18$ percent of what remains. Rayleigh's gap gives 1.09 ± 0.05. That is close, and it is low by nearly two standard uncertainties (@fig:prp-argon-result).

::: figure fig:prp-argon-result {fig=f3-06-argon-result width=0.85}
The share of argon in "nitrogen from the air", from two mean masses of a globe, and the value of today. Data: [@rayleigh1894], [@noaa1976, Table 3].
:::

Look at it for a moment. When Rayleigh weighed these gases, nobody knew that argon exists. His weighings, and one division, tell us how much of it is in the air, to within a tenth. The whole result hangs on half a milligram in the second mass. So if you want a better value, you know where to go: not to the air, but to the nitrogen from compounds. @exr:prp-argon-four goes there.

## A clock that runs with the heat {#sec:prp-arrhenius}

One more formula, because it is hidden in so much of chemistry. The rate of a reaction depends on the temperature, and Volume P2 has the law for it, @eq:fas-arrhenius:
$$ k = A\, e^{-\frac{E_\mathrm{a}}{RT}}. $$

::: example ex:prp-arrhenius (One kelvin)
A reaction has $E_\mathrm{a} = \qty{50}{kJ/mol}$. How much does its rate change if the bath is 1 K warmer than 25 °C?

*One step.* The factor $A$ cancels when we divide:
$$ \frac{k(\qty{299.15}{K})}{k(\qty{298.15}{K})} = \exp\left[\frac{\qty{50000}{}}{\qty{8.314}{}}\left(\frac{1}{\qty{298.15}{}} - \frac{1}{\qty{299.15}{}}\right)\right] = \qty{1.070}{}. $$
One kelvin makes the reaction 7 percent faster.
:::

One kelvin is only a third of a percent of 298 K. The exponent makes it twenty times larger (@fig:prp-rate-step). So a bath that is good to 0.3 K leaves 2 percent of doubt in each rate, and no better clock can help. If somebody shows you rates that are good to 0.5 percent, ask for the thermometer.

::: figure fig:prp-rate-step {fig=f3-06-rate-step width=0.85}
The rate of a reaction with 50 kJ/mol, as a multiple of the rate at 25 °C. One kelvin on the lower axis is 7 percent at the side.
:::

::: check chk:any-formula-by-one-step
1. Use one step to find the uncertainty of $x^2$ for $x = 10.0 \pm 0.1$. Compare with the rule for powers.
2. A meter shows pH 7.00 ± 0.02, and another one pH 2.00 ± 0.02. Which concentration of hydrogen ions is known better, in percent?
3. In a sheet with five inputs, how many times is the formula calculated?
4. The step method gives a piece of exactly zero for one input. What does this say about the formula, and what does it not say about the input?
:::
