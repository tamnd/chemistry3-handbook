---
title: Three Waves on Paper
---

**Not yet tested by a person.** We planned this lab on paper, and a program has checked the sums. Nobody has done it with a pencil for us yet.

## The question {#sec:ftr-paper-question}

A table has a signal at 16 places, one for each µm of $\delta$. One or two of three colours are in it. *Which ones, and how bright are they?*

You are the computer of the machine. Before you begin, write down two forecasts:

- For a colour that is *not* in the light, the sum will be ______.
- If only the first half of the table is used, the answer will be ______ (the same, better, worse).

::: lab lab:ftr-three-waves (Which waves are inside?) {kind=activity materials=none}

You need a pencil, and a calculator if you like. The work takes about half an hour. Two people are faster: one multiplies, the other adds.

::: figure fig:ftr-lab-sheet {fig=p5-12-lab-three-waves-sheet width=1}
The sheet. The signal is computed for this lab and rounded to whole numbers. The trial waves are rounded to one decimal. The three grey columns are yours.
:::

1. In 16 µm the trial wave A makes 2 full waves, B makes 3 and C makes 4. Compute the three wavenumbers first. One centimetre has 10,000 µm.
2. For each row, multiply the signal with the value of A and write the product into the grey column. Mind the signs.
3. Do the same for B and for C.
4. Add up each grey column. Then divide each sum by 8, because a wave with the height 1, multiplied with itself, gives 8 over 16 places.
5. Which colours are in the light? How high are their waves?
6. *The test.* Build the signal again: for each row, add up the waves that you found, each with its height. Does it agree with the first column, except for the rounding?
7. *Half of the way.* Now add up only the products of the first eight rows, and divide by 4. What does the machine say about the three colours if the mirror turns around so early?

:::

## What we found {#sec:ftr-paper-found}

Do your own work first.

| | A | B | C |
| --- | ---: | ---: | ---: |
| Wavenumber, cm⁻¹ | 1250 | 1875 | 2500 |
| Sum of all 16 products | 0 | 78.4 | 48 |
| Divided by 8 | 0 | 9.8 | 6 |
| Sum of the first 8 products | 10 | 45.2 | 34 |
| Divided by 4 | 2.5 | 11.3 | 8.5 |

**The colours B and C are in the light, and A is not.** The signal was made with the heights 10 for B and 6 for C (@fig:ftr-lab-sum). You find 9.8 instead of 10, because the trial wave has only one decimal. That is an error of the *arithmetic*, and more decimals would remove it.

::: figure fig:ftr-lab-sum {fig=p5-12-lab-the-sum width=1}
The two waves that are in the signal, and their sum. The dots are the numbers of the sheet. Calculated.
:::

*What about the forecast?* For a colour that is not there, the sum is zero. The products are not zero, look at them: there are sixes and a sixteen among them. They cancel. That is the point. The sum does not say "there is nothing here". It says "there is as much for it as against it".

*And with half of the way?* Now A gets 2.5, although no light of this colour is there. B and C are both too high. The first eight places are 8 µm long. According to @eq:ftr-way they separate colours that are 1250 cm⁻¹ apart, and our three are only 625 apart. So a part of B and C runs over into A. Nobody has made a mistake in the arithmetic. The signal was too short for the question.

**If it goes wrong.** Your sum for A is not zero: look for a lost minus sign, most often in the rows 5, 6 and 13. The test of step 6 fails in one row only: you made a slip in that row. It fails in all rows: you forgot to divide by 8.

**Change one thing.** Choose two heights yourself, make a signal of A and C, and give it to somebody else. Can they find your numbers?
