---
title: Problems
---

The stars count the steps. One star needs one idea of this chapter in a new case. Two stars need two ideas, or one idea and some data. With three stars you have to find the way yourself, and there is a hint in the solutions. Before you compute anything, draw the readings as dots on a line. The dots often have the answer, and the number then only says how much. For the limits of $G$ use the table in @sec:odd-grubbs-test.

## First steps

::: exercise exr:odd-seven-titres {level=1 kind=computation}
Seven titrations of one vinegar took 18.42, 18.45, 18.39, 18.44, 14.83, 18.41 and 18.46 mL. Find the mean, the median and the MAD. Then the chemist looks at the printed slip of the instrument, and the fifth volume is 18.43 mL. What happened? Repair the value, with a remark, and compute the three numbers again. Which of them had already told the truth?
:::

::: exercise exr:odd-name-the-cause {level=1 kind=context views=true}
@fig:odd-problem-four-pages has four pages of a notebook. Each has one far value and one remark. Name the cause on each page. Which value may be repaired, which may be left out, and which has to stay? For (c) and (d), say what the light or the lead did.
:::

::: figure fig:odd-problem-four-pages {fig=f3-10-problem-four-pages width=1}
For @exr:odd-name-the-cause. Four pages with one far value each. The numbers are made up.
:::

::: exercise exr:odd-four-heaps {level=1 kind=context views=true}
All four heaps in @fig:odd-problem-four-heaps have nine readings and the mean 5. Their medians and MADs are, in another order, 5 and 3, 6 and 1, 5 and 1, 4 and 1. Which pair belongs to which heap? Try it by eye before you count. For each heap, tell a story from a laboratory that could have made it.
:::

::: figure fig:odd-problem-four-heaps {fig=f3-10-problem-four-heaps width=1}
For @exr:odd-four-heaps. The triangle marks the mean.
:::

::: exercise exr:odd-titre-off {level=1 kind=computation}
Four titres are 21.36, 21.41, 21.38 and 21.55 mL. The last one looks wrong. Compute $G$ and compare it with the limit. The chemist makes a fifth titration and gets 21.39 mL. Compute $G$ again. What has the fifth reading done, and may the 21.55 now go?
:::

::: exercise exr:odd-class-paper {level=1 kind=data}
In Chapter 1 a class of 24 measured the thickness of paper, each student four times [@youden1984]. The 96 results have the mean 0.0768 mm and $s = 0.00487$ mm. The smallest is 0.0466 mm, and the student who wrote it down has 0.0759, 0.0766 and 0.0772 mm as her other three. Compute $G$ of the 0.0466, first in the class of 96 (the limit is 3.37) and then among her own four. Which of the two tells you more? Which slip of the pen could have made it?
:::

## Two ideas at once

::: exercise exr:odd-leaves-the-crowd {level=2 kind=derivation}
The first four results of the flour are 2.9, 3.1, 3.4 and 3.4 µg/g. A fifth one comes, and it is larger. From which value on does the mean of the five lie above all of the other four? @fig:odd-problem-fifth-reading lets you guess. Then do it for any set. The largest of $n$ readings lies a distance $a$ above their mean. How far above the largest must one more reading lie?
:::

::: figure fig:odd-problem-fifth-reading {fig=f3-10-problem-fifth-reading width=0.8}
For @exr:odd-leaves-the-crowd. The mean and the median of five results. Four of them stay where they are, and the fifth moves. Data: [@possolo2015, example E22].
:::

::: exercise exr:odd-twenty-seven {level=2 kind=derivation}
Go back to the die of @sec:odd-count-it, with the readings $-1$, 0 and $+1$ and the truth 0. This time you report the middle one of three throws. @fig:odd-problem-27-medians has it for all 27 sets. Check three cells of your own choice. How far off is the middle one, as the root of the mean of its squares? Put it in a row with the mean of all three, the best two and one single throw.
:::

::: figure fig:odd-problem-27-medians {fig=f3-10-problem-27-medians width=0.8}
For @exr:odd-twenty-seven. The middle one of three throws. The rows are the second throw and the columns the third.
:::

::: exercise exr:odd-three-coins {level=2 kind=estimation}
Statisticians weighed 2000 new coins of one euro. The mean is 7.5212 g with $s = 0.0344$ g, and their paper names three outliers, with 7.201, 7.656 and 7.752 g [@shkedy2006]. On the bell, 2.7 of 1000 readings lie more than 3 standard deviations from the mean, 0.47 of 1000 more than 3.5, and 0.063 of 1000 more than 4. How many honest coins do you expect beyond each of these borders? Which of the three in @fig:odd-problem-three-coins need a story of their own?
:::

::: figure fig:odd-problem-three-coins {fig=f3-10-problem-three-coins width=1}
For @exr:odd-three-coins. The three coins, and the bell with the mean and the $s$ of all 2000. Data: [@shkedy2006].
:::

