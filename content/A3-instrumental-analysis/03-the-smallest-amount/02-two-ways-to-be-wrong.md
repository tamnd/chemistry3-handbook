---
title: Two Ways to Be Wrong
---

## A little looks like nothing {#sec:det-little}

Now put a trace of manganese into the pure water, 1.0 µg in a litre. Our instrument gives 4 counts more for each µg/L. So the readings of this glass have their middle at 44. They scatter as before, by 2.

What will the instrument say? Mostly something between 42 and 46, and sometimes 41 or 47. Now remember the hill of the blanks around 40. The two hills overlap, and a reading of 42 can come from either glass (@fig:det-two-hills).

::: figure fig:det-two-hills {fig=a3-03-two-hills width=1 interactive=move-the-line}
Left, the hill of the blanks. Right, the hill of a glass with 1.0 µg/L. The line is at 43.3 counts. Hatched: clean glasses that are called a signal. Dotted: glasses with manganese that are called nothing. On the web you move the line, change the amount, and take the mean of several readings. A model.
:::

The line makes a mistake on each side. The two have names, and you know them from A1 (@sec:cal-two-errors). A *false alarm* is a clean glass that is called a signal. A *miss* is a glass with manganese that is called nothing. For our line and our trace they have these sizes: 5 percent of false alarms, and 36 percent of misses.

Thirty-six percent! The rule sounded so strict. It was strict on one side only, because we made it by looking at the blanks. Nobody had asked it about the misses.

## Move the line {#sec:det-move-line}

Can you move the line to a better place? Try it with the same two glasses:

| Line, counts | False alarms among 1000 clean glasses | Misses among 1000 glasses with 1.0 µg/L |
| ---: | ---: | ---: |
| 40.0 | 500 | 23 |
| 42.0 | 159 | 159 |
| 43.3 | 50 | 361 |
| 44.0 | 23 | 500 |
| 46.0 | 1 | 841 |

Down the table one column falls and the other one rises. No line in the world makes both small, as long as the hills stand where they stand. **If you move the line, you do not remove mistakes. You trade them.**

What does help? Pull the hills apart, or make them narrow. For the first you need more substance, or an instrument with a steeper line. For the second you need less noise, and you know a way: take the mean of several readings (@law:sca-mean-of-many). In the web edition you can do it in @fig:det-two-hills. With the mean of nine readings the scatter falls from 2 to 0.67. Now put the line at 42, halfway between the hills. One clean glass in 740 gives an alarm, and one glass with manganese in 740 is missed.

## Which mistake is worse? {#sec:det-which-is-worse}

The table does not tell you where the line belongs. It cannot, because this is no question of chemistry.

Think of a smoke alarm in a kitchen. One is so sensitive that it cries at every slice of toast. After a week somebody takes the battery out. The other one is so calm that it sleeps while the curtain burns (@fig:det-smoke). Both have the same detector inside. Only the line is different.

::: figure fig:det-smoke {fig=a3-03-smoke-alarm width=1}
Two alarms with the same detector. The left one has its line too low, and the right one too high.
:::

Which line is right? It depends on what a mistake costs and on who pays. A nurse who looks for a rare disease of babies puts the line low. A false alarm costs a second test, and a miss may cost a life. A laboratory that will close a bakery because of its result puts the line high, and it measures again before it says a word.

::: figure fig:det-four-fields {fig=a3-03-two-mistakes-table width=0.9}
Two things can be true, and two things can be said. That makes four fields, and two of them are mistakes.
:::

Two of the four fields in @fig:det-four-fields are right answers. Notice that you never know in which field you stand. You know the row, what you have said. The column is what you wanted to find out.

::: check
Four stories are told in @fig:det-check-mistake. Which of them are false alarms, and which are misses? Is there one that is neither?

::: figure fig:det-check-mistake {fig=a3-03-check-which-mistake width=1}
Four stories, each with what is there and what is said.
:::

::: answer
A is a false alarm: there was no iron, and iron was reported. B is a miss: there is salt in the soup, and the cook says there is none. C is a miss, too. The strip did not turn, but the caffeine is in the cup. D is neither. There is copper, and the laboratory found it. That the value is not the best one is a different kind of mistake, and it belongs to the calibration.
:::
:::

