---
title: Five readings that go wrong
---

In a study at an American university 198 students of calculus computed areas and volumes on paper [@dorko2015]. The numbers were easy. But 73 percent of the students wrote a wrong unit at least once, and most often it was a unit of length for an area or a volume. So the units are not the easy part of a problem. Here are five readings that go wrong. The boxes are ours and not from the study. Answer the question in each box before you read on.

::: misconception mis:uni-cubic (A cubic centimetre is not a hundredth of a cubic metre)
A centimetre is a hundredth of a metre. Which part of a cubic metre is a cubic centimetre?

It is a millionth. Lay cubes of 1 cm along one edge of the large cube, and 100 of them fit. The floor takes 100 such rows, and the box takes 100 such floors (@fig:uni-million-cubes). In the unit cm³ the power belongs to the whole of "cm": $\mathrm{cm^3} = (10^{-2}\,\mathrm{m})^3 = 10^{-6}\,\mathrm{m^3}$. This is the same rule as in @sec:uni-prefix-power. So water with 1 g/cm³ has $10^{-3}\,\mathrm{kg}/10^{-6}\,\mathrm{m^3} = 1000$ kg/m³, a tonne in each cubic metre. With the hundredth it would be 0.1 kg/m³, and that is less than air.
:::

::: figure fig:uni-million-cubes {fig=f1-01-million-cubes width=1}
One row, one floor and the whole box. Each step takes a hundred of the step before. The marks on the edges are 10 cm apart, for a single cubic centimetre would be too small to see here.
:::

::: misconception mis:uni-slash (One slash does not cover all that follows)
Somebody writes the gas constant as "8.314 J/mol K". Is the kelvin above the line or below it?

He means below. But a calculator, and many programs, go from left to right: divide by the mole, then *multiply* by the kelvin. The same happens with numbers. You want the amount of gas in a cubic metre at 1 bar and 25 °C, $n/V = p/(RT)$, and you type 100000 / 8.314 × 298.15. The screen shows 3.6 million. The right answer is 40.3 mol, and @fig:uni-two-slashes shows what the machine did instead. Such a gas would weigh about a hundred tonnes per cubic metre if it were air. Write J/(mol K) or J mol⁻¹ K⁻¹. The rule of the SI is short: no second slash in one expression without parentheses [@sibrochure2019]. How the kelvin gets below the line you have seen in @sec:factors-equal-to-one.
:::

::: figure fig:uni-two-slashes {fig=f1-01-two-slashes width=1}
The same keys with and without parentheses. In (a) the temperature is on top, and the result is too large by the factor $298.15^2$, almost 90,000.
:::

::: misconception mis:uni-right-units (The right unit is not yet the right formula)
How fast do the molecules of nitrogen fly at 25 °C? The units of $R$, $T$ and $M$ give one speed, $\sqrt{RT/M}$. It is 297 m/s. Is this the answer?

It has the right size, and the units can do no more. The mean speed is $\sqrt{8/\pi}$ times as large, 475 m/s. The root of the mean square is $\sqrt3$ times as large, 515 m/s. The most common speed is $\sqrt2$ times as large, 421 m/s. All of them are in m/s, and they answer three different questions (@fig:uni-four-speeds). The numbers in front come from a derivation, as in @sec:what-temperature-counts, and never from the units (@sec:uni-cannot-see).
:::

::: figure fig:uni-four-speeds {fig=f1-01-four-speeds width=1}
The speeds of nitrogen molecules at 25 °C. The area over a range of speeds is the share of the molecules in it. The three marks on the curve have the same unit and the same $RT/M$ inside.
:::

::: misconception mis:uni-rise-in-kelvin (A rise of 10 °C is not a rise of 283 K)
A cup with 250 g of water gets warmer by 10 °C. A student has learned "always put in kelvins". So he adds 273.15 and computes $q = 250 \times 4.18 \times 283.15$ J. What does he get, and what is wrong with it?

He gets 296 kJ. Now look at @fig:uni-ten-degrees. All the way from 20 °C to the boiling point costs this cup 84 kJ. So his ten degrees would take three and a half times as much heat. The right number is $250 \times 4.18 \times 10$ J = 10.5 kJ. The 273.15 moves the zero of the scale, and a difference has no zero in it. The rise is 10 °C, and it is 10 K (@sec:uni-temperature-or-difference).
:::

::: figure fig:uni-ten-degrees {fig=f1-01-ten-degrees width=1}
The heat for 250 g of water, computed with 4.18 J/(g K). The lowest bar is what comes out when 273.15 is added to a difference.
:::

::: misconception mis:uni-do-it-again (The power in the head is no order)
Two tables have a column for the same constant. The first head is $10^5\,k/\mathrm{s^{-1}}$ and the second is $k/(10^{-5}\,\mathrm{s^{-1}})$. In the first the power has a plus, in the second a minus. In both columns stands 3.38. Which table has the larger constant?

Neither. Write each cell as an equation and solve it for $k$, and both give $3.38 \times 10^{-5}$ s⁻¹. Whoever takes the power as an order and multiplies by $10^5$ is wrong by a factor of ten billion in the first table. "Move the point to the left" and "move the point to the right" are easy to mix up. An equation is not (@sec:read-the-head).
:::

One habit helps with all five. Write the unit beside each number *while* you compute, on paper, with a long fraction bar. Then ask at the end whether the size is possible.
