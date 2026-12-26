---
title: Two boxes and the whole
---

A plant with one box is rare. As soon as there are two, you have a choice that a single box never gave you: *where do I put the line?* The numbers do not change with your choice. The work does.

## Three lines for two boxes {#sec:mbl-three-lines}

::: figure fig:mbl-two-boxes-three-lines {fig=t1-03-two-boxes-three-lines width=1}
Two boxes one after the other, and three lines. The line round the whole does not cut the stream in the middle.
:::

Juice is cleaned in the first box and boiled down in the second (@fig:mbl-two-boxes-three-lines). You can put the line round the first box, round the second one, or round both. Each of the three gives you balances. How many of them are new?

Write the whole mass for the two boxes, with numbers for the streams. Stream 1 goes into the first box, streams 2 and 3 leave it. Stream 3 goes into the second box, and streams 4 and 5 leave it:
$$ \dot m_1 = \dot m_2 + \dot m_3 , \qquad \dot m_3 = \dot m_4 + \dot m_5 . $$
Now add the two left sides and the two right sides. Stream 3 stands on both sides, and it goes away:
$$ \dot m_1 = \dot m_2 + \dot m_4 + \dot m_5 . $$
This is the balance of the line round both.

::: theorem thm:mbl-lines-add (Lines add up)
The balance of a line round two boxes is the sum of the balances of the two boxes. A stream that goes from one box to the other cancels, because it is *out* for the first and *in* for the second.
:::

::: lean thm:mbl-lines-add
**A computer checked this.** Lean checked this for any number of boxes and streams, and not only for two. Add up in minus out for all boxes inside a line. What is left is what comes in through the line, minus what goes out through it. Each stream between two of the boxes cancels.
:::

::: figure fig:mbl-cancelled-stream {fig=t1-03-cancelled-stream width=1}
Two accounts added. The stream in the middle stands once as a minus and once as a plus, and it drops out.
:::

So the third line gives nothing new, as the third balance in the last section gave nothing new. But it gives something *short*. All that happens inside the plant is gone from it (@fig:mbl-cancelled-stream). If you ask only what goes in at the gate and what comes out of it, take the line round the whole first.

## The juice with a side road {#sec:mbl-side-road}

Orange juice that has been boiled down is easy to ship, but it has lost some of its smell. So a part of the fresh juice goes round the evaporator and is mixed in at the end. This is an old trick, and Chapter 5 gives it a name.

::: example ex:mbl-juice-two-boxes (How much goes round?)
*The question.* 1000 kg of fresh juice with 12 percent of sugar arrive in each hour. A part goes to the evaporator and leaves it with 65 percent. The rest goes round and is mixed in. The product has 42 percent. How much juice goes round? The numbers are ours.

*Draw.* Two boxes, an evaporator and a mixer, and a point where the juice parts. The streams are 1 fresh juice, 2 to the evaporator, 3 round it, 4 thick juice, 5 water, 6 product. The basis is one hour.

*Which line first?* Count at the line round the whole. It cuts streams 1, 5 and 6. These have $2 + 1 + 2 = 5$ numbers, and 3 are known. There are 2 balances, so nothing is free. Begin here.

*The whole plant.* The tie is the sugar: 120 kg. In the product it is 42 percent:
$$ m_6 = \frac{\qty{120}{kg}}{\qty{0.42}{}} = \qty{285.7}{kg} , \qquad m_5 = \qty{1000}{kg} - \qty{285.7}{kg} = \qty{714.3}{kg} . $$

*The evaporator.* Now 714.3 kg of water are known. The sugar of stream 2 is the sugar of stream 4:
$$ \qty{0.12}{}\,m_2 = \qty{0.65}{}\,(m_2 - \qty{714.3}{}) . $$
So $0.53\,m_2 = 464.3$, and $m_2 = 876$ kg. Then $1000 - 876 = 124$ kg go round.

