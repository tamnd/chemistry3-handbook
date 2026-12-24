---
title: Before anybody builds it
---

A cell is on the table, and only on paper. At the left platinum with hydrogen of 1 atm, at the right silver with a coat of silver chloride. Both will stand in hydrochloric acid of 0.01 mol/kg, at 25 °C. Nobody has filled it yet. Can you write the number of the meter on the paper, with all its digits?

## Two borders, one acid {#sec:nst-two-borders}

Go from border to border, as in the staircase of Chapter 2.

*Left.* Hydrogen gives electrons and becomes $\ce{H+}$. The potential of this electrode is $0 + \frac{RT}{F}\ln a(\ce{H+})$. Thin acid makes it *more negative*.

*Right.* Silver chloride takes electrons and lets chloride go. The product is under the logarithm, so the potential is $E^\circ - \frac{RT}{F}\ln a(\ce{Cl-})$. Thin acid makes it *more positive*.

::: figure fig:nst-two-borders {fig=p7-05-two-borders width=1}
The two electrodes in the same acid, ten times thinner from the left picture to the right one. The left metal sinks and the right metal rises. The gap between them grows twice. The potentials are computed for 0.1 and 0.01 mol/kg, with a cloud of 0.50 nm.
:::

The two electrodes walk away from each other. So this cell counts each factor of ten twice.

::: derivation der:nst-common-cell (The voltage of a cell with one acid) {lean="none: two uses of the law of Nernst and one rule for logarithms"}
*Subtract.* Right minus left, by @law:nst-one-electrode:
$$ E = E^\circ - \frac{RT}{F}\ln a(\ce{Cl-}) - \frac{RT}{F}\ln a(\ce{H+}) = E^\circ - \frac{RT}{F}\ln\bigl[a(\ce{H+})\,a(\ce{Cl-})\bigr]. $$

*One acid.* Each of the two ions has the molality $m$. The product of their activities is $(\gamma_\pm m/m^\circ)^2$, and $m^\circ$ is 1 mol/kg.

