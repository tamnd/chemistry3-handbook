---
title: Comparing Two Means
---

::: figure fig:two-opening {fig=f3-08-opening width=1}
One globe, filled with nitrogen from two sources and weighed. The masses are the means of eight and of seven fillings by Lord Rayleigh [@rayleigh1894]. The globe and the bottles are a drawing, not to scale.
:::

In the winter of 1893 Lord Rayleigh filled a glass globe with nitrogen, weighed it, emptied it, and filled it again. For eight of the fillings he made the nitrogen from chemical compounds, such as the oxides of nitrogen. For seven others he took air and removed the oxygen with iron or with a compound of iron. Globe, pressure and temperature were always the same. The table has what the gas weighed, in grams, in the order of the days [@rayleigh1894]. The first row is the nitrogen made from compounds:

| Filling | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Made | 2.30143 | 2.29890 | 2.29816 | 2.30182 | 2.29869 | 2.29940 | 2.29849 | 2.29889 |
| Air | 2.31017 | 2.30986 | 2.31010 | 2.31001 | 2.31024 | 2.31010 | 2.31028 | |

Rayleigh's paper has nine more fillings. Five are an older series of 1892, and four are gas that had been treated with electricity. We leave them out before we compute anything, because they are not the same work. The data lab at the end takes them in again.

The mean of the first row is 2.29947 g and the mean of the second is 2.31011 g. The gas from the air is heavier by 0.0106 g, which is about the mass of a fifth of a drop of water, or half a percent of the gas.

If you have read Chapter 4, you know how the story ends. Rayleigh did not know it. Put yourself at his desk in February 1894, with these fifteen numbers. What do you say to the gap?

1. Half a percent is nothing. In most laboratories people would be glad to agree so well.
2. The fillings from compounds do not agree with each other either. The lowest and the highest are 0.0037 g apart. So the gap is more of the same.
3. Every filling from the air is heavier than every filling from a compound. Chance does not sort numbers so neatly.

The three answers look at three things. The first compares the gap with the mass, the second compares it with the scatter, and the third counts. @fig:two-all-fillings has all fifteen on one axis, so that you can judge for yourself.

::: figure fig:two-all-fillings {fig=f3-08-all-fillings width=1}
Fifteen fillings of one globe. Each dot is one weighing, and the short lines are the two means. Data: [@rayleigh1894].
:::

Now take the magnesium rod of Chapter 4. Its two rounds of analyses differed by 0.0022 percent of magnesium in 0.068, and that is 3 percent of the value. This gap is seven times as large as Rayleigh's, if you count in percent. It took fifty pairs of analyses to be sure of it. So the size in percent cannot be what makes a gap believable, and the first answer goes in the wrong direction.

The second and the third answer can both be made into a number. In this chapter you learn how, for two groups like these and for readings that come in pairs. You also learn what such a number does not tell you. That part needs no formula, and it is the part that people most often get wrong.

## Goals

After this chapter you can:

- judge a gap between two means by its uncertainty;
- find the chance of a gap by counting all the ways to deal the readings into two groups;
- do a $t$ test for two groups and for pairs, and choose between them before you measure;
- give a gap with an interval that holds the true one in 95 of 100 cases;
- say in one sentence what a small $P$ does not mean;
- plan how many readings you need to see a gap of a given size.

## Are you ready?

1. Nine readings have the standard deviation 6 mg. What is the standard uncertainty of their mean? It is in @sec:the-mean-of-many.
2. One weighing scatters by 3 mg and another by 4 mg. By how much does their difference scatter? See @sec:sca-squares-add.
3. Four people sit at a table, and two of them wash up. In how many ways can you choose the two? Write them down.
4. What does the $s$ of ten weighings on one scale not tell you about the scale? @sec:sca-shared-push has the answer.

The answers: 2 mg. 5 mg, for a difference scatters like a sum. Six ways: AB, AC, AD, BC, BD and CD. An error that all ten share, such as a wrong zero, does not show in $s$.

## Predict

In an old study, ten patients got a sleeping drug on some nights and another form of it on others. With the second form they slept longer, by 1.6 hours in the mean. But people differ. In each of the two lists the gain in sleep scatters by about 2 hours from patient to patient. Can the 1.6 hours be chance? Write down yes or no, and what more you would like to see before you decide. The fifth section opens the list and names the study.
