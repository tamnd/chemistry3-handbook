---
title: Problems
---

The stars count the steps. One star needs one idea of this chapter in a new case. Two stars need two ideas, or one idea and some data. With three stars you have to find the way yourself, and there is a hint in the solutions. Before you compute a split, look at the dots and guess which of the two parts is larger. When you have it, test that $s_\mathrm{R}$ is larger than each part and smaller than their sum.

## First steps

::: exercise exr:man-read-two-parts {level=1 kind=context views=true}
@fig:man-problem-two-parts has two trials with the same powder. In which trial is $s_\mathrm{r}$ larger, and in which is it $s_\mathrm{L}$? You may order more work. For which trial do you ask for more portions, and for which one do you look for more laboratories? For each trial, tell a short story of what may happen to the substance on its way from the powder to the instrument.
:::

::: figure fig:man-problem-two-parts {fig=f3-11-problem-two-parts width=1}
For @exr:man-read-two-parts. Two trials, each with five laboratories and four results from each. The numbers are made up.
:::

::: exercise exr:man-five-milligrams {level=1 kind=computation}
A food has 5 mg of a vitamin in 1 kg. By how many percent do good laboratories differ, after the rule of Horwitz? One of them reports 4.1 mg/kg and another 5.6. Do they disagree?
:::

::: exercise exr:man-one-score {level=1 kind=data}
Five laboratories have measured a sample with a known value of 50.0 mg/kg. Before the trial the sender fixed the width $\sigma = 3.0$ mg/kg. Read the results from @fig:man-problem-scores and give each laboratory its score. Who gets a letter from the sender?
:::

::: figure fig:man-problem-scores {fig=f3-11-problem-scores width=0.95}
For @exr:man-one-score. The results of five laboratories. The green line is the known value. The numbers are made up.
:::

::: exercise exr:man-lead-in-paint {level=1 kind=computation}
A buyer of toys accepts at most 90 mg of lead in 1 kg of paint. The seller has a report with 84 mg/kg, and the buyer has one with 101 mg/kg for the same paint. Each comes from one good laboratory. What scatter does the rule of Horwitz give for this amount? Do the two reports disagree? What can you say about the limit?
:::

::: exercise exr:man-join-three {level=1 kind=computation}
Three methods give 12.1(1), 12.4(2) and 11.9(2) g for the same thing. Find the weighted mean and its uncertainty. Then compute $\chi^2$ and the Birge ratio. Would you print the result?
:::

## Two ideas at once

::: exercise exr:man-hundred-percent {level=2 kind=derivation}
Show from @eq:man-horwitz that the scatter doubles each time the amount falls by a factor of 100. Then find the mass fraction at which the rule gives a scatter of 100 percent. Write it in ng in 1 kg. What does such a scatter mean for a report?
:::

::: exercise exr:man-how-many-laboratories {level=2 kind=computation}
You want the common value of a trial to be good to 2.5 percent, as a standard uncertainty. Each laboratory sends one result, and they scatter as the rule of Horwitz says. How many laboratories do you need for 1 percent of salt in bread? How many do you need for 1 mg of a metal in 1 kg of bread? Which condition does your answer need?
:::

::: exercise exr:man-ten-laboratories {level=2 kind=data}
In @ex:man-iodine we left out the laboratory L103, because it reported only two results, 117 and 93 mg/kg. Put it back. The nine others have squares $s^2$ that add up to 373.3, with two degrees of freedom each. The ten means scatter with the standard deviation 28.3 mg/kg, and on average a laboratory has 2.9 results. Find $s_\mathrm{r}$, $s_\mathrm{L}$ and $s_\mathrm{R}$ for the ten. What changes, and why? Can you also put L152 back, which has the single result 140?
:::

::: exercise exr:man-below-zero {level=2 kind=computation}
Four laboratories report two results each, in mg/L: 10.1 and 10.7, 10.6 and 10.0, 10.2 and 10.9, 10.7 and 10.1. Find $s_\mathrm{r}$ and then $s_\mathrm{L}$. What stands under the root, and what do you write in the report of the trial?
:::

