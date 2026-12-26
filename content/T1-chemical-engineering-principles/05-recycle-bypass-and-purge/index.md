---
title: Recycle, Bypass and Purge
---

::: figure fig:rec-opening-loop-with-widths {fig=t1-05-opening-loop-with-widths width=1}
The gas of an ammonia plant as bands. The width of each band is its flow. A thin stream comes in, thin streams go out, and a wide one runs back over the top.
:::

A plant makes ammonia from nitrogen and hydrogen. In each pass through its reactor it uses a fifth of the gas. The other four fifths come out as they went in. At the end of the day somebody adds up: of all the gas that came through the gate, nine tenths have turned into ammonia. How can a fifth become nine tenths?

Look at @fig:rec-opening-loop-with-widths before you read on. It has the answer without a word. Each band is as wide as its flow. Do you see where the widest one goes? It does not go to the gate. It turns round and comes back.

Cooks do this without a name for it. A cook makes soup, and half of the pot is left in the evening. It does not go into the sink. It goes into the refrigerator, and the next day it is boiled up again with something fresh. A plant that sends its leftovers back to the beginning can use a poor reactor and still waste little.

::: figure fig:rec-three-views-loop {fig=t1-05-three-views-loop width=1}
A pipe that turns back, seen in three ways: what you see in the plant, what goes round inside, and what stands in the account at the point where two streams meet.
:::

But the soup has a problem. With each fresh part a little more salt comes in, and none of it leaves. No cook goes on for long, because soup spoils. If he could, how would the pot taste after the tenth time? A plant has the same problem, and it decides how the plant must be built. So this chapter has two halves: how a loop saves, and what a loop collects (@fig:rec-three-views-loop).

## Goals

After this chapter you can:

- tell what one pass uses from what the whole plant uses, and compute one from the other;
- solve a loop with the line round the whole and the line at the mixing point;
- say what piles up in a loop that has no way out for it;
- find how much must leave for a given limit, and say what this costs in product;
- send a part of a stream past a box, and hit a target with it.

## Are you ready?

1. Two boxes stand in a row, and a stream runs from the first one to the second. Does the line round both boxes cut it?
2. 80 of 200 molecules have reacted. What share is that?
3. What is $1 + \tfrac12 + \tfrac14 + \tfrac18 + \dots$, when you go on and never stop?

These are the answers. In question 1 it does not, because the stream stays inside. Chapter 3 has this line. In question 2 it is 0.40, or 40 percent. Chapter 4 calls this share the [[conversion>]], with the letter $X$: what has been used, divided by what came in. In question 3 it is 2. If you did not know it, read the box.

> **A sum that never stops.** Take $S = 1 + q + q^2 + q^3 + \dots$ with $q$ between 0 and 1. Multiply it by $q$: $qS = q + q^2 + q^3 + \dots$. This is the same sum without its first term. So $S - qS = 1$, and $S = 1/(1-q)$. With $q = \tfrac12$ it is 2. The sum has no last term, and still it has a size, because the terms shrink fast enough. Chapter 12 of Volume F1 builds whole curves from sums with ever more terms (@sec:apx-taylor).

## Predict

The fresh gas of the plant has one percent of argon. Argon does not react with anything. Now somebody closes the loop completely: ammonia may leave, and nothing else. After a day, how much of the gas in the loop is argon: still one percent, about ten percent, or more and more? Write down your answer and one reason. @ex:rec-no-purge has the solution.
