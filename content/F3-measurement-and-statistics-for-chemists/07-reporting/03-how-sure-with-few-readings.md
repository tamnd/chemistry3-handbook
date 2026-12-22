---
title: How sure with few readings?
---

At the beginning of the chapter a hundred chemists took two readings each, and each wrote down "mean ± two standard uncertainties". You were asked how many of these ranges hold the true value. With a bell in mind the answer is 95.

We let a computer play the hundred chemists. @fig:rep-hundred-intervals has their ranges side by side, all for the same true value. Count the coloured ones: 30 of the 100 miss it. Other games end with 25 or 36, and over thousands of them the average is 30. So 70 ranges hold the true value. The 95 is not even close.

::: figure fig:rep-hundred-intervals {fig=f3-07-hundred-intervals interactive=hundred-intervals width=1}
A hundred chemists with two readings each. A bar is the range from two standard uncertainties below the mean to two above it. The line is the true value. The bars that miss it are coloured. The longest bars run out of the picture. The readings are simulated, from one bell, and we show a game with the average number of misses.
:::

Look at the bars that miss. Most of them are short. This is where the trouble comes from. With two readings, $s$ is a matter of luck. Sometimes the two lie close together by chance, both on the same side of the true value. Then the chemist gets a small $s$, and with it a small range at the wrong place. The mean is no worse than usual, but it comes with too much confidence.

## Two readings, and no bell at all {#sec:rep-two-readings}

How often do two readings have the true value between them? For this you do not need the bell, a table or a computer.

::: derivation der:rep-two-readings (The chance to have the true value between the readings) {lean="none: a count of four equally likely cases; the powers of two that follow are elementary"}
Take readings that do not depend on each other. Each one lies above the true middle with the chance 1/2 and below it with the chance 1/2.