*Check with the mixer,* which we have not used. The thick juice is $876 - 714.3 = 161.7$ kg with 105.1 kg of sugar. The 124 kg from the side road bring 14.9 kg. Together this is 120.0 kg of sugar in 285.7 kg. It agrees.
:::

::: figure fig:mbl-juice-with-a-side-road {fig=t1-03-juice-with-a-side-road width=1}
The juice plant with its numbers, for one hour. The line round the whole cuts three arrows. It was the one that opened first.
:::

Only one eighth of the juice goes round, but it brings back the smell of fresh fruit. What if you had started at the evaporator? It has 5 numbers and 2 balances, and only the two shares are known. One number is free, and you are stuck at once.

## Which line opens first? {#sec:mbl-which-line}

Here is the rule for a plant with any number of boxes. Count at each line. Begin where nothing is free. When this box is solved, its answers are new keys for its neighbours. Count again, and go on.

::: figure fig:mbl-which-line-first {fig=t1-03-which-line-first width=1}
A plant that makes a powder for a milk drink. The number at each line says how much is still free there. Only the first box opens at once.
:::

@fig:mbl-which-line-first has three boxes. Milk is boiled down, then dried, then mixed with sugar. At the first box nothing is free. At the dryer one number is free, and at the mixer one is free as well. At the line round the whole two are free. So the way is clear: first the evaporator, then the dryer, then the mixer. After each step the next lock has its key.

Do you see what the count did? It did not only say whether the task can be solved. It gave you the *order*.

And if each line has something free, although the count for the whole plant says zero? This happens when streams go round in a loop. Then you must take two boxes at once, or guess and improve. Chapter 5 and Chapter 11 are about this.

## Wash once or three times {#sec:mbl-wash}

The same box, used again and again, has a surprise in it. You have sand with salt water in it, and you want the salt out. The wet sand always keeps 0.1 L of water, however long you wait. You have 3 L of clean water. Do you pour it over at once, or in three parts?

::: example ex:mbl-washing (Three litres in two ways)
*Once.* The sand holds 0.1 L with all the salt. 3 L of clean water come in, and all is stirred. Now the salt is spread over 3.1 L. The water runs off, and 0.1 L stays. Of the salt there stays
$$ \frac{\qty{0.1}{L}}{\qty{3.1}{L}} = \qty{0.032}{} , $$
which is 3.2 percent.

*Three times.* Each time 1 L comes in, and the salt spreads over 1.1 L. The share that stays each time is
$$ \frac{\qty{0.1}{L}}{\qty{1.1}{L}} = \qty{0.091}{} . $$
After three times it is $0.091 \times 0.091 \times 0.091 = 0.00075$, which is 0.075 percent.

*Look back.* It is the same water and the same sand, and 40 times less salt is left. The second litre meets sand that is already nearly clean, and it leaves cleaner.
:::

::: figure fig:mbl-wash-once-or-thrice {fig=t1-03-wash-once-or-thrice width=1}
Salt that stays in the sand against the water that was used, for one wash and for three equal ones. One step of the scale on the left is a factor of ten.
:::

You know this from the kitchen. Rinse a glass three times with a little water, and it is cleaner than after one full glass. Look at @fig:mbl-wash-once-or-thrice: the more water you have, the larger the gain. In the sum we took it for granted that the salt spreads evenly each time. In a real heap some water runs past, and the gain is smaller.

::: figure fig:mbl-check-two-boxes {fig=t1-03-check-two-boxes width=1}
Check question. Three plants with two boxes. At which line do you begin?
:::

::: check chk:mbl-two-boxes
1. Answer the question of @fig:mbl-check-two-boxes.
2. A line goes round five boxes that stand in a row. How many of the streams between the boxes does it cut?
3. In @ex:mbl-juice-two-boxes the product shall be sweeter, 50 percent. Does more juice go round then, or less? Answer without a sum.
4. The sand of @ex:mbl-washing is washed twice with 1.5 L each time. Does more or less than 0.075 percent of the salt stay? What is it?
:::
