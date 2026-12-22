---
title: Reporting
---

::: figure fig:rep-opening {fig=f3-07-opening width=1}
Four weighings and three reports. Each dot is the mass of the nitrogen in one filling of the same globe. The three bars have the same middle, the mean of the four. Data: [@rayleigh1894].
:::

Between 29 November and 6 December 1893 Lord Rayleigh filled a glass globe four times with nitrogen and weighed it. He had made the gas from nitric oxide. The four masses were 2.30143, 2.29890, 2.29816 and 2.30182 g [@rayleigh1894, page 106 of the Scientific Papers]. Chapter 8 tells what came of them, for they were too light, and no known impurity could explain it. Here we ask for something smaller. How do you write this result down?

Suppose that three chemists get the four numbers and are asked for a report. (The chemists are invented, the numbers are not.) They hand in these three lines:

1. 2.3001 ± 0.0018 g
2. 2.3001 ± 0.0009 g
3. 2.3001 ± 0.0029 g

All three have the same mean. But the third allows a range that is three times as wide as that of the second. Which one is right? Is the first chemist careful, the second one proud of the work, and the third one afraid of being wrong?

Compute it yourself, with what you have from Chapter 3. The standard deviation of the four masses is 0.0018 g, so the first line is right. The mean of four scatters half as much, by 0.0009 g, so the second line is right too. And the third is a range of a kind that you will meet in this chapter. It is made so that it holds the mean of endless weighings in 95 of 100 such cases, and it is right as well.

So nobody made a mistake in the arithmetic. The fault is in all three lines, and it is the same one. The sign ± has three meanings here, and no line says which. Somebody who reads only the first one, and takes it for the uncertainty of the mean, will think that Rayleigh worked half as well as he did.

This chapter is about the last step of a measurement, when your number goes to somebody who was not there. That person sees the digits, the sign ± and perhaps a graph. You will not be in the room to explain them.

## Goals

After this chapter you can:

- let the uncertainty decide how many digits a result gets;
- say what each "±" means that you write, and ask the right question about those of others;
- give a range for a mean of few readings that keeps its promise of 95 in 100;
- round once, at the end, and say what it costs to round earlier;
- build a table and a graph that nobody has to ask you about;
- report a result that is close to zero without hiding it.

## Are you ready?

1. Round 0.0467 to two decimals, and 2.3496 to three. Rounding decimals is in math3:S6, Chapter 3.
2. Find the mean and the standard deviation of 5.1, 5.3, 5.2 and 5.6 g. @sec:a-typical-distance has the way.
3. What is the standard uncertainty of the mean of these four readings? See @sec:the-mean-of-many.
4. A scale rounds to steps of 1 g. Which standard uncertainty does the step leave? See @sec:reading-a-scale.

The answers: 0.05 and 2.350. The mean is 5.30 g and $s$ is 0.22 g. The mean has $u(\bar{x}) = 0.11$ g. The step leaves 0.29 g.

## Predict

A hundred chemists measure the same thing, and each takes two readings. Each one finds the mean, computes $s/\sqrt{2}$ from the two readings, and writes down the range "mean ± two of these". You know that a bell has 95 percent within two standard deviations. How many of the hundred ranges hold the true value? Write down a number. @fig:rep-hundred-intervals counts them.