::: exercise exr:odd-one-in-ten {level=2 kind=computation}
A laboratory reads the same standard twenty times. The results are spread as evenly as a bell can be. They lie at 50 mg/L plus and minus 0.06, 0.19, 0.32, 0.45, 0.60, 0.76, 0.93, 1.15, 1.44 and 1.96 mg/L. The house rule says that the farthest one in ten is dropped, so the two at the ends go (@fig:odd-problem-one-in-ten). Compute $s$ before and after. What happens to the mean? Who is harmed by the rule, and what does the laboratory see if it uses the rule a second time?
:::

::: figure fig:odd-problem-one-in-ten {fig=f3-10-problem-one-in-ten width=1}
For @exr:odd-one-in-ten. Twenty readings, and what is left of them. The numbers are made up.
:::

::: exercise exr:odd-after-lunch {level=2 kind=data}
Six titrations of one sample gave 25.12, 25.16 and 25.13 mL in the morning and 25.42, 25.44 and 25.41 mL after lunch (@fig:odd-problem-after-lunch). Compute the mean, $s$ and $G$. What does the test of Grubbs say? Would you report the mean? Name three things that can change during a lunch, and for each say what a titration would show the next morning.
:::

::: figure fig:odd-problem-after-lunch {fig=f3-10-problem-after-lunch width=0.8}
For @exr:odd-after-lunch. The numbers are made up.
:::

::: exercise exr:odd-rule-for-drops {level=2 kind=context}
A chemist is looking for the mass of one drop of water. She will let 20 drops fall into a small cup on a balance and do this ten times. Write her a sheet of rules for far values before she begins: at least three, and each must pass the test of @sec:odd-rule-first. Then write one that sounds good and fails the test.
:::

::: exercise exr:odd-one-set-in-ten {level=2 kind=estimation}
A laboratory makes ten sets of measurements on a day, and nobody makes a mistake. Each set goes through the test of Grubbs with the limit for 5 percent. On how many days is at least one good reading marked? Guess first. Then change the limit, so that this happens on one day in twenty. What do you pay for it?
:::

::: exercise exr:odd-pond {level=2 kind=estimation}
A pond has eleven parts of the same size, each with 1000 m³ of water. One sample is taken from each (@fig:odd-problem-pond). In µg of lead per litre they have 2.4, 3.1, 2.8, 3.6, 2.2, 2.9, 3.3, 2.6, 3.0, 2.7 and 60. How much lead is in the pond? Do it with the mean and with the median. Which one is right, and for which question is the other one better? What do you do before you print either?
:::

::: figure fig:odd-problem-pond {fig=f3-10-problem-pond width=0.8}
For @exr:odd-pond. The pond from above, with µg of lead per litre at each spot. The numbers are made up.
:::

## An evening's work

::: exercise exr:odd-two-far-ones {level=3 kind=derivation}
Of $N$ readings, $N - 2$ are equal, and the other two lie at the same place, a distance $d$ away. Show that $G^2 = \dfrac{(N-1)(N-2)}{2N}$, whatever $d$ is. Compute it for $N = 10$ and compare it with the limit. From which $N$ on can the test see the two at all? (The limits for 16, 17 and 18 readings are 2.586, 2.620 and 2.652.)
:::

::: exercise exr:odd-always-one-u {level=3 kind=derivation}
The mean of the flour is 4.28 with $u = 1.08$ µg/g, and without the 28.95 it is 3.21. The difference is 1.07, almost exactly one $u$. Is this an accident? Let $N - 1$ readings be equal and one lie a distance $d$ away. Compute the shift of the mean and the standard uncertainty of the mean. What does it say about a person who reports "4.28 ± 1.08" and never looks at the dots?
:::

::: exercise exr:odd-river {level=3 kind=context}
A sensor in a river writes down the oxygen every hour. In light the water plants make oxygen, and in the dark they and all other living things only use it. The program of the sensor treats each value below 4 mg/L as a fault and deletes it (@fig:odd-problem-river). At the end of a warm week many fish are dead, and the report says that the oxygen had a mean of 7.3 mg/L and never fell below 4. What went wrong? Write a better rule for the program. How would you find out if a low value is a fault or the truth?
:::

::: figure fig:odd-problem-river {fig=f3-10-problem-river width=1}
For @exr:odd-river. Three days of oxygen. The hours from 18 to 6 are grey, and the rings are the values that the program deletes. The curve is made up.
:::

::: exercise exr:odd-two-kinds-of-coins {level=3 kind=computation}
A box has eleven coins of 2.50 g and nine that look the same and have 3.11 g. Compute the mean, $s$, the median and the MAD. Two coins of the first kind are exchanged for two of the second. Compute the four numbers again. Which of them jumped? The median was praised in this chapter because it stands firm. Why does it not do so here, and what do you do instead?
:::

::: exercise exr:odd-until-two-agree {level=3 kind=derivation}
"Titrate until two agree" is a rule in many schools. Play it with the die: throw until some number, $-1$, 0 or $+1$, has come twice, and report this number. How many throws does it take on the average? How far off is the answer, as the root of the mean of its squares? Compare it with one single throw. What did the other throws buy?
:::
