---
title: Let the samples speak
---

This is the large piece of work of the volume. You need one evening, and a spreadsheet or squared paper with a calculator. A program read the numbers from the article, so nobody typed them. Nobody has tried this page yet, so we cannot say how long it takes.

## Where we are {#sec:mmk-lab-start}

@lab:cat-invertase left you at an odd place. If you take only the rates at the start, $K_\mathrm{M}$ comes out as 7 or as 18 mmol/L, and it depends on how you read the starts. If you *put in* the 16.7 mmol/L of the authors, all samples agree on one constant. But nobody has asked the samples themselves. What do they say about $K_\mathrm{M}$ if you tell them nothing?

Before you begin, write down a guess for $K_\mathrm{M}$, and how far off you may be.

::: lab lab:mmk-invertase-1913 (Two numbers out of the table of 1913) {kind=data data=michaelis-menten-1913}

**The samples.** Each entry has the time in minutes and then the share $x$ of the sucrose that was split [@johnson2011, Table 1]. We leave out two samples that were taken after more than a thousand minutes.

| $[\mathrm{S}]_0$, mmol/L | Time, min: share that was split |
| ----------- | ------------------------------------------------------------ |
| 20.8 | 17: 0.331; 27: 0.452; 38: 0.611; 62: 0.736; 95: 0.860 |
| 41.6 | 10.25: 0.1147; 30.75: 0.3722; 61.75: 0.615; 90.75: 0.747; 112.7: 0.850; 132.7: 0.925; 154.7: 0.940 |
| 83 | 49.5: 0.352; 90: 0.575; 125: 0.690; 151: 0.766; 208: 0.900 |
| 166.7 | 8: 0.0350; 16: 0.0636; 28: 0.1080; 52: 0.1980; 82: 0.3000; 103: 0.3780 |
| 333 | 7: 0.0164; 14: 0.0316; 26: 0.0528; 49: 0.0923; 75: 0.1404; 117: 0.2137 |

The brake of the two products is $a$ = 1/58.8 + 1/91 = 0.0280 L/mmol, measured by the authors in other tubes.

**With a spreadsheet.**