1. Two readings can fall in four ways: both above, both below, the first above and the second below, or the other way round. All four are equally likely.
2. In the first two cases the true value is outside. In the other two it lies between the readings (@fig:rep-two-readings). So the chance to have it between them is 1/2.
3. Now take $N$ readings. The chance that all lie above is $1/2$ multiplied by itself $N$ times, or $2^{-N}$. For all below it is the same.
4. In all other cases the true value lies between the smallest and the largest reading. The chance is
$$ 1 - 2 \times 2^{-N} = 1 - 2^{1-N}. $$ {#eq:rep-bracket}
:::

::: figure fig:rep-two-readings {fig=f3-07-two-readings width=0.85}
Two readings and the true value, the line in the middle. The four cases are equally likely. In two of them the readings have the true value between them.
:::

So with two readings you have it between them in half of the cases, and with five in 94 of 100. @fig:rep-chance-to-bracket has the numbers up to eight. If you know nothing else about your method, this is a range that you can always give. A report can say, "All five readings lie between 4.1 and 4.4. The true middle lies there too, unless we had the bad luck of one in sixteen." It asks for only two things. The readings must not depend on each other, and they must be as likely too high as too low.

::: figure fig:rep-chance-to-bracket {fig=f3-07-chance-to-bracket width=0.8}
In how many of 100 cases the true middle lies between the smallest and the largest of $N$ readings.
:::

For two readings we can now check the computer. If they lie a distance $d$ apart, each is $d/2$ from their mean. Then $s = d/\sqrt{2}$, and $u = s/\sqrt{2} = d/2$ as well. So "mean ± $u$" reaches from the one reading to the other and holds the true value in 50 of 100 cases, where the bell promises 68. The range of the hundred chemists is twice as wide, and it brings them from 50 to 70.

## A wider factor {#sec:rep-wider-factor}

The question was solved by a chemist. William Gosset had studied chemistry and mathematics, and from 1899 he worked in a brewery in Dublin [@oconnorgosset]. In 1908 he published his answer in a journal, under the name "Student". Some experiments, he wrote there, cannot be repeated often, and one has to judge from a small sample. He had looked for it first with cards. He wrote the heights and the finger lengths of 3000 men on 3000 pieces of cardboard, shuffled them, drew them one by one, and took each four in a row as a sample. That gave him 750 samples of four [@student1908, Section VI].

For each sample he divided the error of the mean by the scatter that this sample itself showed. The quotients do not follow the bell (@fig:rep-fat-tails). Small samples with a small $s$ by luck give huge quotients, and so the curve has fatter tails. Then he found its formula, and the cards agreed with it.

::: figure fig:rep-fat-tails {fig=f3-07-fat-tails width=0.85}
The error of a mean in units of its own $u$. The thin curve is the bell, for a $u$ that is known. The thick one is Student's curve for four readings. Beyond ± 2 the bell has 5 percent of its area, and Student's curve 14 percent.
:::

What you need from his work fits into a table. It gives the factor that brings the promise back to 95 in 100, and @fig:rep-factor-of-student shows how fast this factor falls. It goes by the number of free distances, $N - 1$, that you know from @sec:sca-one-less. Statisticians call this number the [degrees of freedom]{.idx}.

::: law law:rep-few-readings (The range for a mean of few readings) {evidence=xp:rep-rod-in-pairs lean="none: a table of numbers for readings from a bell; the formula of the curve is not used"}
Take $N$ readings that do not depend on each other and that follow the bell. The range
$$ \bar{x} \pm t_{95}\,\frac{s}{\sqrt{N}} $$ {#eq:rep-few-readings}
holds the true mean in 95 of 100 cases. Such a range is a **confidence interval**. The factor $t_{95}$ depends on the number of readings [@jcgm2008, Table G.2]:

| $N$ | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 20 | 101 | endless |
|---|---|---|---|---|---|---|---|---|---|---|
| $N - 1$ | 1 | 2 | 3 | 4 | 5 | 7 | 9 | 19 | 100 | |
| $t_{95}$ | 12.71 | 4.30 | 3.18 | 2.78 | 2.57 | 2.36 | 2.26 | 2.09 | 1.98 | 1.96 |
:::

::: figure fig:rep-factor-of-student {fig=f3-07-factor-of-student width=0.85}
The factor for 95 in 100 against the number of readings. It falls to 1.96, the value for a $u$ that is known. For ten readings or more, 2 is good enough for most purposes.
:::

You find the same numbers in a spreadsheet, where the function has a name like `T.INV.2T`. Give it 0.05 and $N - 1$.

::: example ex:rep-rayleigh (The third chemist)
Rayleigh's four weighings have the mean 2.30008 g and $s = 0.00182$ g. Give a range that holds the mean of endless weighings in 95 of 100 such cases.

1. The standard uncertainty of the mean is $u = 0.00182/\sqrt{4} = 0.00091$ g.
2. Four readings leave three free distances. The table has $t_{95} = 3.18$.
3. The half width is $3.18 \times 0.00091 = 0.0029$ g.

The range is 2.3001 ± 0.0029 g, or from 2.2972 to 2.3030 g. With the factor 2 it would have been ± 0.0018 g, and the promise would have been 86 in 100 and not 95.
:::

By the way, ± 0.0018 g is also what the first chemist wrote. For four readings $2\,s/\sqrt{4}$ is the same number as $s$. The two have nothing to do with each other, and only the words beside the ± can keep them apart.

Does it work with real readings, which do not come from a computer?

::: experiment xp:rep-rod-in-pairs (The rod in pairs)
Youden's rod of magnesium alloy was analysed twice at each of 50 spots [@youden1984, Table 6]. The mean of all 100 results is 0.06776 percent, and we take it as the true value. Treat each pair as a chemist with two readings. The range "mean ± $2u$" holds the value for 40 of the 50 pairs. With $t_{95} = 12.71$ it does so for 46 pairs, and 47 or 48 were foretold.
:::

Four pairs miss it even with the wide factor. They are the four from @sec:how-well-do-you-know-s whose two results agree to the last digit. Their $s$ is zero, so no factor can widen their range. The readings came in steps of 0.001 percent, and a step is something that the law does not know. This is a warning for each day in the lab: when the display shows the same number twice, the doubt is that of the display and not zero.

## What it costs to stop early {#sec:rep-stop-early}

The factor 12.71 looks like a punishment. How wide are the ranges themselves? @fig:rep-width-of-the-range compares them in units of $s$. For two readings the half width is $12.71/\sqrt{2} = 9.0\,s$. A third reading brings it to $2.5\,s$, a fourth to $1.6\,s$, and a fifth to $1.2\,s$. For ten it is $0.7\,s$.

::: figure fig:rep-width-of-the-range {fig=f3-07-width-of-the-range width=0.85}
Half of the 95 percent range of a mean, in units of the standard deviation. The third reading is worth more than all that come after it.
:::

Going from two readings to three makes the range almost four times narrower. No other reading that you will ever take does so much. This is a good reason for the old habit to do everything three times. It is also a reason not to believe that three are plenty: two more cut the range in half again.

There is a second way out. If you know the scatter of your method from many old readings, as in @sec:sca-borrow, use that $s$ and its own number of free distances. Then two new readings are enough for a factor near 2.

## What the 95 percent promises {#sec:rep-what-95-promises}

The number 95 belongs to the recipe. If you use the recipe all your life, about 95 of 100 of your ranges will hold the true value, provided that the readings fit the conditions. You will not learn which ones.

Two other things are often read into it. The first is that the next weighing will lie in the range with a chance of 95 percent. It will not. Rayleigh's range is ± 0.0029 g wide for the *mean*. Single weighings scatter by 0.0018 g around a middle that is itself not well known, and the squares of the two doubts add. A range for the next one has to be $\pm\, 3.18\,\sqrt{0.00182^2 + 0.00091^2} = 0.0065$ g. A study of such misreadings gives another case: the mean of a second series of the same size falls into the first range in 83 of 100 cases, if $u$ is known [@greenland2016, misinterpretation 22].

The second is that a range protects you from a wrong method. All that it knows is the scatter of your readings. If each of Rayleigh's fillings had the same impurity, the four masses would agree as well as they do now, and the range would lie neatly around the wrong value. Chapter 4 is about that case. Chapter 8 shows that it was a real worry for Rayleigh. @fig:rep-three-views-interval puts the parts of the result together.

::: figure fig:rep-three-views-interval {fig=f3-07-three-views-interval width=1}
One result in three views. What you see: a globe that was filled four times, and on the other side of the balance a dummy globe, as in Chapter 4. What the crowd does: the means of many such sets of four, with this one marked. What the symbols say: the mean, the factor, and the range.
:::

::: check chk:few-readings
1. Three titrations need 20.85, 20.90 and 20.80 mL. Give the mean and the range for 95 of 100 cases.
2. In how many of 100 cases do six readings have the true middle between the smallest and the largest?
3. A report has $\bar{x} = 7.42$, $s = 0.12$ and $N = 5$, all in mmol/L. What are $u$ and the 95 percent range?
4. Two readings of a pH meter are both 7.00. The recipe gives the range 7.00 ± 0. What do you say to it?
:::

We now have the number of digits, the meaning of the ± and a range that keeps its word. But all this comes at the end of a computation, and the damage may have been done long before.
