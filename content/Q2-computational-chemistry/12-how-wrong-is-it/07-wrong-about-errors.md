---
title: What people get wrong about errors
---

Two wrong ideas have had their box already, the mean error of zero (@mis:err-mean-zero) and the high correlation (@mis:err-correlation). In this section there are two more. Then we turn the question round and ask how far you can trust an error.

## The judge is only human {#sec:err-judge-human}

::: misconception mis:err-always-right (The measurement is always right)
"Nature cannot be wrong, so if the calculation does not agree with the measurement, the calculation is wrong." The first half is true. But a table is not nature. Between nature and the table stand an apparatus, a person, a paper, a unit, a short name and a copy. In @sec:err-one-line a name was read wrongly, and in @sec:err-hydrogen the apparatus was not good enough. F3 calls the distance to the true value the error of a *measurement* (@def:val-error), and it is there for the judge as well. We expect this idea, because school uses the word "true value" for the number in the book. We have no study with this group of readers.
:::

The other wrong idea is the opposite one, and it does more harm.

::: misconception mis:err-throw-away (A point that does not fit goes away)
"One molecule is far off, so something was wrong with it. I leave it out." It sounds like care. But the point far off is the most useful one of the list. It is a poor method, a poor reference, another quantity or another molecule (@sec:err-four-ways), and each of the four is worth knowing. If you find the reason, write it down and repair the line. If you do not find it, the point stays, and you say so. F3 has the rule for readings (@sec:odd-rule-first), and it is the same here. We expect the error from everybody who has to hand in a graph tomorrow.
:::

::: figure fig:err-throw-away {fig=q2-12-error-throw-away width=1}
What happens to the mean absolute error of our list if the worst molecules are thrown away one after the other. After 25 of 74 it has fallen from 3.0 to 1.7 kJ/mol, and the program is the same as before.
:::

@fig:err-throw-away shows how easy it is. Nobody has to invent a number. It is enough to be strict with the points that one does not like. After 15 of 74 the mean absolute error is 2.2 kJ/mol, and the mean error has gone from 1.3 to 0.3. Of these 15, fourteen are alcohols. So the shorter list says that the method is good, and it will be wrong by 6 kJ/mol for the next alcohol.

## The error of the error {#sec:err-how-far}

How far can you trust the numbers of this chapter? Less than their digits say, for three reasons.

*The list is small.* The mean absolute error comes from a few cases. For 15 molecules it is uncertain by about a fifth of itself (@sec:err-how-many).

*Nobody drew the list by lot.* Every formula with an $n$ in it assumes that the molecules came out of a bag. Real lists were made from what people had measured, and people measure what is easy to buy, not too heavy and not too strange. So the list has too many simple molecules. An error from it is more likely too small than too large.

*The judge has a bar as well.* For 67 of our 74 molecules the file gives an uncertainty of 2.5 kJ/mol for the measured value. The program is wrong by 0.5 kJ/mol for benzene and its chains. That is much better than the bar of the judge, so we cannot say that it is *that* good. We can only say that the table does not catch it.

::: figure fig:err-how-far {fig=q2-12-how-far-to-trust-an-error width=1}
The mean absolute error of each kind with the range that 95 of 100 new lists would give. Below the dashed line, at 2.5 kJ/mol, the uncertainty of most measured values is larger than the error itself.
:::

So write an error with one or two digits. "About 3 kJ/mol, from 74 small neutral molecules" is a good sentence. "2.98 kJ/mol" is a number with two digits of luck.
