---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture. Three stars can take an evening, and each of them has a hint in the solutions. You need a pencil, squared paper and a calculator. The numbers are invented, unless a problem names a source.

Guess the size of each answer before you compute it.

## First steps

::: exercise exr:vad-three-pairs {level=1 kind=computation}
Three laboratories measured the calcium in two bottles of nearly the same water, in mg/L. The first bottle gave 20.4, 19.1 and 21.4, and the second one 20.0, 19.5 and 20.8.

1. Compute $D$ and $T$ for each laboratory, and their standard deviations.
2. How large is the scatter inside a laboratory, and how large is it between them?
3. How far does one answer of one laboratory scatter for a stranger?
:::

::: exercise exr:vad-one-effect {level=1 kind=computation}
The plan of @fig:vad-eight-runs gave the results 10.2, 9.7, 10.0, 10.5, 8.9, 8.8, 9.1 and 8.8 mg/L, in the order of the runs. One run scatters by 0.3 mg/L.

1. Compute the effects of A and of F.
2. How large is the border at twice the scatter of an effect?
3. Which of the two counts?
:::

::: exercise exr:vad-which-demand {level=1 kind=context views=true}
A town wants to know if its well has less than 50 mg/L of nitrate. Until now it was about 20 mg/L. Three methods are on offer. X scatters by 0.5 mg/L and is 30 mg/L too low on hard water. Y scatters by 5 mg/L and has no bias. Z scatters by 0.1 mg/L, has no bias, and costs a hundred times as much as Y.

1. Which demand follows from the question? Use @eq:vad-third.
2. Which method do you take, and why not the other two?
3. Draw the results of X, Y and Z on one line, with the limit.
4. Next year the well has 44 mg/L. Do you change your choice?
:::

::: exercise exr:vad-four-mornings {level=1 kind=context views=true}
A chromatograph gets one known mixture each morning. The limits are: time 6.0 ± 0.2 minutes, at least 5,000 plates, a tail of at most 1.8, and areas that scatter by at most 2 percent.

| Morning | Time, min | Plates | Tail | Areas, percent |
| --- | --: | --: | --: | --: |
| Monday | 6.02 | 7,400 | 1.2 | 0.8 |
| Tuesday | 6.61 | 7,300 | 1.2 | 0.9 |
| Wednesday | 6.01 | 4,100 | 2.1 | 1.0 |
| Thursday | 6.03 | 7,200 | 1.2 | 4.6 |

1. On which mornings may the machine work?
2. Name one cause for each bad morning. Say where it sits: before the column, in the column, or in the pump.
3. Sketch the peak of Monday and the peak of Wednesday on one axis.
:::

## Two ideas at once

::: exercise exr:vad-two-columns {level=2 kind=data}
Two columns did the same work side by side for three weeks. @fig:vad-problem-columns shows the plates of each morning. The work needs at least 6,000.

::: figure fig:vad-problem-columns {fig=a3-13-problem-new-column width=0.9}
The plates of two columns on 15 mornings. The dashed line is the demand. A model.
:::

1. Read the first and the last value of each column. How many plates does each of them lose in a day?
2. When does each of them fall under the demand, if it goes on like this?
3. P costs 400 and Q costs 500 of your money. What does one day of work cost with each?
4. The seller of Q writes: "12,000 plates, the best column on the market!" Every word is true. What is missing?
:::

::: exercise exr:vad-eight-for-tea {level=2 kind=data}
A team shakes its method for caffeine in tea. @fig:vad-problem-eight has the plan and the results. One run scatters by 1.2 mg/L.

::: figure fig:vad-problem-eight {fig=a3-13-problem-eight-runs width=1}
Seven switches, eight runs and eight results, in mg/L. The numbers are invented.
:::

1. Compute all seven effects.
2. Which of them count, if the border is twice the scatter of an effect?
3. The switch G is the time of shaking, and the changed position is *longer*. What does the sign of its effect tell you about the usual recipe?
4. Which sentence do you write into the recipe?
:::

::: exercise exr:vad-certificate {level=2 kind=context}
*If it were not there.* A school buys a used balance. In the box lies a certificate, three years old: "error less than 0.01 g". The teacher says: "Good, then we need no test."

1. Which of the three doors of @fig:vad-first-day does the paper cover?
2. Think the certificate away. Which two tests would you do on the first day, with things that a school has?
3. Now put the certificate back. Which of your two tests does it save you?
:::

::: exercise exr:vad-two-clouds {level=2 kind=data}
*Which box?* Two trials had 20 laboratories each, with two samples. In the trial X the sums scatter by $s_T = 8.0$ and the differences by $s_D = 2.0$. In the trial Y they are 5.0 and 4.5. All numbers are in mg/L.

1. Compute the scatter inside and between the laboratories for both trials.
2. Sketch the two clouds.
3. In one trial each laboratory had made its own standard. In the other one all used a common standard, but the injection was done by hand. Which is which?
4. Which of the five boxes of an instrument, source, sample, selector, detector or number, would you look at in each trial?
:::