1. *The table.* Make one row for each sample, with $[\mathrm{S}]_0$, $t$ and $x$. Put three numbers in cells of their own: $K_\mathrm{M}$ = 10, $r_\mathrm{max}$ = 0.7 and $a$ = 0. The next columns use these cells.
2. *Four columns.* First $P = x\,[\mathrm{S}]_0$. Then the time $T$ that the law needs for this $P$, from @eq:mmk-integrated. Then the rate $r$ at this moment, from @eq:mmk-with-products with $[\mathrm{S}] = [\mathrm{S}]_0 - P$. Then the miss $m = (T - t)\,r/[\mathrm{S}]_0$. Its square goes into a fifth column. (Why does this give the miss as a share of the sugar? A sample that is five minutes ahead of the law is ahead by five minutes' worth of product.)
3. *The products forgotten.* Add up the squares. Change $K_\mathrm{M}$ and $r_\mathrm{max}$ until the sum is as small as you can make it. If your spreadsheet has a solver, use it only after you have tried by hand. Write down both numbers, and plot the misses against the time, one colour for each run.
4. *The products in the pocket.* Set $a$ = 0.0280 and do step 3 again. How much smaller is the sum? Is there still an order in the misses?
5. *How far can they move?* Keep $K_\mathrm{M}$ 5 mmol/L too large and look for the best $r_\mathrm{max}$. By how much does the sum grow?
6. *One run away.* Leave out one run and fit again. Do this five times.
7. *Let the brake go free.* Change $a$ too. Which value do the samples choose?

**With paper.**

1. Take @eq:mmk-integrated and an assumed $K_\mathrm{M}$ of 5 mmol/L. Compute one $r_\mathrm{max}$ for each sample, as in @ex:mmk-one-row. Share the 29 samples with friends, or take the first, a middle and the last sample of each run.
2. Take the mean of all your values and their standard deviation. Divide the second by the first. This is the *scatter*.
3. Do the same for 10, 15, 20 and 30 mmol/L. Plot the scatter against $K_\mathrm{M}$, and draw a curve through the five dots. Its lowest place is your $K_\mathrm{M}$. The mean at this place is your $r_\mathrm{max}$.
4. Do it once more with $a = 0$. Compare the lowest scatter with the one of step 3.
5. Leave out the run with 20.8 and then the one with 333 mmol/L. How far does the lowest place move?

**Your sentence.** Finish this in one or two sentences, for somebody who has never seen a formula: "In a drop with much less than \_\_\_\_ mmol/L of sucrose the enzyme is \_\_\_\_, and far above it \_\_\_\_."

:::

## Compare {#sec:mmk-lab-compare}

Do your own work first. Our numbers come from a program that computes the share for each time without a short cut, and from the two ways above.

| Way | $K_\mathrm{M}$, mmol/L | $r_\mathrm{max}$, mmol/(L min) |
| ------------------------------ | ------------ | ------------ |
| products forgotten, program | 19.6 ± 2.4 | 0.684 ± 0.036 |
| products forgotten, spreadsheet | 20.7 | 0.685 |
| products in the pocket, program | 16.4 ± 1.2 | 0.764 ± 0.028 |
| products in the pocket, spreadsheet | 17.4 | 0.776 |
| products in the pocket, paper with 29 samples | 15.5 | 0.74 |
| Michaelis and Menten, 1913 | 16.7 | 0.76 |

Table: The same samples in different hands. The spreadsheet has no "±", because its solver does not give one.

- *Three ways, three numbers.* The spreadsheet, the program and the paper give 17.4, 16.4 and 15.5. All three use the same law and the same samples. They only count the misses in a different way, the paper in percent of $r_\mathrm{max}$ and the others in shares of the sugar. The difference is less than the ±, so nobody can say which of the three is better.
- *The sum of the squares.* In the spreadsheet it falls from 0.033 to 0.010 when the products come in. On paper the lowest scatter falls from 10.7 to 7.2 percent. @fig:mmk-bend-early and @fig:mmk-fit show the misses before and after.
- *The valley.* With $K_\mathrm{M}$ larger by 5 the sum grows only by a small part if $r_\mathrm{max}$ may follow. You see the long valley of @fig:mmk-valley in your own cells.
- *One run away.* The program gives 14.7 to 17.6 (@ex:mmk-leave-one-out), the spreadsheet 14.9 to 18.6, the paper 14.6 to 16.0.
- *The brake.* The program finds $a$ = 0.028 ± 0.006 L/mmol, and the spreadsheet finds 0.028 too.
- *The sentence.* Ours is this: "In a drop with much less than 16 mmol/L of sucrose the enzyme is mostly empty, and twice the sugar gives nearly twice the rate; far above it the enzyme is full, and more sugar does nearly nothing."

Michaelis and Menten had pencil, ruler and tables of logarithms. The computer moves their two numbers by less than one standard error.

## Your points {#sec:mmk-lab-points}

Give yourself points, twenty in all. Beside each part stands the section to read again if it went wrong.

| Part | Points | Read again |
| ---------------------------------------- | ------ | ------------ |
| the misses in a table, with their squares or with the scatter | 4 | @sec:mmk-every-sample |
| the law for the whole run, used with the right units | 4 | @ex:mmk-one-row |
| two numbers with their units | 4 | @sec:mmk-five-vote |
| a doubt, from the fits with one run away | 3 | @sec:mmk-how-sure |
| the fit with the products beside the one without | 2 | @sec:mmk-products |
| your sentence | 3 | @sec:mmk-count-seats |

## Change one thing {#sec:mmk-lab-change}

- Put the two late samples back: 20.8 mmol/L, 1372 min, 0.990, and 333 mmol/L, 1052 min, 0.9834. Our program then gives 16.4 as before. Why do these two change so little?
- Take away the *two* weakest runs. Our program gives 13.7 ± 1.1, and the ± is even smaller than before. Would you believe it?
- Use only the first two samples of each run. How large does your doubt become?
