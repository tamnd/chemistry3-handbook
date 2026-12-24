---
title: Count before you calculate
---

Somebody gives you a drawing with four streams and six numbers and says "find the rest". Can it be done? You can start and see how far you get. After half an hour you know that a number is missing. Or you can count, and know it in one minute.

## Locks and keys {#sec:mbl-locks-and-keys}

Each number that you do not know is a lock. Each equation is a key. A key opens one lock and not two.

::: figure fig:mbl-locks-and-keys {fig=t1-03-locks-and-keys width=1 interactive=mbl-add-a-number}
Three boxes with their locks and keys. Left: each lock has a key. Middle: one lock stays closed. Right: one key is left over. In the moving version you give or take numbers and watch the count.
:::

::: definition def:mbl-free (What is still free) {lean="none: a definition of a count, with nothing to prove"}
Take the numbers that you do not know, and take away the equations that say something new. What is left are the **degrees of freedom** of the balance:
$$ f = \text{unknown numbers} - \text{new equations} . $$ {#eq:mbl-free}
:::

In this book we also say *what is still free*. It has nothing to do with freedom of people. It is the count of the numbers that somebody still has to give you. @fig:mbl-locks-and-keys has the three things that can happen.

| $f$ | What it means | What you do |
| -------------: | ----------------------------------- | ------------------------------------ |
| 0 | as many keys as locks | solve it |
| 1 or more | so many numbers are missing | ask for them, or choose a basis |
| below 0 | more was measured than you need | use the extra number as a test |

## How to count the numbers {#sec:mbl-count-the-locks}

A stream with two substances has two numbers. You can take the flow and the share of the sugar. The share of the water is no third number: the shares add up to one, so it follows (@fig:mbl-sum-of-fractions-is-a-key). A stream with three substances has three numbers, the flow and two shares. A stream of pure water has one.

::: figure fig:mbl-sum-of-fractions-is-a-key {fig=t1-03-sum-of-fractions-is-a-key width=1}
The shares of a stream add up to one. If you know all but one, you know the last one too. This is a key that nobody gives you, because you always have it.
:::

The rule is short: **a stream has as many numbers as it has substances.** Now count the equations. A box has one balance for each substance. For sugar and water that makes two.

But there is a balance for the whole mass too. Is that not three? Try it. Write the balance of the sugar and the balance of the water, and add the two lines. What comes out is the balance of the whole mass, word for word. It is a copy.

::: figure fig:mbl-keys-that-fit-the-same-lock {fig=t1-03-keys-that-fit-the-same-lock width=1}
Three balances for two substances. Add the first two, and the third one comes out. You may choose any two of them.
:::

So for two substances you have two new equations, and you may choose which two. In @fig:mbl-keys-that-fit-the-same-lock the third key opens nothing that is still closed. We took "sugar" and "whole mass" for the syrup, because this was the shortest way. The water was free for the check, and the check was fair: it finds each slip that you made on the way.

::: figure fig:mbl-count-by-hand {fig=t1-03-count-by-hand width=1}
The count for the syrup. Each number has a circle. Five numbers in three streams, three of them known, two balances: nothing is free.
:::

@fig:mbl-count-by-hand shows how a hand does it. Go from arrow to arrow, and make a circle for each number. Fill the circles that you know. Then count the empty ones, and take away one for each substance.

::: example ex:mbl-count (Three drawings, counted and not solved)
*A. A sea water plant.* Three streams with salt and water have $3 \times 2 = 6$ numbers. Known are the feed with its share, and the two shares of the products: 4. So 2 are unknown. There are 2 balances.
$$ f = 2 - 2 = 0 $$
One answer. You have it already, in @ex:mbl-sea.

*B. A mixer.* A syrup with 20 percent of sugar, 100 kg of it, is mixed with a syrup of 60 percent. Something flows out. There are 6 numbers, and 3 are known. So 3 are unknown.
$$ f = 3 - 2 = 1 $$
A number is missing. How much of the second syrup is there? Or how sweet is the mixture? One of the two is enough.

*C. A dryer.* 100 kg of bread with 38 percent of water go in. Rusk with 12 percent of water comes out, and the scale at the end shows 75 kg. Water leaves by itself. The two streams of bread have 2 numbers each, and the water has 1. Of these 5 numbers 4 are known.
$$ f = 1 - 2 = -1 $$
One number too many. That is no reason to be sad. Leave the 75 kg away and calculate them: 62 kg of dry stuff in 88 percent give 70.5 kg. The scale says 75. At least one of the four numbers must be wrong, and without the count you would never have asked.
:::

What if *no* flow is given at all, only shares? Then $f$ is 1, and the missing number is the size of the plant. You are free to give it yourself. That is the basis from Chapter 2. "Choose 100 kg" is nothing else than a key that you make for yourself.

## One too many {#sec:mbl-one-too-many}

In school a task has as many numbers as it needs. In a plant it is different. There are meters on many pipes, and people like to have more than they need. What do you do with the extra ones?

Here is a small case. Two syrups with 20 and with 60 percent of sugar flow together. You do not know how much of each. Three instruments look at the mixture: it weighs 100 kg, it has 30 kg of sugar, and it has 72 kg of water. You see the trouble at once, because 30 and 72 are not 100.

::: figure fig:mbl-one-too-many {fig=t1-03-one-too-many width=1}
Each reading is a line: all pairs of the two syrups that agree with it. Two lines meet in one point. Three lines with small errors make a small triangle.
:::

Each reading gives a line in @fig:mbl-one-too-many. The first two meet at 75 kg and 25 kg. The first and the third meet at 80 and 20. The second and the third meet at 78 and 24. Which corner is the truth? Perhaps none of them. Each instrument is a little wrong, and the truth lies somewhere near the triangle.

There are two bad ways out. One is to take the two readings that you like and to forget the third. The other one is to be angry about it. The good way has two parts. If the triangle is as small as the errors of the instruments, then move each reading a little until all three lines meet, and move the least sure one most. If the triangle is much *larger* than the errors, one instrument is broken or one arrow is missing in your drawing. Then go and look.

More readings do not make the answer shorter. They give you the *size of the error*, and that you cannot get in any other way.

::: figure fig:mbl-check-can-it-be-solved {fig=t1-03-check-can-it-be-solved width=1}
Check question. Four drawings. Do not calculate. Say for each: one answer, a number is missing, or too many.
:::

::: check chk:mbl-count
1. Answer the question of @fig:mbl-check-can-it-be-solved.
2. A stream has oil, water and salt. How many numbers does it have? How many new equations does a box give for these three?
3. For the evaporator somebody tells you: "the juice has 15 percent of sugar", and then: "it has 85 percent of water". How many numbers did you get?
4. You count $f = 1$, and no flow is given in the task. What do you do? You count $f = 1$, and a flow *is* given. What now?
:::
