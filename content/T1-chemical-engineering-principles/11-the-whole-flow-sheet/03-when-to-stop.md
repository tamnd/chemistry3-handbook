---
title: When may you stop?
---

You wait for a friend. Every minute she sends a message: "I am 10 metres nearer than in my last message." After an hour she writes: "I am 5 metres nearer." The messages say less and less. Is she nearly here?

You cannot know. Perhaps she is at the door. Perhaps she is still in the next town, and she is walking slowly.

With a table of rounds it is the same. The numbers move by 50, then by 5, then by half a mole. At some time you lose your patience and say "good enough". But the number that you see is the *change*. The number that you want is the *error that is left*.

## The same change, and two errors {#sec:wfs-same-change}

Go back to round 20 of our loop. There the reactants change by 0.69 mol, and the argon changes by 0.60 mol. If you look at the changes only, both seem to be nearly at the end, and the argon even nearer. Now look at what is left. For the reactants 2.4 mol are missing. For the argon it is 23.5 mol.

::: figure fig:wfs-error-left-against-change {fig=t1-11-error-left-against-change width=1}
In round 20 both streams change by about the same amount. The error that is left is ten times as large for the argon.
:::

How can the same small step mean two such different things (@fig:wfs-error-left-against-change)? The reactants take *large* steps, so when their steps have become small, the way is nearly over. The argon takes small steps from the first round on. For the argon a small step says nothing.

So you must not ask how small the step is. You must ask how fast the steps get smaller.

::: figure fig:wfs-equal-ratios {fig=t1-11-equal-ratios width=1}
What is still missing in each round, on a scale where each line means ten times less. A constant factor gives a straight line, and the slope tells you how long you have to wait.
:::

In @fig:wfs-equal-ratios each stream has a straight line. The error of the reactants falls to a tenth in about 9 rounds, and the error of the argon needs 91 rounds for the same. The lines never bend. If you know two points, you know the rest.

## What is left {#sec:wfs-what-is-left}

But you do not know the error. If you knew it, you would be at the end. You know only the changes. Here is a little law that makes the one from the other.

::: theorem thm:wfs-rest (What is left after the last change) {lean="none: the text finds it with two lines of algebra, and a problem of this chapter finds it once more as a sum"}
In each round the error becomes $s$ times what it was, with $0 < s < 1$. The last round has changed the number by $d$. Then the error that is left is
$$ \text{left} = \frac{s}{1 - s}\; d . $$ {#eq:wfs-rest}
:::

Where does it come from? Call the error before the last round $e$. After the round it is $s e$. So the round has taken away $d = e - s e = (1 - s)\,e$. What is left is $s e$, and this is $s/(1 - s)$ times $d$.

And how do you find $s$? It is in your table as well. When the errors shrink by the factor $s$, the changes shrink by the same factor. So divide the last change by the one before it.

| $s$ | $s/(1 - s)$ | Rounds until 1 percent of the first error is left |
| ---: | ---: | ---: |
| 0.5 | 1 | 7 |
| 0.7 | 2.3 | 13 |
| 0.78 | 3.5 | 19 |
| 0.9 | 9 | 44 |
| 0.975 | 39 | 182 |

With $s = 0.5$ you have an easy life: what is left is as much as the last step. With 0.975 it is 39 times the last step.

::: example ex:wfs-rest (Half a mole of change)
*The question.* You go round and see that the argon has changed by 0.500 mol in the last round. In the round before it was 0.513 mol. How much is still missing?

*Find the factor.* $s = 0.500/0.513 = 0.975$.

*Use the law.* $s/(1 - s) = 0.975/0.025 = 39$, so $39 \times 0.500 = 19.5$ mol are missing.

*Answer.* 19.5 mol, and this is half of all the argon that belongs into the recycle.

*Look back.* For the reactants the same change of 0.500 mol would leave only $3.55 \times 0.500 = 1.8$ mol of 351. One rule such as "stop when the change is below half a mole" is good for one stream and bad for the other.

*A warning.* The factor comes from the difference of two numbers that are nearly equal. If you had read 0.51 in place of 0.513, you would get $s = 0.980$ and 25 mol. So keep more digits in your table than you want in your answer.
:::

::: remark
**Look at each substance by itself.** If you add up reactants and argon and watch only the sum, the factor seems to be 0.78 at the beginning. Later it climbs, to 0.87 in round 20 and 0.95 in round 30. The fast part has gone, and the slow part shows itself at last.
:::

## Ask somebody who was not there {#sec:wfs-ask-outside}

There is a second test, and it does not need $s$ at all. All your rounds went from box to box. You have never used the balance round the *whole* plant. So it can judge you, like a person who has not taken part in the quarrel.

::: figure fig:wfs-test-with-the-large-line {fig=t1-11-test-with-the-large-line width=1}
The table after 20 rounds, held against the large line. The reactants close nearly, and the argon does not.
:::

In round 20, 1.00 mol of argon comes in with the fresh gas. How much leaves? The gas behind the reactor has 15.9 mol of argon, and 1 part of 40 of it goes out: 0.40 mol. So 0.60 mol are missing (@fig:wfs-test-with-the-large-line). A steady plant cannot do this. You are not at the end, and no small change can talk you out of it.

Have you noticed something? 0.60 mol is also the change of the argon in this round. It has to be so. What comes in and does not go out must be somewhere, and here it is in the recycle, which has grown by just this amount.

So is the large line only the same test in another dress? For a table without a mistake it is. But tables have mistakes. Somebody types 0.97 for 0.975, and the rounds go on quietly, become steady, and stop at a number that is wrong. Then the change is zero, and all looks well. Only the large line says: 99 mol of reactants come in, and 97.2 mol are used up or leave. Where are the others? You will hunt for this mistake in @exr:wfs-steady-and-wrong.

::: remark rem:wfs-check (Two questions before you stop)
1. *Have the rounds come to the end?* Find $s$ for each substance, and calculate what is left with @eq:wfs-rest.
2. *Is it the right end?* Draw the line round the whole plant, and test each kind of atom with a balance that you have not used on the way.

The first question looks for impatience, and the second one looks for mistakes. You need both.
:::

A computer needs them too. It stops when the change is smaller than a number that somebody has typed in. It does not know who typed it, and it does not know why.

::: figure fig:wfs-check-stop-or-go {fig=t1-11-check-stop-or-go width=1}
Check question. Three tables after their last rounds. Which one is finished, which one must go on, and which one has a mistake in it?
:::

::: check chk:wfs-stop
1. Answer the question of @fig:wfs-check-stop-or-go.
2. The changes of a table are 8.0, 4.0 and 2.0 mol. How much is left?
3. Your friend from the beginning of this section comes nearer by 10 m, then by 9 m, then by 8.1 m. How far away is she after the third message?
4. The change is zero, and the large line closes for argon but not for nitrogen. What do you do?
:::