*Result.*
$$ E = E^\circ - \frac{2RT}{F}\ln\frac{m}{m^\circ} - \frac{2RT}{F}\ln\gamma_\pm. $$ {#eq:nst-common-cell}
:::

You met this line as @eq:com-cell, and there it came without a reason. Look at what the subtraction did for us. The activity of the hydrogen ion by itself is a number that nobody can measure, and so is that of chloride. In the cell only their *product* appears. This cell never asks the question that has no answer.

It has no junction between two liquids either. So nothing is left that we do not know, if somebody tells us $E^\circ$ and $\gamma_\pm$.

Now you can answer the question of the opening page. From 0.1 to 0.01 mol/kg each border gives a little less than 59 mV, and they add up. The meter goes from 0.352 to 0.464 V. The answer was D. If you took C, you had the right factor and forgot one of two borders. If you took B, you thought of a real case: two electrodes that *both* take or both give the same ion. Then the acid does cancel, and @fig:nst-check-how-steep has one.

## Write the number down {#sec:nst-write-it-down}

Two inputs are missing. For $E^\circ$ we take 222.34 mV [@bates1954], and the next section shows where it comes from. For $\gamma_\pm$ we take the law with a size, $a = \qty{0.50}{nm}$. We did not fit this size to the cell. It is the middling size that Chapter 3 used for all salts, before we looked at one voltage.

::: example ex:nst-predict (A voltage on paper)
What does the cell show with 0.0100 mol/kg at 25 °C?

*The amount.* $-2 \times 25.693 \times \ln 0.0100 = \qty{236.64}{mV}$. Without any cloud the cell has $222.34 + 236.64 = \qty{458.98}{mV}$.

*The cloud.* $\ln\gamma_\pm = -1.175 \times 0.1000/(1 + 3.28\times0.50\times0.1000) = -0.1009$. This adds $2\times25.693\times0.1009 = \qty{5.19}{mV}$.

*On the paper.* $\qty{464.17}{mV}$. Write it down before you read on.

*In the laboratory.* 464.12 mV [@bates1954].
:::

Five hundredths of a millivolt. The test is not free yet, because $E^\circ$ comes from the same page. @sec:nst-seventy-seven repeats it with the top row only.

::: figure fig:nst-prediction-first {fig=p7-05-prediction-first width=1}
The prediction, before the points. The voltage of the cell at 25 °C against the molality. Three theories: no cloud, the limiting law, and a cloud with a size of 0.50 nm. Computed.
:::

::: figure fig:nst-then-the-points {fig=p7-05-then-the-points width=1}
Now the points. Top: the eight measured voltages over the same curves. Bottom: prediction minus measurement, in millivolts. The grey band is 1 mV to each side. Data from [@bates1954].
:::

In the top picture all theories look good. A scale from 0.3 to 0.6 V hides an error of 5 mV, as a map of a country hides a street. So always draw what is left, too.

## Four theories in millivolts {#sec:nst-four-theories}

| $m$, mol/kg | measured, mV | no cloud | limiting law | size 0.50 nm | Davies |
| --- | --- | --- | --- | --- | --- |
| 0.001 | 579.09 | −1.79 | 0.11 | 0.02 | 0.03 |
| 0.002 | 544.18 | −2.50 | 0.20 | 0.01 | 0.04 |
| 0.005 | 498.40 | −3.81 | 0.46 | 0.02 | 0.08 |
| 0.01 | 464.12 | −5.14 | 0.89 | 0.04 | 0.15 |
| 0.02 | 430.19 | −6.83 | 1.71 | 0.10 | 0.27 |
| 0.05 | 385.79 | −9.51 | 3.98 | 0.36 | 0.59 |
| 0.07 | 369.57 | −10.58 | 5.38 | 0.55 | 0.75 |
| 0.1 | 352.33 | −11.67 | 7.41 | 0.89 | 0.99 |

The last four columns are prediction minus measurement, in millivolts at 25 °C. Read the table by asking for one millivolt. *Without a cloud* you never get there: even 0.001 mol/kg is off by 1.8 mV. The *limiting law* is good up to 0.01 mol/kg. The *size* and the rule of *Davies* hold up to 0.1. These borders are worth keeping. They belong to a salt with single charges, and for ions with two or three charges they come much earlier.

One line of the table deserves a second look. The limiting law is wrong on the other side than no cloud. It pays too much. So its error at 0.1 mol/kg, 7.4 mV, is not much better than the 11.7 mV without a theory. A correction that is used outside its region can do as much harm as none.

## Where did the numbers come from? {#sec:nst-seventy-seven}

Now play it for the whole page. The top row gives one voltage for each temperature. Put it into @eq:nst-common-cell, and $E^\circ$ is the only unknown. Then the same line gives the other seven rows. The constants of the cloud come from the permittivity and the density of clean water at each temperature [@iapws2011]. @lab:nst-within-a-millivolt lets you do some of it by hand.

::: figure fig:nst-choose-the-size {fig=p7-05-choose-the-size width=0.92}
How many of the 77 hidden voltages come within 1 mV, for each size of the ions. Zero is the limiting law. With 0.50 nm it is 76. From 0.55 to 0.60 nm it is all of them. Computed from [@bates1954].
:::

Did we cheat with the size? If you may choose $a$ after a look at the page, you take 0.55 nm and get all 77. We took 0.50 nm, as in Chapter 3. With the size of table salt, 0.47 nm, it would be 69. So the size matters a little, and most of the page does not need it: with *no* size 29 numbers are already within a millivolt.

So 88 voltages are 11 voltages, one law and some facts about water. That is what a law is good for. It does not add numbers to a page. It takes away those that you do not need.

And again the honest line: the authors smoothed the page. They fitted each temperature with a law of the cloud, and printed the smooth values [@bates1954]. A page with raw readings would be rougher. Cells that they measured twice differed by 0.18 mV in the mean, and that is less than the millivolt we asked for.

::: figure fig:nst-check-how-steep {fig=p7-05-check-how-steep width=0.92}
For questions 1 and 2. The voltage of four cells against the logarithm of the concentration of one solution. The heights are shifted so that the lines do not cross. No clouds. Computed from the law.
:::

::: check chk:before-anybody-builds-it
1. In which line of @fig:nst-check-how-steep do both electrodes push the same way, with one electron each? Which one is a cell where only a copper electrode stands in the solution that changes?
2. A fuel cell has hydrogen on one side and oxygen on the other, in the same acid. The one gives $\ce{H+}$ and the other takes it. Which line is this?
3. You fill the cell of this section with acid of 0.0101 instead of 0.0100 mol/kg. By how much does the voltage change?
4. The prediction for 0.01 mol/kg was good to 0.05 mV. Does this show that the ions keep 0.50 nm apart?
:::