::: exercise exr:man-draw-the-crowd {level=2 kind=estimation views=true}
Draw a trial with four laboratories and four results from each, by hand, for $s_\mathrm{r} = 1$ and $s_\mathrm{L} = 4$. Draw a second one for $s_\mathrm{r} = 4$ and $s_\mathrm{L} = 1$. The true value is 50 in both. Compute $s_\mathrm{R}$ for each. If somebody removes the names of the laboratories from your two drawings, can you still tell them apart?
:::

::: exercise exr:man-medians {level=2 kind=data}
Twelve laboratories measured the iodine in a dry cat food. Their means are 0.70, 2.82, 2.90, 3.18, 3.41, 3.43, 3.53, 3.90, 3.96, 4.04, 4.05 and 30.51 mg/kg (@fig:man-problem-medians). Find the mean and the median. Then leave out the two laboratories at the ends and find both again. NIST has 3.23 mg/kg. Which common value would you print, and what would you print beside it?
:::

::: figure fig:man-problem-medians {fig=f3-11-problem-medians width=1}
For @exr:man-medians. Twelve means for the iodine in one cat food. The axis is cut between 5 and 30. Data: [@phillips2016, Table 2].
:::

::: exercise exr:man-equal-votes {level=2 kind=derivation}
All $N$ values of a trial have the same uncertainty $u$. Show that the weighted mean is then the plain mean, that its uncertainty is $u/\sqrt{N}$, and that the Birge ratio is $s/u$. Here $s$ is the standard deviation of the $N$ values.
:::

::: exercise exr:man-too-good {level=2 kind=context}
Six laboratories send values with their uncertainties, and the Birge ratio comes out as 0.4. Somebody says: "Excellent, they agree better than they had to." Give three possible reasons that are less pleasant. How can you find out which one is true?
:::

## An evening's work

::: exercise exr:man-one-in-a-trillion {level=3 kind=estimation}
A substance makes up one part in a million million of a food, $C = 10^{-12}$. What scatter does the rule of Horwitz give? In @fig:man-problem-trillion a bell with this width is drawn around the true value. What is wrong with the picture? What would the results of a hundred laboratories look like, and how would you give a common value and its scatter?
:::

::: figure fig:man-problem-trillion {fig=f3-11-problem-trillion width=0.85}
For @exr:man-one-in-a-trillion. The bell that belongs to the rule at one part in a million million.
:::

::: exercise exr:man-above-the-limit {level=3 kind=estimation}
A rule allows at most 10 µg of a mould poison in 1 kg of flour. A good laboratory finds 13 µg/kg in one portion. Take the scatter from the rule of Horwitz. How often would a laboratory find 13 or more in a flour with exactly 10? Above which result can you say with 95 percent confidence that the flour has more than 10? And if four laboratories had found 13 in the mean? Think of the miller, and then think of the person who eats the bread. Which of them should pay for the doubt?
:::

::: exercise exr:man-repeat-or-second-house {level=3 kind=derivation}
Each portion that is analysed costs 50 dollars, and each new laboratory costs 100 dollars more, for the parcel and the paper. You have 1200 dollars. You send to $p$ laboratories, and each makes $N$ results. Show that the uncertainty of the common value is $\sqrt{(s_\mathrm{L}^2 + s_\mathrm{r}^2/N)/p}$. Find the best plan for the iodine, with $s_\mathrm{L} = 12.9$ and $s_\mathrm{r} = 6.8$ mg/kg. Then find it for a method with the two numbers exchanged. Can you find a formula for the best $N$?
:::

::: exercise exr:man-changed-method {level=3 kind=data views=true}
Six laboratories measured two known samples with an old method and with a new one. These are their results in mg/kg.

| Laboratory | 1 | 2 | 3 | 4 | 5 | 6 |
| --------------------------- | ---- | ---- | ---- | ---- | ---- | ---- |
| Known 80.0, old method | 78 | 83 | 75 | 85 | 81 | 79 |
| Known 80.0, new method | 74.5 | 76.0 | 73.8 | 76.4 | 75.3 | 74.8 |
| Known 40.0, old method | 39.2 | 41.1 | 37.4 | 42.6 | 40.8 | 39.5 |
| Known 40.0, new method | 34.9 | 35.6 | 34.6 | 36.0 | 35.2 | 34.9 |

Compare the two methods. Which one do you take to say if a sample has more than another one, and which one to say how much there is? What does the new method do to the substance: does it lose a share, or a fixed amount? Draw a picture of what may happen in the flask. May you correct the new results, and by what?
:::
