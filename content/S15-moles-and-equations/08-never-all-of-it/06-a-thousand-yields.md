---
title: A thousand yields
---

**Not yet tested by a person.** This is a lab on paper. A small program computed the answers, and no person has gone through the steps yet.

## The question

Which yields do chemists get? A database has thousands of reactions from patents that the United States granted in 1976 [@ord1976; @kearnes2021]. A program read the patents and wrote down the yields. For 2,333 products it found a number in percent.

Nobody has compared these numbers with the printed pages. So a few of them can be wrong.

Guess first. Most of the yields lie between ______ and ______ percent.

::: lab lab:yld-thousand-yields (Forty yields by hand) {kind=data data=P1/ord-yields}

You need a pencil, a ruler and about 30 minutes. A program has picked these 40 yields by chance out of the 2,333. They are in percent.

| | | | | | | | | | |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 72 | 78 | 92 | 34 | 89 | 36.6 | 95 | 88.8 | 32 | 30 |
| 49 | 92.1 | 91 | 91 | 59 | 62 | 52.3 | 65.5 | 51 | 9.6 |
| 16 | 88 | 92 | 55 | 100 | 99 | 85 | 80.3 | 11.7 | 84 |
| 95 | 67.9 | 55 | 53.2 | 28 | 81 | 57 | 74 | 76 | 53.8 |

1. Count how many yields lie from 0 up to 10, from 10 up to 20, and so on. A yield of 20 belongs to the bar that begins at 20. The yield of 100 goes into the last bar.
2. Check your count: all bars together must be 40.
3. Draw the bars into @fig:yld-data-lab-yields.
4. Put the 40 numbers in order in your head, or on paper. Between which two numbers is the middle?
5. How many of the 40 are 90 or more? Say it in percent.
6. Compare with @sec:yld-all-of-them. Is your small sample a good picture of the whole?

:::

::: figure fig:yld-data-lab-yields {fig=s15-08-data-lab-yields width=1}
Empty axes for step 3. There is one place for each ten percent.
:::

## All of them {#sec:yld-all-of-them}

Finish your own bars before you read on.

| Yield, percent | Your 40 | All 2,333 |
| --- | ---: | ---: |
| 0 up to 10 | 1 | 57 |
| 10 up to 20 | 2 | 51 |
| 20 up to 30 | 1 | 84 |
| 30 up to 40 | 4 | 117 |
| 40 up to 50 | 1 | 216 |
| 50 up to 60 | 8 | 277 |
| 60 up to 70 | 3 | 315 |
| 70 up to 80 | 4 | 392 |
| 80 up to 90 | 7 | 365 |
| 90 to 100 | 9 | 446 |
| more than 100 | 0 | 13 |

The middle of your 40 lies between 67.9 and 72, and the middle of all is 70. Nine of the 40 are 90 or more. This is 22.5 percent. Of all yields about 20 percent are 90 or more.

The bars of the small sample go up and down more. One bar has 4 and the next has 1. With 40 numbers this is chance. The large list is much smoother.

## Thirteen that cannot be

Thirteen yields are above 100 percent. They go from 101 to 140, and one is 239. You know what a chemist must ask now: was it wet, was it dirty, or was the promise wrong?

Here a fourth question comes in: *did the program read the page right?* It may have found a number that means something else. Only a person with the patent in the hand can say it.

## No fair sample

A patent is written to protect something that works. Who writes down the ninety tries that gave a brown tar? So these yields do not show what happens in all labs. They show what somebody wanted to print.

This happens in other places too. The photographs that people show you are no fair sample of all their photographs. When you see a list of successes, ask for the failures.
