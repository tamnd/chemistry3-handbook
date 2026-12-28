---
title: A pore that stammers
---

**A lab on paper.** You need a pencil and a pocket calculator.

## The question {#sec:sqc-pore-question}

Here are twelve reads of a pore, laid on a text that is known. Which kind of mistake is the most common one, and where does it sit? I expect that *wrong / missing / additional* letters are the most common ones.

::: lab lab:sqc-a-pore-that-stammers (A pore that stammers) {kind=data data=B3/pore-reads}

In 2020 a laboratory put the results of a test run into an open archive [@ena2020lambda]. The DNA was that of the phage lambda, whose 48,502 letters are known [@enalambda2026]. A phage infects bacteria and nothing else. We took the first 4000 reads, and a program found their places in the known text [@li2018minimap].

::: figure fig:sqc-twelve-reads {fig=b3-13-data-twelve-reads width=1}
The letters 24,862 to 24,901 of the phage lambda, and the first twelve reads of the file that cross them. A dot is a right letter. A letter on red is a wrong one, a dash is a missing one, and a small letter above the line is an additional one.
:::

**Your work.**

1. **Count.** For each of the twelve reads in @fig:sqc-twelve-reads count the wrong, the missing and the additional letters. Write three sums under them.
2. **The rate.** The stretch has 40 letters. How many errors are there for 100 letters of the text?
3. **The place.** Eight A stand side by side in the stretch. They are one fifth of the letters. How many of the missing letters are among them?
4. **The vote.** Let the twelve reads vote on the letter before the eight A, and then on the *number* of A. Which vote is right?
5. **The whole run.** The table has the counts of all 3992 reads that found a place. A "run" is a row of the same letter, and a run of 1 is a letter with other neighbours on both sides. Compute the share of the missing and of the wrong letters in each line.

**Table 1. Runs of the same letter in the whole text.**

| Length of the run | Letters looked at | Missing | Wrong |
| --- | ---: | ---: | ---: |
| 1 and 2 | 7,342,771 | 156,947 | 141,947 |
| 3 and 4 | 1,222,322 | 48,639 | 22,688 |
| 5 to 8 | 214,594 | 21,364 | 3900 |

6. **A sentence.** Write one sentence that says what this pore does badly, and one that says what it does as well as anywhere else.
:::

## Compare {#sec:sqc-pore-compare}

*Step 1.* There are 9 wrong, 16 missing and 9 additional letters. More than half of the wrong ones come from read 8, and nearly half of the additional ones from read 115. Read 14 has no error at all. So the errors do not fall evenly on the reads.

*Step 2.* These are 34 errors on $12 \times 40 = 480$ letters, or 7.1 for 100 letters. In the whole run it is about 6 for 100.

*Step 3.* Nine of the 16 missing letters lie in the run of eight A. The run is one fifth of the text, and more than half of the missing letters are there.

*Step 4.* Eleven of twelve reads say G before the run, and G is right. For the number of A leave out the reads 8 and 108, which have a wrong letter inside the run. The other ten vote like this.

| Number of A | 6 | 7 | 8 | 9 |
| --- | ---: | ---: | ---: | ---: |
| The reads | 64, 142, 156 | 12, 47, 105 | 14, 104, 115 | 98 |
| Voices | 3 | 3 | 3 | 1 |

Six, seven and eight have three voices each. *The vote does not find the truth.*

The two votes come from the same reads. The first one is as good as sure, and the second one is worth little. In the first case the errors come from chance, and in the second one all reads have the same weak spot.

*Step 5.* The missing letters are 2.1, 4.0 and 10.0 percent. The wrong ones are 1.9, 1.9 and 1.8 percent.

::: figure fig:sqc-run-errors {fig=b3-13-data-errors-of-a-pore width=1}
Missing and wrong letters against the length of the run, from all 3992 reads that found a place. In a run of seven or eight every sixth letter is lost.
:::

*Step 6.* One possible answer: "This pore loses letters, and more of them the longer a letter repeats. Whether it takes one letter for another does not depend on the run." The reason is in @sec:sqc-silence. A wrong letter comes from two currents that look alike. A missing one comes from a time that nobody can measure well.

## What these numbers cannot do {#sec:sqc-pore-limits}

*They are one run.* It was a test run, put into the archive in 2020. The page of the archive names the machine. It does not name the kind of pore or the program that turned the current into letters. Another pore and another program give other numbers, and you must not write "a pore has six percent of errors" under them.

*They are counted after a program has laid the reads on the text.* In a run nobody can say *which* of the eight A is missing. The program has to put the gap somewhere, and it puts it at the left end. Only the number is real.

*Eight reads of the 4000 found no place.* What they are, this table cannot say.
