---
title: Summary
---

Is the method good? The question has no answer until somebody says what the number is for. Then it has a list of answers, and each of them needs its own test. @fig:vad-summary shows which test finds which fault.

::: figure fig:vad-summary {fig=a3-13-summary-tests width=1}
Four faults and five tests. A filled dot: the test can find the fault. An empty ring: it is not made for this fault.
:::

- *Demands come first.* A demand has a number, a sample and a condition, and one can fail it (@sec:vad-words).
- *A third:* the uncertainty should be at most a third of the distance from the limit. This is a rule of this volume (@eq:vad-third).
- *A new machine goes through three doors:* it is here, it runs, it does our work (@fig:vad-first-day). The method is tested after that.
- *A small test each morning* looks at the time, the plates, the tail and the scatter of the areas (@sec:vad-morning-test).
- *Few alarms:* four numbers with limits at two standard deviations cry on 17 of 100 good mornings (@ex:vad-false-alarm).
- *Two samples and many groups* show scatter and bias in one chart. Luck makes a round cloud, and private standards make a long one (@fig:vad-clouds).
- *The five groups* scatter by 2.2 mg/L in themselves and by 2.3 mg/L from group to group, and five are too few to be sure of the second number (@sec:vad-is-there-bias).
- *How far laboratories differ* grows when the amount gets smaller, about as in the rule of Horwitz (@eq:vad-horwitz).
- *Seven small changes in eight runs* give seven effects, and each effect uses all eight results (@law:vad-eight-runs).
- *Behind each effect hide three pairs.* The plan tells where to look twice (@sec:vad-hidden-pairs).
- *A straight line is a test of the standards.* A known addition is a test of the sample (@eq:vad-recovery).
- *A gap in a paper* does not make its number wrong. It leaves it open (@sec:vad-detective).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------ | ------------ | ------------------------------ |
| $u \le \tfrac13 \times$ distance | @eq:vad-third | our rule; the scatter is a normal curve and the bias is small |
| $T = (a+b)/(2a)$ | @eq:vad-tail | widths at a twentieth of the height, one peak with nothing under it |
| $s_\text{in} = s_D/\sqrt2$ | @eq:vad-two-samples | samples nearly alike, the same scatter for both |
| $s_\text{between}^2 = (s_T^2 - s_D^2)/4$ | @eq:vad-two-samples | a group shifts both samples by the same amount |
| $2^{1-0.5\log_{10} C}$ percent | @eq:vad-horwitz | a rule of thumb for many laboratories |
| $E = (\text{sum at plus} - \text{sum at minus})/4$ | @eq:vad-effect | eight runs, and the effects add |
| $R = (\text{with} - \text{without})/\text{added}$ | @eq:vad-recovery | the addition goes in at the start and behaves like the rest |

## What goes wrong, and what helps

| You see | The reason | What helps |
| --- | --- | --- |
| the method passed all its tests, and the customer is unhappy | nobody wrote down the question | a list of demands first |
| a peak with a long tail, a little longer each week | the column gets old | a chart of the mornings |
| the areas jump, the times stand still | the needle or the valve | rinse, look for a leak, repeat once |
| an alarm every week, and nothing is wrong | too many numbers with narrow limits | fewer numbers, wider limits |
| a long, thin cloud | each laboratory has its own standard | one standard for all |
| a round, wide cloud | the hands, the drops | practice and repeats |
| the recipe fails in another town | a switch that nobody wrote down | seven changes in eight runs |
| $R^2 = 0.9999$ and a wrong tea | a loss before the machine | a known addition at the start |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $u$ | uncertainty of the result, in the unit of the result | @eq:vad-third |
| $T$ of a peak | tail, no unit; $a$ and $b$ are the two parts of the width | @eq:vad-tail |
| $A$, $B$ | the results of one group for two samples | @law:vad-two-samples |
| $T$, $D$ | their sum and their difference | @law:vad-two-samples |
| $s_\text{in}$, $s_\text{between}$ | scatter inside a group and between groups | @eq:vad-two-samples |
| $s_R$ | scatter of different laboratories | @eq:vad-horwitz |
| $C$ | mass fraction, no unit | @eq:vad-horwitz |
| $E$ | effect of one switch | @eq:vad-effect |
| $R$ | recovery, no unit | @eq:vad-recovery |

## Six questions for tomorrow

Close the book and answer them a day from now. The section in brackets has the answer.

1. Why can the same method be good for an inspector and useless for a maker? (@sec:vad-three-people)
2. Which door is still shut when the certificate says that all tests were passed? (@sec:vad-three-doors)
3. In which direction does a weak standard move the dot of a group? (@sec:vad-one-chart)
4. Why does each effect of the eight runs use all eight results? (@sec:vad-eight-runs)
5. A change of the wavelength moved the time of a peak. Why do you not believe it? (@sec:vad-coffee)
6. When must a known addition go into the sample? (@sec:vad-known-addition)
