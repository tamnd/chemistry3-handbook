---
title: Two Numbers Decide
---

## Where it is, and where it would rest {#sec:fre-two-numbers}

You are on a road and want to know in which direction to walk. One number does not help. "The house is at kilometre 34" says nothing, as long as you do not know where *you* are. You need two numbers. It is the same for a reaction. One number says where the mixture is, and the other one says where it would rest.

The second number is the equilibrium constant. For the first one we have the reaction quotient of @def:far-quotient. In the study of cells it has a name of its own.

::: definition def:fre-mass-action-ratio (Mass action ratio) {lean="none: a definition, with nothing to prove"}
The **mass action ratio** $Q$ of a step is its reaction quotient, computed with the concentrations that are measured in a cell. Water and the hydrogen ion are left out of it.
:::

Why these two are left out is the subject of the next section. Take glucose 6-phosphate and fructose 6-phosphate. In a red blood cell there is 0.083 mmol/L of the first and 0.014 mmol/L of the second [@wikipediaglycolysis2026]. So

$$ Q = \frac{[\text{fructose 6-phosphate}]}{[\text{glucose 6-phosphate}]} = \frac{\qty{0.014}{}}{\qty{0.083}{}} = \qty{0.17}{}. $$

And where would the mixture rest? The table has +1.67 kJ/mol, and @eq:far-gibbs-constant turns this into a constant of 0.51. The two numbers are drawn in @fig:fre-where-is-it. The mixture stands on the left of its resting place. So it moves to the right, and that means: forward.

::: figure fig:fre-where-is-it {fig=b2-02-where-is-the-mixture width=1}
$Q$ and $K'$ of one step on one line. Each mark is ten times the one before. The mixture of the cell stands on the left of the place of rest. $Q$ is from measured concentrations in a red blood cell, and $K'$ is computed. Data: Wikipedia, "Glycolysis" [@wikipediaglycolysis2026], CC BY-SA 4.0. We computed the ratio.
:::

Did you notice that we have not used the word "uphill"? The sign of +1.67 told us one thing only: the resting place lies below 1. It did not tell us which way to go.

## The distance as an energy {#sec:fre-distance}

You know the equation for a mixture that is not at rest. With the names of this volume it is

$$ \Delta G = \Delta G^{\circ\prime} + RT\ln Q. $$ {#eq:fre-real-gibbs}

At rest $\Delta G$ is zero and $Q$ is $K'$, so $\Delta G^{\circ\prime} = -RT\ln K'$. Put this into the first equation. The two logarithms join, and the standard value is gone.

:::: law law:fre-distance-from-rest (The distance from rest) {evidence=lab:fre-ten-steps-first-look lean="none: it is the equation of P2 in another form"}
A step in a cell runs in the direction in which its mass action ratio comes nearer to its equilibrium constant. The Gibbs energy of one mole is the distance between the two, on a scale of logarithms:

$$ \Delta G = RT\ln\frac{Q}{K'}. $$ {#eq:fre-distance}
::::

This is the form to keep in your head. If $Q$ is smaller than $K'$, the logarithm is negative, and the step runs forward. If $Q$ is larger, it runs backward. If they are equal, nothing moves on the whole. And the standard value? It has done its work when you know $K'$.

::: example ex:fre-one-third (One third in the flask, one seventh in the cell)
The step from glucose 6-phosphate to fructose 6-phosphate has $\Delta G^{\circ\prime} = +1.67$ kJ/mol. Where does it rest in a flask at 25 °C? How large is $\Delta G$ in the red blood cell at 37 °C?

*In the flask.* $RT = 2.479$ kJ/mol, so the constant is $e^{-1.67/2.479} = 0.51$. With $x$ for the share of the product, $x/(1-x) = 0.51$, and this gives $x = 0.51/1.51 = 0.34$. It is one third.

*In the cell.* $RT = 2.579$ kJ/mol at 37 °C, and
$$ \Delta G = \qty{1.67}{} + \qty{2.579}{} \times \ln \qty{0.169}{} = \qty{1.67}{} - \qty{4.59}{} = \qty{-2.9}{kJ/mol}. $$
The step runs forward. The share of the product is $0.014/0.097 = 0.14$, which is one seventh.

*How sure?* We used a standard value of 25 °C at 37 °C, as almost everybody does. And the concentrations have a doubt that nobody has printed. @sec:fre-true-numbers comes back to this.
:::

So the cell is not better than the flask at climbing. It never climbs. It holds the mixture at one seventh, and from there the way to one third goes down. @fig:fre-hill shows this for three mixtures of one reaction. The table draws the hill for the middle one only, where both substances have the same concentration.

::: figure fig:fre-hill {fig=b2-02-standard-and-real-hill width=1}
One reaction with +1.67 kJ/mol in the table, and three mixtures at 37 °C. Left: little product, and the slope goes down. Middle: as much product as start, and the slope is the one of the table. Right: much product, and it is steeper still. Computed.
:::

::: figure fig:fre-slide {fig=b2-02-standard-and-real-hill interactive=slope-of-a-mixture width=1}
Choose the share of the product and the standard value. Search for the mixture in which nothing moves. Then make the standard value larger, and search again.
:::

## Ten times is always the same step {#sec:fre-ten-times}

A logarithm turns factors into steps. This gives you a rule that works without a calculator.

::: example ex:fre-ten-times (What a factor of ten is worth)
$RT\ln 10 = 2.579 \times 2.303 = 5.94$ kJ/mol at 37 °C, and 5.71 kJ/mol at 25 °C. So each time that $Q$ gets ten times smaller, $\Delta G$ falls by 5.94 kJ/mol, wherever you start.

*Use it.* A step has +12 kJ/mol. Two factors of ten bring it to zero, so $Q$ must be below about 0.01. A step with −30 kJ/mol would need five factors of ten in the wrong direction before it turns.
:::

Remember the 6. It is the most useful number of this chapter. In a cell the concentrations go from less than a thousandth of a millimole in a litre to some tens of millimoles, and this gives room for factors of a hundred or a thousand. So a cell can turn over a hill of 10 or 15 kJ/mol by its mixture. It cannot do this with 40.

And one more warning. The energy says *which way*, and it says nothing about *how fast*. Without the enzyme our sugar would stay what it is for years, although it stands on a slope. The enzyme opens the road in both directions and moves no resting place (@sec:cou-not-coupled).

::: check chk:fre-which-way
@fig:fre-check-way has three steps, A, B and C. For each one a disc shows $Q$, and a bar shows $K'$.

1. Which way does each step run?
2. Which one has the largest distance? How large is its $\Delta G$ at 37 °C, about?
3. Which steps have a positive standard value? Does this agree with your answer to question 1?
:::

::: figure fig:fre-check-way {fig=b2-02-check-which-way width=1}
For @chk:fre-which-way. Three steps on one scale of logarithms. The numbers are invented.
:::
