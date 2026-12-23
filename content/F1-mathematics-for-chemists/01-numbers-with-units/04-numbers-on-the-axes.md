---
title: Numbers on the axes
---

A drawing cannot hold a square metre per second. The dots on a graph sit at places on paper, and a place is so many centimetres from the corner. So a graph is in the same trouble as a table, and it has the same way out. The axis carries pure numbers, and the name of the axis says what was divided by what.

@fig:uni-axis-as-numbers has the diffusion coefficient of water as a graph. Read the point at 40 °C. Its height is 3.24, and the axis says $D/(10^{-9}\,\mathrm{m^2/s})$. So $D/(10^{-9}\,\mathrm{m^2/s}) = 3.24$, and $D = 3.24 \times 10^{-9}$ m²/s. An axis is the head of a table, put beside a drawing.

::: figure fig:uni-axis-as-numbers {fig=f1-01-axis-as-numbers width=1}
The table of @sec:read-the-head as a graph. To read a point, write "name of the axis = number", and solve for the quantity.
:::

Many graphs have "$D$ ($10^{-9}$ m²/s)" or "$D$ in $10^{-9}$ m²/s" instead. That is good English and leaves no doubt. Only "$D$ (×10⁻⁹)" is the trap again, with no unit and an open question.

## A slope has a unit {#sec:uni-slope-unit}

How fast does $D$ grow when the water gets warmer? Take two points of the graph, at 20 °C and at 40 °C. The slope is the rise divided by the run:
$$ \frac{\qty{3.240}{} - \qty{2.022}{}}{40 - 20} = \qty{0.0609}{}. $$

What is this number? The rise was read on an axis in units of $10^{-9}$ m²/s, and the run on an axis in degrees Celsius. A step of one degree Celsius is a step of one kelvin. So put both units back:
$$ \text{slope} = \frac{\qty{1.218}{} \times 10^{-9}\,\mathrm{m^2/s}}{20\,\mathrm{K}} = \qty{6.09}{} \times 10^{-11}\,\frac{\mathrm{m^2}}{\mathrm{s\,K}}. $$

For each kelvin $D$ grows by about $0.06 \times 10^{-9}$ m²/s. The unit of a slope is *the unit of the vertical axis divided by the unit of the horizontal axis*. @fig:uni-slope-with-unit has the two sides of the triangle, each with its unit.

::: figure fig:uni-slope-with-unit {fig=f1-01-slope-with-unit width=1}
The slope between 20 and 40 °C. The rise has a unit and the run has one, so their quotient has one too.
:::

You already know such slopes. The slope of a graph of way against time is in m/s, and it is a speed. When you plot the absorbance of a dye against its concentration, the slope is in L/mol, and from @ex:uni-absorption you know what is in it: $\varepsilon$ times the way of the light. Often the unit is the fastest hint of what a slope means.

## An axis that runs backwards {#sec:uni-inverse-axis}

Chemists often plot against $1/T$. @sec:straight-lines-from-curves shows the reason: a law with $T$ below a fraction bar becomes a straight line. But at 25 °C we have $1/T = 1/(298.15\,\mathrm{K}) = 0.003354\,\mathrm{K^{-1}}$, and nobody likes so many zeros beside an axis. So the axis gets a factor of a thousand. Its name is $10^3\,\mathrm{K}/T$.

It looks strange, but it follows the rule. Multiply the quantity $1/T$ by $10^3$ and divide it by its unit $\mathrm{K^{-1}}$. To divide by $\mathrm{K^{-1}}$ is to multiply by K.

::: example ex:uni-axis (Where is 25 °C?)
*On an axis* $10^3\,\mathrm{K}/T$ *a point stands at 3.10. Which temperature is it? And where is 25 °C?*

Write the name of the axis equal to the number, and solve for $T$:
$$ \frac{10^3\,\mathrm{K}}{T} = \qty{3.10}{}, \qquad T = \frac{1000\,\mathrm{K}}{\qty{3.10}{}} = \qty{322.6}{}\,\mathrm{K}. $$
That is 49.4 °C. For 25 °C the number is $1000/298.15 = 3.354$.

*Test:* The point at 3.10 is to the left of 3.354, and it is warmer. This must be so, because a large $T$ gives a small $1/T$.
:::

On this axis warm is on the left and cold is on the right. The marks are uneven too. In @fig:uni-inverse-temperature you can move a temperature along three rulers and watch the third one.

::: figure fig:uni-inverse-temperature {fig=f1-01-inverse-temperature width=1 interactive=three-rulers}
Three rulers for one temperature. The first two are shifted against each other. The third runs backwards, and its marks for 0, 20, 40 °C and so on come closer together on the warm side.
:::

## The thousand that got lost {#sec:uni-lost-thousand}

