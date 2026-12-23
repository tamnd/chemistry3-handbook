---
title: Twelve Pairs of Lines
---

**A lab on paper.** You need the table, a calculator and a pencil. The areas are invented. **Simulated:** a program took twelve excesses, let a helper with 97 % excess act on them, and added noise with a fixed seed.

## The question {#sec:hnd-paper-question}

Twelve samples of one alcohol were joined to the same helper. The helper has an excess of 97 %. How large is the excess of each sample, and which numbers do you trust?

::: lab lab:hnd-excess (Twelve pairs of lines and one helper) {kind=activity materials=none}

Each sample gives two lines for its $\ce{OCH3}$ group. The taller one is set to 100. The noise can move an area by about 0.4.

| Sample | Left line | Right line | Sample | Left line | Right line |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 100.0 | 6.9 | 7 | 4.0 | 100.0 |
| 2 | 100.0 | 34.8 | 8 | 100.0 | 11.9 |
| 3 | 67.5 | 100.0 | 9 | 1.5 | 100.0 |
| 4 | 100.0 | 2.5 | 10 | 49.7 | 100.0 |
| 5 | 100.0 | 99.7 | 11 | 2.2 | 100.0 |
| 6 | 18.9 | 100.0 | 12 | 27.0 | 100.0 |

**Your work.**

1. **Read.** Compute the excess that you read for each sample, with @eq:hnd-areas.
2. **Correct.** Divide by the excess of the helper (@eq:hnd-product).
3. **Two hands.** Sort the samples into those where the left line is the taller one and those where it is the right one. What do the two lists mean? Is there a sample that belongs to neither?
4. **The error.** Change the small area of sample 4 by 0.4, up and down, and compute again. How sure is the corrected excess? Do the same for sample 3.
5. **The limit.** Sample 9 gives a number close to 100 %. May you write "one pure hand"?
6. **Without a correction.** Which of the twelve would you call wrong by more than its error, if you forgot step 2?

:::

## Compare {#sec:hnd-paper-compare}

Do your own work first. These are our numbers, in percent.

| Sample | Read | Corrected | Taken by the program |
| ---: | ---: | ---: | ---: |
| 1 | 87.1 | 89.8 | 90 |
| 2 | 48.4 | 49.9 | 50 |
| 3 | 19.4 | 20.0 | 20 |
| 4 | 95.1 | 98.1 | 98 |
| 5 | 0.2 | 0.2 | 0 |
| 6 | 68.2 | 70.3 | 70 |
| 7 | 92.3 | 95.2 | 96 |
| 8 | 78.7 | 81.2 | 80 |
| 9 | 97.0 | 100.0 | 100 |
| 10 | 33.6 | 34.6 | 35 |
| 11 | 95.7 | 98.7 | 99 |
| 12 | 57.5 | 59.3 | 60 |

- **Two hands.** In samples 1, 2, 4 and 8 one hand is in excess, in 3, 6, 7, 9, 10, 11 and 12 the other one. You do not know which is *R*. Sample 5 is a racemate within the error.
- **The error.** Sample 4 moves by about 0.8 to each side, and sample 3 by 0.3. So in a sample that is nearly pure the whole answer hangs on one small line.
- **The limit.** "100.0" is not "pure". The error is 0.8, so 99 % would look the same. Write "at least 99 %", and say why.
- **Without the correction.** All of them but sample 5, where nothing is there to correct. In sample 9 the small line comes from the *helper* only.

**What the data say.** With this helper and this noise you can order twelve samples and give each a number good to about one percent.

**What they do not say.** Which hand it is, and whether all of the alcohol was joined to the helper.

## One more question {#sec:hnd-paper-change}

The same twelve samples are measured with a helper of 50 % excess. The noise stays the same. What do you read for samples 1 and 5, and what happens to the error after the correction?

*Our answer.* Sample 1 reads $90 \times 0.50$ = 45 %, so its small line is 38 and not 6.9. Sample 5 still reads 0. An error of 0.4 in the small line moves the reading of sample 1 by 0.4 and that of sample 5 by 0.2. The correction divides by 0.50, so the errors of the answer are 0.8 and 0.4. With the good helper they were 0.7 and 0.2. A poor helper costs most where the two lines are nearly equal.
