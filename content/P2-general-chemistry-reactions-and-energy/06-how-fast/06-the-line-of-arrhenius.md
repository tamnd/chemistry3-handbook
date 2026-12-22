---
title: The line of Arrhenius
---

Can you foretell how fast a reaction goes at a temperature where nobody has measured it? With the picture of the last section you can try.

@fig:fas-k-against-t shows what Daniels and Johnston found for $\ce{N2O5}$ at six temperatures. From 0 to 65 °C the rate constant grows about 6,000 times. On this graph most of the points lie on the floor. You could not read a value at 0 °C from it, and you could not guess one at 75 °C. We need another graph.

::: figure fig:fas-k-against-t {fig=p2-06-k-against-t width=0.8}
The rate constants of $\ce{N2O5}$ from 0 to 65 °C [@daniels1921], with the line of the Arrhenius equation through them.
:::

## From the picture to a line {#sec:fas-arrhenius-line}

In the model, the part $e^{-E_\mathrm{a}/RT}$ of the meetings counts. Everything else, such as the number of meetings and the right side in front, we put into one factor $A$. The number of meetings hardly changes with the temperature, so we take $A$ as constant. The equation has the name of Svante Arrhenius, after his paper of 1889 on how fast acids split cane sugar [@arrhenius1889].

::: law law:fas-arrhenius (The equation of Arrhenius) {evidence=lab:fas-n2o5 lean="none: an empirical law"}
Over a limited range of temperature, the rate constant of many reactions is
$$ k = A\,e^{-E_\mathrm{a}/RT}. $$ {#eq:fas-arrhenius}
Here $R$ is the gas constant and $T$ the temperature in kelvin. $A$ is the **pre-exponential factor**. It has the unit of $k$.
:::

The model gave us the idea, and it does not prove the law. For $\ce{N2O5}$, which has the order one, the model does not even apply. Only the measured points can say whether the law holds. So we make it a straight line.

::: derivation der:fas-arrhenius-line (The line of Arrhenius)
Take the logarithm of both sides of @eq:fas-arrhenius, with $k$ and $A$ divided by their unit:
$$ \ln k = \ln A - \frac{E_\mathrm{a}}{R}\,\frac{1}{T}. $$ {#eq:fas-arrhenius-line}
Plot $\ln k$ against $1/T$. This is a straight line with the slope $-E_\mathrm{a}/R$. And if the points of $\ln k$ lie on such a line, the exponential function takes you back to @eq:fas-arrhenius. When $E_\mathrm{a}$ is above zero, a higher $T$ makes $1/T$ smaller, so it makes $k$ larger: warm is faster.
:::

A steep line belongs to a high activation energy. @fig:fas-arrhenius-1921 is the test.

::: figure fig:fas-arrhenius-1921 {fig=p2-06-arrhenius-1921 width=0.8}
Six rate constants over a factor of 6000 lie on one line, which gives an activation energy of 103.1 ± 0.5 kJ/mol. The vertical axis is logarithmic. The point at 0 °C comes from one run with solid $\ce{N2O5}$ [@daniels1921, Table VI].
:::

Warm is on the left here, because $1/T$ is small when $T$ is large. The points lie on the line. The best line gives $E_\mathrm{a} = 103.1 \pm 0.5$ kJ/mol. For $\ln A$, with $A$ in 1/s, it gives $31.3 \pm 0.2$. The authors found 24,700 calories per mole, which is 103.3 kJ/mol. With a pencil and a table of logarithms they came to the same place as our program.

In @fig:fas-fraction-above you can move the temperature and the activation energy, and watch the tail and the line together.

::: figure fig:fas-fraction-above {fig=p2-06-fraction-above width=1 interactive=fraction-above}
The part of the meetings beyond 50 kJ/mol, by the formula. It is 1.7 in a billion at 25 °C and 3.3 at 35 °C. The tail is drawn a hundred million times enlarged.
:::

## Two temperatures are enough, nearly {#sec:fas-two-temperatures}

Often you have the rate constant at two temperatures only.

::: derivation der:fas-arrhenius-two-point (Two temperatures)
Write @eq:fas-arrhenius-line for $T_1$ and for $T_2$, and subtract. The term $\ln A$ drops out:
$$ \ln\frac{k(T_2)}{k(T_1)} = \frac{E_\mathrm{a}}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right). $$ {#eq:fas-arrhenius-two-point}
The left side is the logarithm of a ratio, so the unit of $k$ does not matter. It can be per second or per minute, as long as it is the same twice.
:::

::: lean der:fas-arrhenius-two-point
**A computer checked this.** Lean checked the straight line of @der:fas-arrhenius-line, in both directions. It checked @eq:fas-arrhenius-two-point and turned it round: two rate constants at two different temperatures give exactly one $E_\mathrm{a}$. It took @eq:fas-arrhenius as true at both temperatures, with $A$ above zero. Two points always lie on a line, so they cannot tell you whether the law holds. Only more points can.
:::

::: example ex:fas-ea-two-points (The barrier from two constants)
At 25 °C the constant is \qty{3.383e-5}{1/s}, at 35 °C it is \qty{1.347e-4}{1/s}. The logarithm of the ratio is $\ln 3.98 = 1.38$. Then
$$ E_\mathrm{a} = \frac{\const[4]{R} \times \ln(\qty{1.347e-4}{1/s} / \qty{3.383e-5}{1/s})}{1/\qty{298.15}{K} - 1/\qty{308.15}{K}} = \qty{105.5}{kJ/mol}. $$
All six points give 103.1. Two points that lie close together make a short line, and a small error in one of them tilts it.
:::

## A prediction in the dark {#sec:fas-blind-prediction}

A line through six points says little if we chose the line after we saw the points. A harder test is this one. Cover the point at 0 °C with your hand. Draw the line through the other five and extend it. Where does it say that the covered point is?

::: example ex:fas-blind-prediction (The covered point)
The line of the five warm points has $E_\mathrm{a} = 103.59$ kJ/mol and $\ln A = 31.51$, with $A$ in 1/s. At 0 °C, which is \qty{273.15}{K},
$$ \frac{E_\mathrm{a}}{R\,T} = \frac{\qty{103590}{J/mol}}{\const[4]{R} \times \qty{273.15}{K}} = \qty{45.61}{}, $$
so $\ln k = 31.51 - 45.61 = -14.10$ and $k = \qty{7.5e-7}{1/s}$. The points scatter around their line, and this makes the prediction uncertain by 8 percent.

Now take the hand away. The measured value is \qty{7.9e-7}{1/s}. It is 5 percent higher, inside the uncertainty.
:::

The nearest measured point was 25 degrees away, and the constant falls there by a factor of 43. @fig:fas-blind-prediction shows both values. One measurement needs days in ice, and the line needs a minute.

::: figure fig:fas-blind-prediction {fig=p2-06-blind-prediction width=1}
A line through the five points from 25 to 65 °C foretells $k$ at 0 °C: 7.5 × 10⁻⁷ per second, with an error of a factor 1.08. The measured value is 7.9 × 10⁻⁷ [@daniels1921].
:::

How far can you go? Not without end. The line can bend when another way of reacting takes over, or over a wide range of temperature. Volume P4 comes back to this. Inside or near the measured range the line is a good guide. Far outside it is a guess.

We can also test the link between the line and the meetings. In the crowd of discs we know the energy that a meeting needs, because we put it in: 10 kJ/mol. A line through the rate constants of the crowd gives $9.88 \pm 0.08$ kJ/mol, as in @fig:fas-collide-against-theory. So the slope does measure the energy that a meeting needs. (For this the program first divides each constant by $\sqrt{T}$, for the speed. Without this step the slope is larger by half of $RT$, about 1 kJ/mol at room temperature.)

::: figure fig:fas-collide-against-theory {fig=p2-06-collide-against-theory width=1}
The simulation `P2/collide` against the collision theory. The points are simulated, not measured. The bars are one standard error.
:::

## A hill between two valleys {#sec:fas-energy-profile}

Now draw the energy of the molecules on their way from $\ce{N2O5}$ to the products. It has to rise by the activation energy first. @fig:fas-profile-n2o5 is such an [energy profile]{.idx}. The products lie 55 kJ/mol above the start, because this reaction takes up heat (Chapter 3 of this volume shows how to compute it from a table).

::: figure fig:fas-profile-n2o5 {fig=p2-06-profile-n2o5 width=0.8}
The hill of $\ce{N2O5}$. The activation energy is from the measurements of 1921, the height of the products is from enthalpies of formation [@wagman1968, pages 61 and 62]. Only these two heights are measured; the shape of the curve is drawn.
:::

The two heights answer two questions. The top of the hill says how fast. The place of the products says how much heat goes in or out. Neither tells you the other. A reaction that gives out much heat can have a high hill and take years. Paper in air is one: it burns with much heat, and the book in your hand does not burn by itself.

## Ten degrees, twice as fast? {#sec:fas-ten-degrees}

Many books have a rule: ten degrees warmer, and a reaction goes twice as fast. For $\ce{N2O5}$ it is four times. When is the rule right?

::: example ex:fas-ten-degrees (The activation energy of a rule)
Put $k(T_2)/k(T_1) = 2$ into @eq:fas-arrhenius-two-point, with 25 and 35 °C:
$$ E_\mathrm{a} = \frac{\const[4]{R} \times \ln 2}{1/\qty{298.15}{K} - 1/\qty{308.15}{K}} = \qty{52.9}{kJ/mol}. $$
For any other activation energy the factor is another one. With the 103.1 kJ/mol of $\ce{N2O5}$ it is 3.9.
:::

So the rule is a statement about reactions with a barrier near 53 kJ/mol, and @fig:fas-ten-degrees shows the others. It is also a statement about room temperature. From 300 to 310 °C the same ten degrees do much less, because $1/T$ changes less there.

::: figure fig:fas-ten-degrees {fig=p2-06-ten-degrees width=0.8}
How much faster a reaction gets from 25 to 35 °C, by the Arrhenius equation. "Twice as fast" is true for an activation energy of 53 kJ/mol only. $\ce{N2O5}$ gets 3.9 times faster.
:::

This is why you own a refrigerator. From 20 down to 5 °C a reaction with 50 kJ/mol gets 3 times slower, and one with 80 kJ/mol gets 6 times slower. Nothing stops. It only takes longer.

::: check chk:the-line-of-arrhenius
1. Two reactions give two lines in a graph of $\ln k$ against $1/T$, one steep and one flat. Which reaction has the higher barrier? Which one gains more from ten degrees?
2. Where does the line of @eq:fas-arrhenius-line meet the vertical axis, at $1/T = 0$? Can you measure there?
3. What goes wrong when you put the temperature in degrees Celsius into $1/T$?
4. A reaction gives out much heat. What does this tell you about its rate?
:::

One thing in this section should bother you. We drew a hill for $\ce{N2O5}$ and said that a molecule has to climb it. But the equation of the reaction has two molecules on the left side, and the rate says one. Who is right?