Now a slope on such an axis. Take the natural logarithm of $D$, the key ln on your calculator, or rather the logarithm of the number $D/(10^{-9}\,\mathrm{m^2/s})$. Chapter 2 tells what this logarithm is, and @sec:the-logarithm-of-a-quantity there has the reason for the division. From 20 to 40 °C it goes from 0.704 to 1.176, and the axis below goes from 3.411 to 3.193:
$$ \frac{\qty{1.1756}{} - \qty{0.7041}{}}{\qty{3.1934}{} - \qty{3.4112}{}} = -\qty{2.16}{}. $$

The vertical axis has no unit now. But what is the unit of $-2.16$? Look at the name of the horizontal axis. One step of 1 on it is a step of $1/T$ by $10^{-3}\,\mathrm{K^{-1}}$. So the slope against $1/T$ is
$$ \frac{-\qty{2.16}{}}{10^{-3}\,\mathrm{K^{-1}}} = -\qty{2.16}{} \times 10^{3}\,\mathrm{K}. $$

It is a temperature. Multiply it by the gas constant in J/(mol K), and the kelvin cancels:
$$ \qty{2.16}{} \times 10^{3}\,\mathrm{K} \times \qty{8.314}{}\,\frac{\mathrm{J}}{\mathrm{mol\,K}} = \qty{18.0}{}\,\frac{\mathrm{kJ}}{\mathrm{mol}}. $$
This energy says how strongly the wandering of the molecules speeds up with the temperature, between 20 and 40 °C. In P2 the same way of reading gives the activation energy of a reaction (@sec:the-line-of-arrhenius).

Forget the thousand, and you have 18 J/mol. That is a common mistake with a loud alarm. At 25 °C the energy $RT$ of the random motion is 2479 J/mol. A hill of 18 J/mol would be no hill at all, and warming would hardly change $D$. But the table says that $D$ grows by more than half between 20 and 40 °C.

::: figure fig:uni-lost-thousand {fig=f1-01-lost-thousand width=1}
The natural logarithm of $D$ for water against $10^3\,\mathrm{K}/T$, from 0 to 100 °C. The slope between 20 and 40 °C is the number −2.16, and the name of the axis turns it into −2160 K. The line through the two points misses the cold end and the warm end, so this energy is not the same at all temperatures.
:::

## A temperature or a difference? {#sec:uni-temperature-or-difference}

A step of one degree Celsius is a step of one kelvin. We used this for the slope above. But 25 °C is not 25 K. How can both be true?

@fig:uni-two-rulers shows it. The two scales are the same ruler, and only the zero is at another place. When you ask "how far from here to there?", the zero plays no part. When you ask "how much in all?", it decides everything.

::: figure fig:uni-two-rulers {fig=f1-01-two-rulers width=1}
Two rulers for the temperature, with steps of the same size and zeros at different places. The way from 25 to 35 °C is 10 °C and 10 K. The temperature itself is 25 °C or 298.15 K.
:::

So before you put a temperature into an equation, ask what the equation has in it.

| In the equation | Example | What you put in |
| --- | --- | --- |
| a difference $\Delta T$ | $q = C\,\Delta T$, a slope against $t$ | °C or K, the number is the same |
| the temperature $T$ itself | $pV = nRT$, $\mathrm{e}^{-E/RT}$, $1/T$ | K and nothing else |

And the unit? The heat capacity of water is 4.18 J/(g K) in one book and 4.18 J/(g °C) in the next. It is the same value, because the kelvin below the line stands for "per step". In $pV = nRT$ the kelvin of the gas constant must cancel with the kelvin of $T$, and a $T$ in °C leaves both of them standing. The units warn you, if you write them down.

::: example ex:uni-warm (Ten degrees more)
*A gas in a closed box is warmed from 25 °C to 35 °C. By which factor does its pressure grow?*

In $pV = nRT$ stands $T$ itself. So
$$ \frac{p_2}{p_1} = \frac{T_2}{T_1} = \frac{\qty{308.15}{}\,\mathrm{K}}{\qty{298.15}{}\,\mathrm{K}} = \qty{1.034}{}. $$
The pressure grows by 3.4 percent.

*Test:* With degrees Celsius the factor would be $35/25 = 1.4$. Then a box that is warmed from 1 °C to 35 °C would get 35 times the pressure, and from 0 °C no answer would exist. A gas does not know where people have put the zero of a scale.
:::

@sec:a-number-times-a-unit has more about the two zeros. For us one sentence is enough: a difference may stay in degrees Celsius, and a temperature that is multiplied or divided must be in kelvins.

::: check chk:numbers-on-the-axes
1. An axis has the name $p/(10^5\,\mathrm{Pa})$, and a point stands at 0.23. What is the pressure?
2. In a graph of mass in g against volume in mL the slope is 0.79. What is the quantity, and what is its unit?
3. Which temperature has the mark 3.00 on an axis $10^3\,\mathrm{K}/T$?
4. A graph of $\ln k$ against $10^3\,\mathrm{K}/T$ has the slope −12.0. What is the energy, in kJ/mol?
5. Water is warmed from 20 to 60 °C. By how many kelvins? By which factor does its temperature grow?
:::
