---
title: One flow, many steps
---

Before we ask who opens a gate, we need two numbers. The first one says how much runs along the road. The second one says how far a step is from rest.

## What flows {#sec:trf-what-flows}

A living cell takes glucose in at one end and gives pyruvate or lactate off at the other end. Between the two ends stand ten steps and nine substances. A chemist outside the cell sees only the ends. But the ends are enough to know how fast each step runs.

::: definition def:trf-flux (Flux of a pathway) {lean="none: a definition of a rate, with nothing to prove"}
The **flux of a pathway** is the amount of substance that runs through it in a unit of time. Its sign is $J$. We count it in runs of the whole road: one run of glycolysis takes one glucose.
:::

The amounts in the middle stand nearly still. This is a *steady state* (@sec:mbl-steady): each second as much of a substance is made as is used up. Then a simple count follows. What comes out of step 2 must go into step 3. If less went in, the substance between them would pile up, and the state would not be steady. So *all steps of the row carry the same flux*. The narrow ones and the wide ones run equally fast (@fig:trf-three-gates).

::: figure fig:trf-three-gates {fig=b2-13-three-gates-one-flow width=1}
Three gates of different width in a row, seen from above. Through each of them go ten balls in a minute. The narrow gate has a large crowd in front of it. An invented picture.
:::

Look at the crowd in @fig:trf-three-gates. The narrow gate lets as much through as the wide ones, because more stands in front of it. A gate shows how narrow it is by the *drop* from one side to the other. It does not show it by its speed.

::: example ex:trf-flux-from-a-product (The flux from the end of the road)
Cells stand in a closed glass with much glucose. The lactate in the liquid rises from 1.2 to 3.2 mmol/L in one hour. The amounts inside the cells do not change. What is the flux, for one litre of liquid? How often does step 8 run? The numbers are invented for this page.

*Solution.* In one hour $3.2 - 1.2 = 2.0$ mmol of lactate come out for each litre. One glucose gives two lactate. So $J = 2.0/2 = 1.0$ mmol of glucose for each litre and hour. Step 8 lies behind the split into two halves. It runs twice for one glucose, so 2.0 mmol in an hour.

*Check.* Carbon in: $1.0 \times 6 = 6$ mmol. Carbon out: $2.0 \times 3 = 6$ mmol. Nobody had to open a cell.
:::

Steady is not the same as at rest. In a closed glass at equilibrium the amounts stand still as well, but nothing runs from end to end. Teachers of biochemistry count it among five ideas without which a learner cannot go on [@loertscher2014]. A photograph of the amounts cannot tell the two apart. You must look at the flow.

## Far from rest, near to rest {#sec:trf-far-from-rest}

Now the second number. Each step has an equilibrium constant $K'$, and the cell has a quotient $Q$ for it. When the two are equal, the step is at rest, whatever enzyme is there. The Gibbs energy says how far away it is (@eq:far-gibbs-quotient). With $\Delta G^{\circ\prime} = -RT\ln K'$ you get
$$ \Delta G = RT \ln\frac{Q}{K'}. $$ {#eq:trf-distance}

So one number holds the whole distance: $Q/K'$. At 1 the step is at rest. Far below 1 it runs forward and is far from rest. Above 1 it would run backwards.

::: example ex:trf-far-from-rest (Two neighbours in a red blood cell)
In a red blood cell the amounts in mmol/L are: glucose 6-phosphate 0.083, fructose 6-phosphate 0.014, fructose 1,6-bisphosphate 0.031, ATP 1.85, ADP 0.14 [@wikipediaglycolysis2026]. The standard values are +1.67 kJ/mol for step 2 and −14.2 kJ/mol for step 3. Find $Q/K'$ for both at 37 °C, where $RT = 2.579$ kJ/mol. The standard values hold for 25 °C. We use them at 37 °C in this chapter, and this moves $\Delta G$ a little.

*Solution.* Step 2, glucose 6-phosphate → fructose 6-phosphate: $Q = 0.014/0.083 = 0.169$ and $K' = e^{-1.67/2.579} = 0.523$. So $Q/K' = 0.32$, about one third.

Step 3, fructose 6-phosphate + ATP → fructose 1,6-bisphosphate + ADP:
$$ Q = \frac{\qty{0.031}{} \times \qty{0.14}{}}{\qty{0.014}{} \times \qty{1.85}{}} = \qty{0.168}{}, \qquad K' = e^{\qty{14.2}{}/\qty{2.579}{}} = 246. $$
So $Q/K' = 0.168/246 = 6.8 \times 10^{-4}$, about 1/1500.

*Check.* With @eq:trf-distance step 2 has $2.579 \times \ln 0.32 = -2.9$ kJ/mol and step 3 has −18.8. The two quotients are the same to two digits. Only the constants differ. So $Q$ by itself says nothing about the distance.
:::

::: figure fig:trf-far-and-near {fig=b2-13-far-and-near width=1}
$Q/K'$ for the ten steps of glycolysis in a red blood cell. The axis goes in powers of ten. Three steps stand far to the left, and seven stand near 1. Computed from the data of `red-cell-steps`.
:::

@fig:trf-far-and-near shows all ten steps. Steps 1, 3 and 10 are far from rest: their quotient would have to grow by a factor of 1000 or more. The other seven stand near 1. Four of them even stand a little above 1, step 5 at 2.5. That cannot be true for a road that runs forward. The amounts were measured in many laboratories and by different methods, and some of them are not well known. @lab:trf-far-from-rest asks how large the doubt must be.

## A step on a leash {#sec:trf-leash}

What does the distance mean for the flow? An enzyme works in both directions at once. Near rest nearly as many molecules go back as go forward, and the *net* flow is the small rest. The two rates have a fixed ratio. For a step with one simple way there and back, it is
$$ \frac{\text{rate backward}}{\text{rate forward}} = \frac{Q}{K'}. $$ {#eq:trf-one-way-rates}

It follows from @eq:trf-distance and holds for a steady flow as well [@beardqian2007]. The share of the forward rate that is left as net flow is then $1 - Q/K'$ (@fig:trf-leash-of-a-step).

::: figure fig:trf-leash-of-a-step {fig=b2-13-leash-of-a-step width=1}
The share of the forward rate that remains as net flow, against $Q/K'$. Step 3 is at the left end, step 4 near rest. Computed from the rule $1 - Q/K'$.
:::

Take step 4 with $Q/K' = 0.91$. For a net flow of 10, about 111 molecules go forward and 101 come back. Now one of its products rises by a tenth, and $Q/K'$ becomes 1.00. The net flow is gone. So a step near rest hangs on a short leash: the amounts on its two sides hold it. More enzyme brings both rates up, and the amounts need to move only a little.

Step 3 has $Q/K' = 1/1500$. When its product rises by a tenth, or doubles, the way back still does not count. Nothing that lies *behind* this step can push it back. Its rate hangs on the enzyme: how much of it there is, and how far it is open. If a cell wants a valve in the road, here is a place where a valve would work.

This is a good sign, but not yet an answer. @sec:trf-measured shows a step that is far from rest and still has little control.

::: figure fig:trf-check-flow {fig=b2-13-check-flow width=1}
A road that divides. The numbers are fluxes in mmol for each litre and hour. Two of them are missing.
:::

::: check chk:trf-flow
The state in @fig:trf-check-flow is steady. (a) What flux goes from B to D? (b) Each C is cut into two E. How many mmol of E come out in an hour? (c) A friend says that the step from B to C is slow, because its flux is smaller than that of the step before. What do you answer?
:::
