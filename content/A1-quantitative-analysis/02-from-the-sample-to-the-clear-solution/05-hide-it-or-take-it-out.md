---
title: Hide It or Take It Out
---

Everything is in the solution now: the analyte, and all the others. You ask a question by adding a partner that reacts with the analyte, or by sending light through it. Who answers?

## Two answer, one was asked {#sec:sep-two-answer}

A mineral water holds calcium and magnesium. You want to know the calcium, and Chapter 7 will give you a partner that grips a calcium ion and holds it. It is an excellent partner. But it grips a magnesium ion as well (@fig:sep-two-answer).

::: figure fig:sep-two-answer {fig=a1-02-two-answer-one-asks width=1}
The partner looks for calcium and takes magnesium too. The amount of the partner cannot tell the two apart.
:::

::: definition def:sep-interference (Interference) {lean="none: a definition, with nothing to prove"}
An **interference** is a change of the result by something in the sample that is not the analyte. It can answer in place of the analyte, or it can make the analyte answer more weakly or more strongly.
:::

Suppose that the water has 2.0 mmol/L of calcium and 0.8 mmol/L of magnesium. The partner reports 2.8. That is 40 percent too much, and a second and a third measurement will report 2.8 again. An interference is steady. It has excellent manners, and this makes it dangerous.

One can write it with a weight for each. If the method sees a unit of the neighbour with the sensitivity $k_\text{I}$ and a unit of the analyte with $k_\text{A}$, the signal is
$$ S = k_\text{A} c_\text{A} + k_\text{I} c_\text{I} . $$ {#eq:sep-signal}
Three numbers decide how bad it is: how strongly the neighbour answers, how much of it there is, and how much analyte. A weak answer from a crowd can drown one clear voice. In sea water with a trace of iron, the crowd is always louder.

There are three ways out. You can find a question that only the analyte answers. You can stop the neighbour's mouth. Or you can send it out of the room.

## Hide the neighbour {#sec:sep-masking}

Iron is in a solution together with aluminium, and the partner takes both. Now fluoride ions come in. They sit down round the aluminium, up to six of them, and hold it so well that the partner finds no place any more (@fig:sep-mask). The aluminium is still in the glass. It has only stopped answering. Fluoride binds iron(III) as well, but a good partner binds the iron more strongly still, and takes it back.

::: figure fig:sep-mask {fig=a1-02-mask-over-aluminium width=1}
(a) The partner would take both metals. (b) With fluoride, the aluminium ion has a ring round it. The partner cannot open this ring, so only the iron answers. (c) The ion $\ce{AlF6^3-}$, with one fluoride at each of its six corners. Fluorides are poisonous.
:::

::: definition def:sep-masking (Masking) {lean="none: a definition, with nothing to prove"}
**Masking** is to bind a neighbour in the solution so strongly that it no longer answers. It stays in the solution. The substance that binds it is the *mask*.
:::

This one is a real case from a textbook: fluoride hides aluminium and leaves the iron in solution [@harveyac21prep, Section 7.6]. Tables of masks fill whole pages. Ammonia, thiosulfate, tartrate and oxalate are on them, each with a list of the metals that it holds.

A word on the danger. Fluorides are poisonous when they are swallowed [@pubchem2026], and together with an acid they make hydrofluoric acid. This acid is one of the worst substances in any laboratory, because it goes through the skin and harms the body deep inside [@pubchem2026]. A laboratory that uses fluoride as a mask has rules for it that are written down, and trained people. At home a mask of this kind has no place, and no lab of this book uses one.

A good mask has to pass two tests. It must hold the neighbour *more strongly* than the partner does. And it must hold the *analyte* less strongly than the partner does. Oxalate fails the second one here, because it hides aluminium and iron alike. A mask that hides both is a curtain in front of the whole stage. Chapter 7 puts numbers to "more strongly".

## Take it out {#sec:sep-take-out}

The other way is a real separation. One of the two leaves the solution, or moves to another liquid, or stays on a column. For the mineral water there is an old and simple one. When the water is made strongly basic, magnesium falls out as its hydroxide, and most of the calcium stays dissolved. Then only calcium answers. Chapter 7 does this sum.

@fig:sep-mask-or-remove puts the two ways side by side.

::: figure fig:sep-mask-or-remove {fig=a1-02-mask-or-remove width=1}
Two ways to a quiet neighbour. A mask is quick and loses nothing, but it must exist. A separation always works somehow, and it has all the losses of this chapter.
:::

A separation has a recovery for each of the two, and you want them to be far apart: near 100 percent for the analyte and near 0 for the neighbour.

::: example ex:sep-two-recoveries (Two errors that shake hands)
A sample holds equal amounts of iron and aluminium, and the method sees both alike. A separation lets 97 percent of the iron pass, and also 2 percent of the aluminium. (Invented numbers.) How wrong is the result?

The iron that is lost makes the result 3 percent too low. The aluminium that came along makes it 2 percent too high. So the result is 1 percent too low.
:::

One percent looks good. But it is not a good method. It is a method with two errors that happen to have different signs. If the next sample has three times as much aluminium, the second error is 6 percent, and the result is 3 percent too *high*. Nothing on the bench has changed.

So a test with a single sample is not enough. A method is tested with samples that have different amounts of the neighbour. If the result moves with the neighbour, you have found an interference, even when you do not know what it is.

## Is anything left to do? {#sec:sep-nothing}

Often the best way is to change nothing in the glass and to ask a better question. In the certificate of @fig:qst-one-report, the detector sees calcium by a colour of light that only calcium has. It needs no mask. Good instruments have made many separations unnecessary. They have not made the opening unnecessary: no instrument sees what is still on the filter.

::: check chk:sep-who-interferes
1. @fig:sep-check-who has three pairs. In which of them does the neighbour answer? What would you do about it?
2. Is a filter that holds back sand a mask or a separation?
3. A result does not change when more of the mask is added. What does this tell you?
:::

::: figure fig:sep-check-who {fig=a1-02-check-who-interferes width=1}
For the check. An analyte, its neighbour, and how the method asks.
:::
