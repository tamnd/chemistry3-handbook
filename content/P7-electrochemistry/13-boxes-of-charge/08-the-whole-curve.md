---
title: The whole curve
---

**A lab on paper.** You need the table below and a spreadsheet, or a calculator, graph paper and an hour.

## The question {#sec:pwr-lab-question}

You can take a curve apart in more than one order. First the step and then the rest, or first the resistance and then the rest, or all at once. Do you get the same three losses each time? And which of the numbers may you tell to other people?

A stack of ten fuel cells went through fifteen loads, down from the largest to the smallest and up again [@fensterle2026]. Each load stood for two to five minutes. The voltage is the mean of the ten cells and of both ways. In Chapter 7 you used the first ten rows for a logarithm (@lab:btv-logarithm-in-a-fuel-cell). Now you need all fifteen.

::: lab lab:pwr-where-the-volts-go (Where the volts go) {kind=data data=P7/fuel-cell-curve materials=none}

| Row | $j$, A/cm² | $U$, V | Row | $j$, A/cm² | $U$, V |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.033 | 0.8720 | 9 | 0.780 | 0.7195 |
| 2 | 0.088 | 0.8387 | 10 | 0.899 | 0.7076 |
| 3 | 0.177 | 0.8090 | 11 | 1.081 | 0.6904 |
| 4 | 0.268 | 0.7857 | 12 | 1.262 | 0.6728 |
| 5 | 0.359 | 0.7686 | 13 | 1.442 | 0.6553 |
| 6 | 0.449 | 0.7562 | 14 | 1.623 | 0.6368 |
| 7 | 0.539 | 0.7452 | 15 | 1.801 | 0.6174 |
| 8 | 0.720 | 0.7256 | | | |

**First order: the step first.**

1. Compute $\lg j$ for all rows, with $j$ in A/cm².
2. At small currents the other two losses are small. So put a straight line through the first four rows, $U$ against $\lg j$. Write down its slope $b$ in millivolts for a factor of ten, and its value $U_1$ at $\lg j = 0$.
3. Go on along this line to row 15. For each row compute what is still missing: line minus $U$.
4. Divide the missing part by $j$. If it were only a resistance, all rows would give the same number. Write down rows 6, 10 and 15.

**Second order: the resistance first.**

5. At large currents the logarithm hardly changes. So put a straight line through the last four rows, $U$ against $j$. Its slope is a resistance $R$.
6. Add $Rj$ to each voltage. Put a straight line through all fifteen new values against $\lg j$. Write down the new $b$.
7. Compute the curve $U_1 - b\lg j - Rj$ for all rows, and its misses. How large is the largest one?

**All at once.**

8. Let the spreadsheet find $U_1$, $b$ and $R$ together. It has a function for a line in two variables, here $\lg j$ and $j$. Write down the three numbers and the largest miss.
9. Now add the way of @eq:pwr-way with a ceiling that you choose. Take $j_\mathrm{lim} = 2.0$, then 2.4, 3.0 and 6.0. The new variable is $\lg j + \lg\frac{1}{1 - j/j_\mathrm{lim}}$ in the place of $\lg j$. Write down the numbers and the largest miss each time.
10. Put your results into one table: way of working, $b$, $R$, ceiling, largest miss.
:::

A test for step 2: with the first four rows you should find $b = \qty{94}{mV}$ and $U_1 = \qty{0.736}{V}$.

## The analysis

11. Between which numbers does $b$ lie in your table, and between which numbers does $R$ lie?
12. The way down and the way up differ by 0.7 mV in row 15, by 7 mV in the middle and by 14 mV in row 2. Which of your ways of working miss by less than that?
13. Which ceilings can you rule out? Is there a highest one?
14. Somebody writes: "Our fit shows that the resistance of the wall is 0.0343 ohm cm²." Which two sentences should follow?

::: figure fig:pwr-lab-order-of-the-fit {fig=p7-13-lab-order-of-the-fit width=1}
The same fifteen dots, taken apart in four ways. Each bar is the loss at 1.80 A/cm², counted down from 1.18 V. The sum is always the same, and the parts are not. Computed from [@fensterle2026].
:::

## What we found {#sec:pwr-lab-found}

Do your own work first. This is ours.

| Way of working | $b$, mV | $R$, ohm cm² | Ceiling, A/cm² | Largest miss, mV |
| --- | --- | --- | --- | --- |
| step first, four rows | 94 | 0.029 to 0.052 | none | not a constant $R$ |
| resistance first, four rows | 40 | 0.103 | none | 16 |
| all at once | 76 | 0.067 | none | 4.6 |
| all at once, with the way | 91 | 0.012 | 2.0 | 12 |
| the same | 84 | 0.034 | 2.4 | 3.2 |
| the same | 80 | 0.047 | 3.0 | 3.0 |
| the same | 76 | 0.060 | 6.0 | 4.4 |

*What stays.* The step has 76 to 84 mV for a factor of ten in all fits that are good. It is the largest loss in each of them.

*What does not stay.* The resistance runs from 0.034 to 0.067 ohm cm², and the ceiling can be anything above about 2.1. The two take the same volts from each other: what the way does not take, the wall must take.

*How to know more?* Not with a better fit. You need another experiment: a fast wave shows the resistance by itself (@sec:imp-read-the-circle), and a stream with less oxygen moves the ceiling most of all. Then the curve has one unknown less.

So a fit is an answer to a question that you asked. If two answers fit, the next step is a measurement.