## An evening's work

::: exercise exr:vad-derive-pairs {level=3 kind=derivation}
A laboratory measures each of its $n$ samples twice. The samples differ widely, but the scatter $s$ of a reading is the same for all.

1. Show that $s = \sqrt{\sum D^2/(2n)}$, where $D$ is the difference of the two readings of one sample.
2. In @eq:vad-two-samples we used the standard deviation of $D$, and here we use the plain squares of $D$. Why is this right here, and why would it be wrong for two bottles?
3. Use the formula for the differences 0.4, −0.2, 0.1, −0.5 and 0.3 mg/L.
4. The second reading was always done in the afternoon, and the lamp falls during the day. What does your formula do then?
:::

::: exercise exr:vad-derive-effect {level=3 kind=derivation}
1. Derive from the rule for variances that an effect of the plan with eight runs scatters by $s/\sqrt 2$.
2. How far does an effect scatter if you do one usual run and one run for each switch? How far, if you do every one of these runs $m$ times?
3. For which $m$ is the plain way as sure as the plan? How many runs is that?
4. There are plans with $N$ runs for $N-1$ switches, for $N = 4, 8, 12, 16$. Find the scatter of an effect for each $N$, and the number of runs that the plain way needs for the same sureness. What do you see?
:::

::: exercise exr:vad-alarms-a-year {level=3 kind=estimation}
A laboratory works on 250 days in a year. Every morning it looks at four numbers of its machine. A stop costs two hours of a person.

1. How many false alarms does it get in a year with limits at two standard deviations? How many at three?
2. How many hours does this cost?
3. A real fault shifts one number by three standard deviations. With which chance does each of the two limits see it on the first morning? Half of the readings of a normal curve lie above its middle, and 84 percent lie above the point one standard deviation below it.
4. A missed fault costs the work of a day, 40 hours for five people, and there are about six real faults in a year. Which limits are cheaper?
:::

::: exercise exr:vad-what-to-pay {level=3 kind=estimation}
*What would you pay for?* You have money for eight runs. One run scatters by $s$. There are two plans.

*The wide plan:* seven switches, by the plan of @fig:vad-eight-runs.

*The deep plan:* only the three switches that you fear most. Two usual runs, and two runs for each of the three.

1. How far does an effect scatter in each plan?
2. The wide plan is better in both, in the number of switches and in the sureness. Name two things that the deep plan can do and the wide one cannot.
3. You fear that the warmth and the solvent help each other. Make a third plan with eight runs for only these two switches. What does it tell you?
4. Which plan do you buy for a recipe that goes to twenty schools? Which one for a recipe that only you use?
:::

::: exercise exr:vad-sixth-group {level=3 kind=data}
A sixth group comes in the sixth week and measures the two bottles of @lab:vad-five-groups. It finds 81 mg/L for A and 80 mg/L for B. The first five groups are real [@harcher2025], and the sixth is invented.

1. Draw the dot into your chart. What did this group do well, and what went wrong?
2. Compute $s_T$, $s_D$ and both kinds of scatter for six groups.
3. The ratio of the variances is now far above 5.05, the border for 5 and 5 free distances. Does this prove that *the first five groups* differ from each other?
4. Which mean do you print for drink A, and what do you write beside it?
5. What would you ask the sixth group?
:::

::: exercise exr:vad-kitchen-scale {level=3 kind=estimation}
You want to know if a kitchen scale is good enough for a cake, and if it is good enough for a dye. It shows steps of 1 g. For a cake 5 percent of 100 g are allowed, and for the dye 5 percent of 2 g. You have twenty coins. In @sec:sca-two-that-agree you met 2,000 coins of this kind: their mean is 7.52 g, and one coin scatters by 0.034 g.

1. Write the two demands as uncertainties in g, with the rule of a third.
2. How well do you know the mass of all twenty coins? Is this good enough as a standard for a scale with steps of 1 g?
3. How do you test bias, repeatability and the straight line of the scale with nothing but the coins?
4. The scale shows 0 for one coin that you lay down gently, and 8 for one that you drop. What does this say about small amounts?
5. For which of the two uses is the scale good?
:::

::: exercise exr:vad-ninety-nine {level=3 kind=context views=true}
A shop on the internet sells strips that show nitrate in the water of a well: "Over 50 mg/L or not. Right in 99 percent of all cases!" Suppose that this is true in this way: from 100 wells over the limit the strip finds 99, and from 100 wells under it the strip calls 99 good. In your district 10 of 1,000 wells are over the limit.

1. Make a table or a drawing for all 1,000 wells. How many strips cry "over"?
2. How many of those wells are in truth over the limit?
3. "Right in 99 percent" leaves out at least three things that a list of demands asks for. Name them.
4. A person whose strip cries "over" asks you what to do. What is a good second test, and why is a second strip of the same box not the best one?
:::
