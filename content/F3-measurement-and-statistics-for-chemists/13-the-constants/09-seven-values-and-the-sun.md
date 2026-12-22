---
title: Seven values and the Sun
---

**A lab on paper.** You need a computer with a spreadsheet. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

In this chapter you believed three things because we computed them for you: the count of the atoms, the seven values with their Birge ratio, and the fifteen distances to the Sun. Here you do it yourself, with the files. And you ask one question that the text left out. A Birge ratio far above 1 warns you that something is wrong. Does the weighted mean at least come out near the truth?

Write down your guess first. Join the fifteen distances to the Sun with votes, and make the uncertainty wider by the Birge ratio. Then the true length will be ______ of these uncertainties away.

::: lab lab:con-silicon (Seven values and the Sun) {kind=data data=bartl-2017,youden-sp672}

**Get the tables.** They are in the files of this book. Take `spheres.csv`, `budget.csv` and `avogadro.csv` from `data/F3/bartl-2017/extract/`, and `sun.csv` from `data/F3/youden-sp672/extract/`.

**Part one, the balls.**

1. **Count.** The file `spheres.csv` has two balls, and one of them was measured in two laboratories. That makes three sets of $M$, $a_\mathrm{Si}$, $V$ and $m$. Compute $N_\mathrm{A}$ for each set with @eq:con-ball. Mind the units: the edge is in picometres and the volume in cubic centimetres.
2. **Add the budget.** In `budget.csv` each column has six lines and a total. Compute the total from the six lines. Does it fit the printed one?
3. **One ball, two laboratories.** The ball Si28kg01a went to Japan and to Germany. Which lines of the budget are the same measurement for both, and which are not? Compare the two values of $N_\mathrm{A}$ with a joint uncertainty that has only the lines that are *not* shared.

**Part two, two roads.**

4. **Join each road.** The file `avogadro.csv` has nine rows. Leave out the row of CODATA, because it is no measurement of its own. Leave out the ball value of 2011 too, because the same two balls were polished and measured again for the value of 2015. Seven values are left. Compute the mean with votes, $\chi^2$ and $R_\mathrm{B}$ for the three balls, and then the same for the four balances.
5. **Compare the roads.** How many joint uncertainties are the two means apart? And how many, after you have made each uncertainty wider by its own Birge ratio?

**Part three, the Sun.**

6. **Join as you go.** Go down `sun.csv` in the order of the years. After each new result, compute the mean with votes of all results so far, its uncertainty and the Birge ratio. Take half the distance between the two limits as the standard uncertainty.
7. **Ask the truth.** The length of today is 92.9558 million miles. After which years does the mean, with its widened uncertainty, hold it?
8. **The strongest voter.** How many votes does the result of Millstone Hill have, and how many do the nine results before it have together?

:::

## Compare

Do your own work first.

**The balls.** The three sets give 6.022140511, 6.022140517 and 6.022140540, in units of $10^{23}\ \mathrm{mol^{-1}}$. The paper has 513, 516 and 539 in the last three digits. The small rest comes from the rounding of the printed values. All three are lower than the fixed number, by 41, 40 and 36 parts in a thousand million.

**The budget.** The six lines give 23.0, 14.0 and 13.8. The printed totals are 23.0, 14.1 and 14.0. The lines were rounded before they were printed, and more than that we cannot say.

**One ball, two laboratories.** The molar mass, the cell and the empty places belong to the crystal. They were measured once and used by both. The surface, the volume and the mass were measured in each laboratory. (We treat them as fully separate, and the paper has more to say about it.) With only these three lines, Japan has 21.9 and Germany 12.0, so the joint uncertainty is 25. The two values are 1 apart. If you had compared them with the full bars, you would have allowed 27. That is not much more here. But when most of a bar is shared, it is the difference between a test and a compliment.

**The two roads.** In the short form after 6.02214, the balls give 0.621(56), with $\chi^2 = 5.3$ where 2 was expected. The balances give 0.835(45), with $\chi^2 = 7.8$ where 3 was expected. Both have $R_\mathrm{B} = 1.6$. So even inside one road the bars are too short. The means are 3.0 joint uncertainties apart, and 1.8 after the widening (@fig:con-data-two-roads). (If your balls give 0.654(54), the value of 2011 is still in your list.)

::: figure fig:con-data-two-roads {fig=f3-13-data-two-roads width=1}
The two roads, each joined with votes. The thick bars are the uncertainties as computed, and the thin ones are wider by the Birge ratio. The fixed number lies between the two. Computed from the data of [@bartl2017].
:::

**The Sun.** @fig:con-data-sun-with-votes shows the mean as it grew. For a long time it does well. The truth lies inside the widened bar after 1901, when this bar is 15 times as long as at the end, and then from 1931 to the first result of 1950. After the seven results up to 1941, for example, the mean is 92.938(21), with a Birge ratio of 3.8. Then comes the radar of 1958. The mean falls to 92.878(6), and the truth is now 14 widened uncertainties away. At the end, with all fifteen, it is 92.915(12), and the truth is 3.4 away. The Birge ratio is 19.

::: figure fig:con-data-sun-with-votes {fig=f3-13-data-sun-with-votes width=1}
The mean with votes of all results up to each year, from the third result on. (The bar after two results is too long for the page.) Each bar has been made wider by the Birge ratio. One result, that of Millstone Hill, pulls the mean away. Computed from [@youden1984, Table 16].
:::

**The strongest voter.** Millstone Hill gave limits of 0.001 million miles, and so it has a million votes. The nine results before it have 91,000 together. They had no chance. And this is the result with the wishful thinking (@sec:con-an-echo).

Here is what the guess was for. The Birge ratio does its duty: from the start it says that the bars are wrong, and it needs no truth for it. But it makes *all* bars longer by one factor. It does not take a single vote away from the one that is much too short. The weighted mean trusts each author as much as he trusts himself, and so the one who is most wrong about himself rules it. When one value has nearly all the votes, do not compute. Go and ask how it was made.

## Change one thing

- Leave out the result of Millstone Hill. Where does the mean go, and what is the Birge ratio now? Were you allowed to do that, before you knew the truth?
- Give each of the fifteen results one vote. Is the plain mean nearer to the truth than the weighted one?
- Join only the results of 1961. There are three, and two of them agree. What does the Birge ratio tell you, and what does it not tell you?
