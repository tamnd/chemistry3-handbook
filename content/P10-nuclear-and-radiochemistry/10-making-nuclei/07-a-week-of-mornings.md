---
title: A Week of Mornings
---

You know the equation of the box. Now let it work for a week, with a pencil and a pocket calculator. At the end you read the logbook of a hospital in which one morning went wrong.

**Not yet tested by a person.** A program has computed the table and the curve. The logbook is invented.

::: lab lab:mkn-a-week-of-mornings (A week of mornings) {kind=data data=P10/making-nuclei materials=none}

*The question.* What does each morning give, and can you see in five numbers that somebody came late?

*Before you start.* On Tuesday the box gives 69 for each 100 that the molybdenum had on Monday at eight. My guess for Saturday is ______, and the top of the daughter comes ______ hours after a wash.

You need three numbers, and the folder of this lab has them [@iaealivechart2026; @lnhb].

| Quantity | Value |
| :--- | ---: |
| Half-life of molybdenum-99 | 65.924 h |
| Half-life of technetium-99m | 6.0072 h |
| Share of the decays that lead to technetium-99m | 0.876 |

*Part 1. One day.*

1. Compute $\lambda_1$ and $\lambda_2$ per hour, and the number in front of the bracket in @eq:mkn-daughter. Set the activity of the molybdenum at the start to 100.
2. Make a table for 0, 3, 6, 9, 12, 15, 18, 21 and 24 hours with four columns: the first exponential, the second one, their difference, and the activity of the daughter.
3. Draw the mother and the daughter in one picture. Where is the top? Compute it with @eq:mkn-top and mark it.

*Part 2. Five mornings.*

4. Each wash takes all the technetium. By which factor is the mother smaller after 24 hours? Compute what Tuesday, Wednesday, Thursday, Friday and Saturday give.

*Part 3. The logbook.* In another week somebody wrote down what came out. All washes were planned for eight o'clock, and the molybdenum had 100 on Monday at eight. The numbers are invented.

| Day | Tue | Wed | Thu | Fri | Sat |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Technetium-99m | 68.8 | 52.3 | 38.4 | 32.3 | 25.1 |

*Questions.*

- *(a)* Where is your top? A label of a real generator says that after 23 hours 95 percent of the maximum is reached [@dailymed2026b]. What does your model say for 23 hours?
- *(b)* On which days does the logbook differ from your part 2?
- *(c)* One wash came late. Which one, and by about how many hours? Hint: compute two washes with the times 24 + x and 24 − x hours.
- *(d)* Why is everything right again on Friday?

*What we found with a program.*

| Hours | 0 | 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mother | 100 | 96.9 | 93.9 | 91.0 | 88.1 | 85.4 | 82.8 | 80.2 | 77.7 |
| Daughter | 0 | 25.2 | 42.3 | 53.6 | 60.8 | 65.2 | 67.7 | 68.7 | 68.8 |

The factor for a day is 0.777, and the five mornings give 68.8, 53.5, 41.6, 32.3 and 25.1.

*(a)* The top is at 22.8 h, with 68.9. After 23 hours the model says "all of it", to four digits. The label says 95 percent. A label is written for real boxes, and we do not know which maximum it means. The two agree that a day is long enough. *(b)* On Wednesday (52.3 in place of 53.5) and on Thursday (38.4 in place of 41.6). *(c)* The wash of Wednesday came 6 hours late, at two in the afternoon. Wednesday lost little, because the top is flat and only the mother is a bit weaker. Thursday lost more, for the box had only 18 hours. *(d)* From Thursday on each wash came 24 hours after the one before, and the mother does not know when she was washed. *The box forgets what the technetium did. It remembers only the clock.*

*What it does not show.* The model lets each wash take everything. In a real box a little stays behind, and the numbers scatter.
:::

::: check chk:mkn-week
1. Two boxes were delivered. The molybdenum of one is twice as active as that of the other. Which one has its top first?
2. Somebody washes at eight and again at nine. What does the second wash give, roughly, as a share of the first molybdenum activity?
3. Which number of part 2 would change if technetium-99m had a half-life of three hours, and in which direction?
:::