## The sample that sits on the line {#sec:det-on-the-line}

How much manganese must be in the glass so that you find it? The first guess of nearly everybody is this: as much as the line stands for. The line stands 3.3 counts above the blank. This is as much as $3.29/4 = 0.82$ µg/L. So the instrument finds 0.82 µg/L.

::: example ex:det-half-at-the-line (A glass with 0.82 µg/L)
A glass has exactly 0.82 µg/L of manganese. How often do you find it?

Its readings have their middle at $40 + 4 \times 0.82 = 43.3$. This is the line. A bell is the same on both sides of its middle, so half of the readings are above the line and half of them are below (@fig:det-on-the-line).

*You find it in one of two cases.* You could also throw a coin and leave the instrument switched off.

*Is it sensible?* For less than 0.82 µg/L it is worse than a coin, and for more it is better. Nothing special happens at the line. It is a place on a smooth slope.
:::

::: figure fig:det-on-the-line {fig=a3-03-sample-on-the-line width=1}
The glass with 0.82 µg/L. The middle of its hill stands on the line, and half of the hill is missed. A model.
:::

So the line answers one question: *when do I say that there is something?* The other question is: *how much must be there so that I hardly ever miss it?* It needs a second number, and this second number is the one that belongs into a report.

## Twice the line {#sec:det-twice}

Let us allow 5 percent of misses, just as we allowed 5 percent of false alarms. Then the hill of the sample must stand so far to the right that only 5 percent of it lie below the line.

::: derivation der:det-two-times (Why the limit stands twice as high as the line) {lean="none: two shares of the bell curve and one sum"}
Measure all heights from the mean of the blanks.

**The line.** It cuts 5 percent from the upper end of the hill of the blanks. So it stands $1.645\,s$ above the middle of this hill.

**The sample.** The line shall cut 5 percent from the *lower* end of the hill of the sample. So the middle of this hill stands $1.645\,s$ above the line. Here we have used that both hills are equally wide. This is fair for a trace, because there is hardly more light or more noise than in the blank.

**Together,** the middle of the sample stands at
$$ 1.645\,s + 1.645\,s = 3.29\,s $$
above the blank. One 1.645 pays for the false alarms and the other one for the misses.
:::

::: law law:det-limit (The signal that is seldom missed) {evidence=fig:det-two-hills lean="none: a rule that people chose; the factor is a number from the bell curve"}
Let the line stand at the critical level of @law:det-critical-level, and let the readings of the sample scatter as much as the blanks. Then a sample whose true signal stands
$$ 3.29\,s_\mathrm{B} $$ {#eq:det-limit}
above the mean of the blanks is missed in 5 percent of the cases.
:::

Now you know where the "three times the scatter" comes from that you find in so many books, and the 3.3 of the guide for medicines [@fdaq2r22024]. It is a round 3.29. But be careful. Some people take three times the scatter as the *line* and not as the *limit*, and so does A1 (@eq:cal-limit). They get 0.1 percent of false alarms and 50 percent of misses for a sample at their limit. The number is nearly the same and it means something else.

| Name | In our model | What it is for |
| --- | --- | --- |
| Critical level | 3.3 counts above the blank, as much as 0.82 µg/L | You compare a *reading* with it and decide: signal or no signal. |
| Detection limit | 6.6 counts above the blank, as much as 1.6 µg/L | You *promise* with it: if there were as much as this, we would have seen it. |

Learn the two as a pair. The first one is a judge, and it looks at what has been read. The second one is a promise, and it speaks of what could be in the glass.

::: check
A colleague says: "The detection limit of our method is 1.6 µg/L. This sample gave 1.1 µg/L, and that is below the limit. So we have found nothing." What is wrong?

::: answer
She compared the reading with the promise and not with the judge. The line stands at 0.82 µg/L, and 1.1 lies above it. By the rule there *is* a signal, with 5 percent of false alarms. The detection limit is no line for readings. A glass with 1.1 µg/L gives a signal more often than not.
:::
:::
