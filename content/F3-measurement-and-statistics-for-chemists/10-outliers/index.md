---
title: Outliers
---

::: figure fig:odd-opening {fig=f3-10-opening width=1}
Twenty-four results for the copper in one flour, one dot for each. Above: all of them. Below: the left end of the same line, drawn wider, with the mean of all 24. Data: [@possolo2015, example E22].
:::

How much copper is in a wholemeal flour? A committee of British analytical chemists printed 24 results for one flour. They were made under the same conditions [@possolo2015, example E22]. Here they are, in micrograms of copper in a gram of flour:

2.9, 3.1, 3.4, 3.4, 3.7, 3.7, 2.8, 2.5, 2.4, 2.4, 2.7, 2.2, 5.28, 3.37, 3.03, 3.03, 28.95, 3.77, 3.4, 2.2, 3.5, 3.6, 3.7, 3.7.

Twenty-two of them lie between 2.2 and 3.8, in one heap. One is 5.28, a little outside. And one is 28.95, about nine times as large as the others.

Somebody has to write one number under this list. The mean of the 24 is 4.28 µg/g. Look where it falls in @fig:odd-opening. It is higher than 22 of the 24 results, so it describes none of the flour that the chemists had in their dishes. One value did that. What would you do with it?

1. Strike it out. Everybody can see that it is wrong.
2. Leave it in. A result is a result, and whoever strikes out what does not please him is cheating.
3. Repair it. Move the decimal point of 28.95 one place to the left. That gives 2.895, in the middle of the heap, so this is what the chemist meant to write.

Each of the three has a good reason behind it, and each can go wrong. The first person cannot say where to stop. Is 5.28 wrong too, and then 3.77? The second person reports a number that fits no flour. The third one has written down a result that nobody ever measured.

What happened to this value? The book that prints the list does not say, and we do not know either. So this chapter cannot end with the truth about 28.95. It ends with something more useful, a way to treat such a value that you can defend in front of anybody.

## Goals

After this chapter you can:

- look for the cause of a far value before you do any calculation;
- write a rule for bad runs before you start to measure;
- find the middle and the width of a heap with two numbers that a far value cannot pull away;
- test how far is too far, and say what the test cannot see;
- say what it costs to throw a good reading away;
- write a report that shows the far value, your decision and the reason.

## Are you ready?

1. Find the mean and the standard deviation of 2, 3, 3, 4 and 8. See @sec:a-typical-distance.
2. The scatter of a method follows the bell. How often does a reading lie more than two standard deviations from the mean? See @sec:where-the-bell-comes-from.
3. One reading scatters by 0.6 mg. By how much does the mean of four such readings scatter? See @sec:the-mean-of-many.
4. Each number of a list gets 10 times as large. What happens to the mean, and what to the standard deviation?

The answers: the mean is 4, the squares of the distances add to 22, and $s = \sqrt{22/4} = 2.3$. About once in 20 readings. By 0.3 mg. Both get 10 times as large.

## Predict

You take three readings of the same thing. Two of them lie close together, and the third stands apart. You may report the mean of all three, or the mean of the two that agree. Which one is closer to the truth, if you do this again and again? Write down your answer and your reason. We count it in @sec:odd-count-it.
