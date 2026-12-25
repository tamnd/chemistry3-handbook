---
title: How much control
---

People like to ask for *the* step that sets the pace. We now ask a better question. If you change one step a little, how much does the whole flow change? The answer is a number, and you can compute it for each step.

## A row of gates {#sec:trf-row-of-gates}

Take the simplest row that still behaves like a pathway. Three steps lead from a start with a fixed amount $S_0$ to an end where nothing stays. Each step is near enough to rest that its rate grows in proportion to the drop across it, and to the amount of its enzyme. We write its *resistance* as $R_i$: a gate with four times the width has a quarter of the resistance.

One flux $J$ runs through all three. So the drops are $JR_1$, $JR_2$ and $JR_3$, and together they make up the whole fall from $S_0$ to zero:
$$ J = \frac{S_0}{R_1 + R_2 + R_3}. $$ {#eq:trf-row}

The formula is that of three resistors in a row, or of three strips of paper laid end to end.

::: example ex:trf-three-gates (Three gates)
The widths are 1, 4 and 4, and the resistances 12, 3 and 3. The start stands at 180 units. What is the flux? What is it when the first gate gets twice as wide? And when the second one gets twice as wide?

*Solution.* At the start: $J = 180/(12+3+3) = 10$. First gate twice as wide: $180/(6+3+3) = 15$. Second gate twice as wide: $180/(12+1.5+3) = 10.9$.

*Check.* The second gate counts less, but not nothing. In the first change the resistance falls by 6 of 18, a third. A third less resistance gives $3/2$ of the flow.
:::

This is the answer to the question at the start of the chapter: **B**, half as much again. The narrow gate is not the only one in the row. When it opens, the other two begin to count more.

::: example ex:trf-never-more-than-three (A gate that is no gate)
Make the first gate as wide as you like. How large can the flux become?

*Solution.* The best case is $R_1 = 0$. Then $J = 180/(3+3) = 30$, three times the start. A million times as much enzyme for step 1 cannot bring more.

*Check.* With 10 times the enzyme, $R_1 = 1.2$ and $J = 180/7.2 = 25$. The first factor of ten brings most of what there is to get.
:::

::: figure fig:trf-ten-times {fig=b2-13-ten-times-the-enzyme width=1 interactive=widen-a-gate}
The flux against the amount of one enzyme, for the first gate and for the second. Each curve bends and runs towards a flat end. The dashed line is what "more enzyme, more product in proportion" would give. Computed from the row of gates.
:::

## A number for control {#sec:trf-control}

@fig:trf-ten-times has steep curves and flat ones. The steepness at the point where the cell is now is the number we want. We take it in percent, so that no unit stays.

::: definition def:trf-control-coefficient (Flux control coefficient) {lean="none: a definition; its value for the row of gates is a quotient of resistances"}
The **flux control coefficient** $C_i$ of step $i$ says by how many percent the flux changes when there is one percent more of the enzyme of this step, and nothing else is changed by hand:
$$ C_i = \frac{\text{change of } J \text{ in percent}}{\text{change of the enzyme } i \text{ in percent}} \quad \text{for a small change.} $$ {#eq:trf-control}
:::

A step with $C = 1$ has the whole control. A step with $C = 0$ has none. In our row the number is easy to find. One percent more of enzyme $i$ makes $R_i$ one percent smaller. The sum of all resistances then falls by the share that $R_i$ has in it. So
$$ C_i = \frac{R_i}{R_1 + R_2 + R_3}. $$ {#eq:trf-share}

For 12, 3 and 3 this gives 0.67, 0.17 and 0.17. The narrow gate has two thirds of the control, and the wide ones have the rest. Now open the first gate to twice its width. The shares become 0.50, 0.25 and 0.25 (@fig:trf-control-shared). Control has *moved*, although nobody touched gates 2 and 3.

::: figure fig:trf-control-shared {fig=b2-13-control-is-shared width=1}
The control of three gates, before and after the first one is opened to twice its width. The three parts fill the same bar both times. Computed.
:::

::: law law:trf-sum-of-control (The control adds up to one) {evidence=lab:trf-strips-in-a-row lean="none: for the row of gates it is a sum of shares; the general statement is not used"}
In a pathway in a steady state, in which each rate is in proportion to the amount of its enzyme, the flux control coefficients of all steps add up to 1:
$$ C_1 + C_2 + \dots + C_n = 1. $$ {#eq:trf-sum}
:::

For the row of gates you see it in @eq:trf-share: the shares of a whole add up to the whole. For other rate laws there is a shorter argument. Give the cell one percent more of *every* enzyme. Then every rate goes up by one percent at the same amounts. Nothing piles up, and the flux is one percent larger. So the effects of all enzymes together make one percent. You write the first argument out in @exr:trf-derive-sum.

Two groups found this sum in the years around 1970, each by itself: Kacser and Burns, and Heinrich and Rapoport [@wikipediametaboliccontrol2026]. Their field got the name [metabolic control analysis]{.idx}.

## Read the crowd {#sec:trf-crowd}

You cannot always count enzymes. But you can look at the amounts between the gates. Close the second gate to a quarter of its width. The resistances are now 12, 12 and 3, and the flux falls from 10 to 6.7. In front of the gate the amount *rises*, from 60 to 100. Behind it the amount *falls*, from 30 to 20 (@fig:trf-levels).

::: figure fig:trf-levels {fig=b2-13-levels-tell-the-gate width=1}
The amounts between the gates before and after gate 2 closes to a quarter of its width. Before the gate they rise, and after it they fall. Computed from the row of gates.
:::

This is how a chemist finds the gate that moved. He compares the amounts in two states of a cell and looks for the place where the sign of the change turns round. A rise of the flux with *less* in front of a gate means that this gate has opened.

## What was measured {#sec:trf-measured}

Is a real pathway like our row? Three results are worth knowing.

*The sum.* A liver extract was made to run three steps of glycolysis in a glass, and more of each enzyme was added in turn. The coefficients of the three steps added up to one [@torres1986].

*The famous step.* Baker's yeast was given 3.5 times as much phosphofructokinase, the enzyme of step 3. The rate at which it made alcohol did not change. Even seven enzymes of the lower part, all raised together, brought only 21 percent more [@morenosanchez2008]. Step 3 is far from rest, and it can be opened and closed. And still it had nearly no control in these cells.

*The liver.* In rat liver cells with 7 times as much of their enzyme for step 1, glycolysis ran 3 times as fast [@morenosanchez2008]. Here one step had much of the control. In two lines of mammalian cells the control was shared by four steps: the door for glucose, step 1, step 3 and the door for lactate. None of the lower steps had a part that counted [@tanner2018].

So the same pathway has its control in other places in other cells. The question "which step is *the* slow one" has no answer in a book. It has one for each cell, and the answer is a list of shares.

::: figure fig:trf-check-control {fig=b2-13-check-control width=1}
The flux of a row of gates against the amount of one enzyme. Three curves for three different enzymes. At the amount 1 all of them have the same flux.
:::

::: check chk:trf-control
In @fig:trf-check-control the coefficients at the amount 1 are 0.8, 0.2 and 0. (a) Which curve belongs to which number? (b) What is the largest flux that the first enzyme can give, in units of the flux now? (c) Is there a fourth step with control?
:::
