---
title: Problems
---

One star is a first step, and two stars need two ideas. Three stars can take an evening, and each of these problems has a hint in the solutions. Before you compute a scatter, look at the readings and guess it. The guess gets better with each problem, and it warns you when a finger slipped on the calculator.

## First steps

::: exercise exr:sca-five-titres {level=1 kind=computation}
Five titrations of one solution need 10.12, 10.15, 10.11, 10.18 and 10.14 mL. Find the mean and the standard deviation by hand. How far may a sixth titration lie from the mean, typically?
:::

::: exercise exr:sca-which-is-wider {level=1 kind=data}
@fig:sca-problem-which-is-wider has three histograms with 40 readings each. All three have the mean 7. Put them in order, the smallest standard deviation first. No computing is needed. Say what you looked at.
:::

::: figure fig:sca-problem-which-is-wider {fig=f3-03-problem-which-is-wider width=1}
For @exr:sca-which-is-wider. Three sets of 40 readings with the same mean. The bins have the width 1, and the numbers are made up.
:::

::: exercise exr:sca-outside-two {level=1 kind=computation}
A method gives readings that follow the bell. You take 60 of them. How many do you expect farther than two standard deviations from the mean, and how many farther than three? You find five beyond two. Do you call for help?
:::

::: exercise exr:sca-third-of-s {level=1 kind=computation}
How many readings do you need for a mean that is good to a third of $s$, and how many for a tenth of $s$? One reading takes 6 minutes. What does each of the two plans cost you in time?
:::

## Two ideas at once

::: exercise exr:sca-without-the-lone {level=2 kind=data}
Leave out the lone result 0.082 of the rod. The 100 results add to 6.776 percent, and the sum of their squared distances is 912.24 in units of $(0.001\ \%)^2$. Find the mean and the standard deviation of the other 99. You do not need the list. How many of the new $s$ does the lone result lie from the new mean? Look for it in @fig:sca-magnesium-and-the-bell.
:::

::: exercise exr:sca-digits {level=2 kind=derivation}
In the last digit of a display all ten digits 0 to 9 are equally likely. Show that their standard deviation is $\sqrt{8.25}$. Why do you divide by 10 here and not by 9?
:::

::: exercise exr:sca-class-of-paper {level=2 kind=data}
In a school class, 23 students measured the thickness of the paper of one book, four times each [@youden1984, Table 2]. @fig:sca-problem-class-of-paper has the 92 results. Their standard deviation is 0.0038 mm. The 23 means of four have a standard deviation of 0.0032 mm. What does the law of @sec:the-mean-of-many foretell for the means? What do the four results of one student share?
:::

::: figure fig:sca-problem-class-of-paper {fig=f3-03-problem-class-of-paper width=0.8}
For @exr:sca-class-of-paper. The thickness of one sheet, found 92 times by 23 students. Bins of 0.002 mm. A twenty-fourth student is left out, because one of her readings was a gross mistake. Data: [@youden1984, Table 2].
:::

::: exercise exr:sca-three-value-world {level=2 kind=derivation}
Build the next larger world. Each reading is 0, 1 or 2, and all three are equally likely. Write down all nine samples of two readings and compute $s^2$ for each. Show that the average of the nine is the true mean square distance. What do you get if you divide by $N$?
:::

::: exercise exr:sca-means-of-ten {level=2 kind=computation}
A machine in a factory weighs ten tablets at a time and prints only their mean. The printed means scatter by 1.5 mg. By how much does a single tablet scatter? Which assumption did you make, and what could be wrong with it in a factory?
:::

::: exercise exr:sca-range-of-ten {level=2 kind=estimation views=true}
@fig:sca-problem-range-of-ten shows ten results of the rod. Estimate their standard deviation with a ruler and no calculator. (For ten readings from a bell, the distance from the lowest to the highest is about three standard deviations.) Then compute $s$ from the numbers and compare. They are the first ten, at the start of the chapter.
:::

::: figure fig:sca-problem-range-of-ten {fig=f3-03-problem-range-of-ten width=0.8}
For @exr:sca-range-of-ten. The ten results of bar 1 from the first round. Data: [@youden1984, Table 6].
:::

::: exercise exr:sca-which-crowd {level=2 kind=data views=true}
A paper says "the volume was 5.0 ± 0.1 mL, from 20 readings", and it does not explain the ±. @fig:sca-problem-which-crowd has three crowds of 20 readings. Which one belongs to the paper if the 0.1 mL is the standard deviation $s$? Which one belongs to it if the 0.1 mL is $s/\sqrt{N}$? What should the paper have written?
:::

::: figure fig:sca-problem-which-crowd {fig=f3-03-problem-which-crowd width=0.85}
For @exr:sca-which-crowd. Three crowds of 20 readings on one scale, in mL. The numbers are made up. Each dot is a reading.
:::

## An evening's work

::: exercise exr:sca-two-hills {level=3 kind=data}
Two bags of coins are poured together. In each bag the masses follow a bell with the same $s$, and the two means are a distance $D$ apart. @fig:sca-problem-two-hills has the mixture for three values of $D$. From which $D$ on do you see two hills? Find it with a reason, and not only from the picture. Then look at the packages 3 and 4 of @fig:sca-eight-packages, where one coin scatters by 0.034 g. Would a histogram of these two packages have two hills?
:::

::: figure fig:sca-problem-two-hills {fig=f3-03-problem-two-hills width=1}
For @exr:sca-two-hills. Two bells of the same width and their sum, for three distances $D$ between the means.
:::

::: exercise exr:sca-least-squares {level=3 kind=derivation}
Show that for each number $a$
$$ \sum_{i=1}^{N} (x_i - a)^2 = \sum_{i=1}^{N} (x_i - \bar{x})^2 + N\,(\bar{x} - a)^2. $$
What does this say about the curve in @fig:sca-sample-mean-is-too-near? Use it to get the 25.7 of that figure from the 18.
:::

::: exercise exr:sca-short-ruler {level=3 kind=context}
A class measures the length of a table 400 times. The readings scatter by 2 mm, and the class reports $1200.3 \pm 0.1$ mm. All of them used the same wooden ruler of 1 m, and later somebody finds that it is 1 mm too short. How far is the mean from the truth, and in which direction? From how many readings on was more work of the same kind no longer worth it? Write one sentence that the class should have added to its report.
:::

::: exercise exr:sca-how-many-tosses {level=3 kind=estimation}
You want to show that a coin gives heads in half of all tosses, and you want the share of heads to be good to 0.01. How many tosses do you need, and how long would you sit there? How many for 0.001? Start with the scatter of a single toss, if heads counts 1 and tails counts 0.
:::

::: exercise exr:sca-share-of-the-package {level=3 kind=data}
A single coin scatters by 0.034 g inside its package, and the packages differ by $s_g = 0.0073$ g. What share of the scatter of one coin, counted in squares, comes from the package? You weigh $N$ coins of one package. From which $N$ on does the package matter more than the coins? What would you do with your time from there on?
:::

::: exercise exr:sca-two-and-zero {level=3 kind=context}
A report says: "The nitrate in the well is 31 mg/L ($N = 2$, $s = 0$)." The display shows whole milligrams in a litre. You know from other wells that this method scatters by 2 mg/L. How often do two readings agree by chance? What would you write in place of $s = 0$? The limit for drinking water in this problem is 35 mg/L. Would you call the well safe?
:::
