---
title: Two Old Lists
---

**A lab on paper.** You need the table below, a sheet of paper and a calculator. The numbers were typed two times from the pages of two old papers, and a program compared the typings. No person has checked them against the papers yet, and no person has done the lab.

## The question

In 1875 and in 1931 people counted the alkanes without a computer. Three of the numbers in the table below are wrong. Can you find them, and can you say who is right without looking it up?

::: lab lab:chn-1931 (Three wrong numbers) {kind=data data=alkane-counts-1931}

**The table.** It has the numbers of alkanes as Arthur Cayley printed them in 1875 [@cayley1875], and as Henry Henze and Charles Blair printed them in 1931 [@henze1931]. Cayley stopped at 13 carbons.

| Carbons | 1875 | 1931 | | Carbons | 1931 |
| --- | --- | --- | --- | --- | --- |
| 5 | 3 | 3 | | 13 | 802 |
| 6 | 5 | 5 | | 14 | 1,858 |
| 7 | 9 | 9 | | 15 | 4,347 |
| 8 | 18 | 18 | | 16 | 10,359 |
| 9 | 35 | 35 | | 17 | 24,894 |
| 10 | 75 | 75 | | 18 | 60,523 |
| 11 | 159 | 159 | | 19 | 147,284 |
| 12 | 357 | 355 | | 20 | 366,319 |
| 13 | 799 | 802 | | | |

**Your work.**

1. **Side by side.** Where do the two lists differ? You cannot know yet which one is wrong there.
2. **The ratios.** Divide each number of 1931 by the one before it, from 14 to 20 carbons. Keep four decimals.
3. **The odd step.** Write down how much each ratio is larger than the one before. One number of the list spoils two ratios. Which one is it?
4. **The repair.** Change one digit of that number, so that the ratios rise evenly again.
5. **The same test for 1875.** Compute the ratios at 12 and at 13 carbons, first with the numbers of Cayley and then with those of 1931. Does this test tell you who is right?
6. **A count of your own.** Now count the alkanes with nine carbons as Henze and Blair did for such cases. Each of them has one *middle carbon*: none of the branches on it has more than four carbons. Eight carbons are left for its four branches. Write all ways to split 8 into four numbers from 0 to 4, where the order does not count. There are eight ways.
7. **From sizes to kinds.** A branch with one or two carbons has one form, a branch with three has two, and a branch with four has four (@fig:chn-branch-counts). Find how many alkanes belong to each of your eight ways, and add them up.

:::

## Compare

Finish your own work first. The ratios are in @fig:chn-lab-ratios.

::: figure fig:chn-lab-ratios {fig=f4-08-lab-ratios width=1}
Each number of 1931 divided by the one before it. The two crosses come from the number for 19 carbons as it was printed, and the open circles from the repaired one.
:::

| Carbons | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Ratio, as printed | 2.3167 | 2.3396 | 2.3830 | 2.4031 | 2.4312 | 2.4335 | 2.4872 |
| Ratio, repaired | 2.3167 | 2.3396 | 2.3830 | 2.4031 | 2.4312 | 2.4500 | 2.4704 |

- **The misprint.** From 17 to 18 carbons the ratio rises by 0.028, then by 0.002, and then by 0.054. If the number for 19 is too small, the ratio at 19 is too low and the ratio at 20 too high. With 148,284 the last two steps are 0.019 and 0.020. Our own count gives 148,284 as well. One wrong digit looks like a slip of the pen or of the printer, and we do not know whose it was.
- **The test that says nothing.** At 12 and 13 carbons the numbers of 1875 give 2.2453 and 2.2381, and those of 1931 give 2.2327 and 2.2592. The ratios of small numbers jump up and down in any case. An error of 2 in 355 hides among the jumps, and no smooth curve will show it to you.
- **Your count.** @fig:chn-lab-nonanes has the eight ways, with 35 alkanes. If you got 31, look at the first row. Two branches with four carbons, each of four kinds, make ten pairs: four with two equal branches and six with two different ones.
- **Who is right.** Take the way of the last two steps to 12 carbons, and you get 355. So the errors at 12 and 13 are in the list of 1875.

::: figure fig:chn-lab-nonanes {fig=f4-08-lab-nonanes width=1}
The nine carbons of a nonane: one in the middle and eight in its branches. Each row is one way to share out the eight.
:::

You used two tests here, and each of them sees another kind of error. The ratios find a wrong digit in seconds, without any knowledge of chemistry, but only where the numbers run smoothly. A new count can find an error anywhere, and it takes much longer.

A third test looks good and can fail. In the same year 1875 Hugo Schiff counted the alkanes by another way, and for 12 carbons he too found 357 [@henze1931]. Two people agreed, and both were wrong. Henze and Blair tell this story in their paper. Some of their own sums did not fit the numbers in older papers either. So they drew all alkanes with 11, 12, 13 and 14 carbons and counted the drawings. That makes 3174 structures on paper, and each count came out as their formulas had said.

## Change one thing

- Count the decanes. An alkane with an even number of carbons can also have a *middle bond*, with two halves of five carbons. Eight kinds of halves make how many pairs? Then add the alkanes with a middle carbon, whose branches have four carbons at most.
- Settle the question of 1875 yourself. For 12 carbons there are the pairs of two halves with six, and 11 ways to share out the other 11 carbons. A branch with five carbons has 8 kinds and a branch with six has 17.
- For 40 carbons the paper of 1931 prints 62,491,178,805,831. Our program finds 62,481,801,147,341. The two differ by less than two parts in ten thousand. Would the test with the ratios have found this? What would you do to learn which one is right?
