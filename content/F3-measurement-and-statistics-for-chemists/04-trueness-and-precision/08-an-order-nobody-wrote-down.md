---
title: An order that nobody wrote down
---

**A lab on paper.** You need a computer with a spreadsheet. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

The second round of the rod is lower than the first. You have read that in this chapter, and now you can check it on the 100 numbers. Then the lab goes to a place where we do not know the answer. Is the shift the same everywhere, in each bar and at each spot? And if it looks different, how do you find out whether it *is* different?

Write down what you expect before you open the table.

::: lab lab:tru-order (An order that nobody wrote down) {kind=data data=youden-sp672}

**Get the table.** It is `data/F3/youden-sp672/extract/rod.csv` in the files of this book, typed from [@youden1984, Table 6]. Each of its 50 lines has the number of the bar, the number of the spot, the first result and the second result. @fig:tru-lab-sign-table has the beginning of it.

::: figure fig:tru-lab-sign-table {fig=f3-04-lab-sign-table width=0.85}
The ten lines of bar 1, with the two columns that you add. All results are in thousandths of one percent. Data: [@youden1984, Table 6].
:::

**Part one, the shift.**

1. **Differences.** Multiply all results by 1000, so that you work with small whole numbers. In a new column compute the first result minus the second.
2. **Signs.** Count the lines with a positive difference, with a negative one and with zero.
3. **Chance.** Leave out the zeros. In most spreadsheets, `=2*BINOM.DIST(8;46;0.5;TRUE)` gives the chance that a coin is as one-sided as this or more. (Some need commas in place of the semicolons.) Put in your own counts.
4. **Sizes.** Find the mean of the 50 differences, their standard deviation and the uncertainty of the mean. How many uncertainties is the mean away from zero?

**Part two, bars and spots.**

5. **Bar by bar.** Compute the mean difference for each of the five bars. In one bar it is zero. Is this bar special? Work out first by how much a mean of ten differences scatters.
6. **Spot by spot.** Now compute the mean difference for all spots with the number 1, then for all with the number 2, up to 10. Draw the ten means against the number of the spot.
7. **Say what you see.** Write one sentence about your picture. Then write down how you would test it. Do this before you read on.

**Part three, a test.**

8. **Shuffle.** Put a column of random numbers beside the 50 differences and sort by it. Now each difference stands at a spot where it does not belong. Draw the picture of step 6 again. Do it ten times, and put your ten pictures beside the real one. Could you pick out the real one if somebody had mixed them?
9. **Count your looks.** How many different things have you looked for in this table by now? Write them down, also those that showed nothing.

:::

## Compare

Do your own work first.

- **Signs.** 38 positive, 8 negative and 4 zeros. The chance is $9.2\times10^{-6}$. With half of the zeros on each side, as Youden counts, it is 40 against 10 and $2.4\times10^{-5}$.
- **Sizes.** The mean is 2.20, the standard deviation 3.65 and the uncertainty 0.516. The mean lies 4.3 uncertainties from zero. (@ex:tru-order has 4.2, because it uses the rounded 0.52.)
- **Bar by bar.** The means are 3.1, 3.3, 0.0, 2.5 and 2.1 for the bars 1, 5, 20, 50 and 85. A mean of ten differences scatters by $3.65/\sqrt{10} = 1.2$, and these five scatter by 1.3. So bar 20 needs no story, although it looks odd in @fig:tru-lab-by-bar. Chance is enough.
- **Spot by spot.** @fig:tru-lab-by-spot is our picture. The means are 5.2, 4.6, 3.2, 3.2, 1.8, 2.8, −0.8, 1.4, 1.2 and −0.6.

::: figure fig:tru-lab-by-bar {fig=f3-04-lab-by-bar width=0.85}
The difference between the two rounds in the five bars. Small dots: the ten differences of each bar. Large dots: their means, and the bar through each shows how far a mean of ten scatters. Data: [@youden1984, Table 6].
:::

::: figure fig:tru-lab-by-spot {fig=f3-04-lab-by-spot width=0.85}
The difference between the two rounds against the number of the spot. Each dot is the mean of five differences, one from each bar, and the bar shows how far such a mean scatters. The dashed line is the mean of all 50. Data: [@youden1984, Table 6].
:::

Did you write "it goes down"? So did we. This is our own look at the numbers. Youden does not mention it, and we do not say that it is real. What follows is how far we got.

**Can it be chance?** We let a program shuffle the 50 differences two million times. Each time it put a straight line through the ten means. A line as steep as the real one, up or down, came 6 times in 10,000. @fig:tru-lab-shuffled has the first three shuffles. The third one goes down too, by 0.28 for each spot, and there it is chance and nothing else. The real points go down by 0.58.

::: figure fig:tru-lab-shuffled {fig=f3-04-lab-shuffled width=1}
The same 50 differences, simulated in a different way: each one has been given a spot by chance. These are the first three shuffles of our program, and we did not choose them.
:::

**But we took more than one look.** We had not planned to look at the slope. We looked at seven things. For the bars it was their scatter and a slope from bar to bar. For the spots it was their scatter, the slope from spot to spot, and even numbers against odd ones. For the whole table it was a slope down its lines and one across them. If one of the others had stood out, we would have told you about that one. Seven looks, each with 6 chances in 10,000, give at most $7 \times 6 = 42$ in 10,000, or 4 in 1000. That is the simple upper value. It is a little too high, because some of the seven looks see nearly the same thing. In the same two million shuffles, at least one of the seven looks showed something as rare as this 3 times in 1000.

So chance is not a good explanation, and it is not ruled out. Also, seven is only the number of looks that we *computed*. Our eyes had been over the table before.

**What else could it be?** The metal goes out of each difference, so a difference in the metal is not the cause. Perhaps the apparatus read too high when the first round began, and came down while the spots were done one after the other. That needs all spots with the number 1 to be early and all with the number 10 late. The table does not give the order inside a round. Perhaps it has to do with the place, because the spots are numbered from the top of the cut face to the bottom [@youden1984, Figure 3]. We do not know. If the order had been written down, one more column would answer it.

**How would one find out?** Not with this table. It has made us curious, so it cannot also be the judge. Somebody has to take new spots, write down the time of each analysis, and shuffle the spots before the work. And they have to say beforehand which one picture they will look at. What do you expect to see in it if the cause is the time, and what if it is the place?

## Change one thing

- Look at the first round without the second. Are the results at spot 1 higher than those at spot 10? And in the second round? What does that suggest, and why must you now count nine looks and not seven?
- Leave out the pair with the lone 0.082. What happens to the mean, and what to the count of signs? Which of the two feels a single odd result more?
- Make up 50 differences with your spreadsheet, all from the same bell. Search them for a pattern until you find one. How long does it take?
