---
title: The flour, with a limited vote
---

**A lab on paper.** You need a computer with a spreadsheet and the 24 results of the flour. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

In @sec:odd-four-ways a value had all of its vote or none. The mean lets 28.95 vote like every other result, and if you strike it out, the vote is gone. The median lets each result say only "above" or "below". Is there something between these?

There is. The chemists who first printed the flour recommend it, and NIST uses it for this set [@possolo2015, example E22]. Each result may pull at the middle, but only up to a limit. A result that lies farther out pulls as hard as one at the limit, and no harder. We call this the limited vote (@fig:odd-lab-three-pulls). Its name in the books is the estimator of Huber, after the statistician who proposed it.

::: figure fig:odd-lab-three-pulls {fig=f3-10-lab-three-pulls width=1}
The pull of one result at the middle, against its distance from the middle. For the mean it grows without end. For the median only the side counts. The limited vote grows at first and then stays level.
:::

And there is a second question. For the mean you have a formula for the uncertainty. For such a new rule you have none. How do you find its uncertainty?

Write down a guess first. The mean of all 24 is 4.28 µg/g, and the median is 3.39. The limited vote will give ______.

::: lab lab:odd-flour (The flour, with a limited vote) {kind=data data=tn1900-flour}

**Get the numbers.** The 24 results stand at the start of this chapter. They are also in the file `data/F3/tn1900-flour/extract/flour.csv` of this book, and in Example E22 of NIST Technical Note 1900 [@possolo2015]. If your computer writes decimals with a comma, change the points into commas first.

**Your work.**

1. **The four rows.** Compute the table of @sec:odd-four-ways again. If your numbers agree with ours, the list is typed in well.
2. **The borders.** Start at the median, 3.385, with the width $1.4826\,\text{MAD} = 0.526$. Go 1.5 widths down and 1.5 widths up. These are the two borders.
3. **The pull.** Write a second column. A result between the borders stays as it is. A result outside is replaced by the border that is next to it. Take the mean of this column. It is your new middle (@fig:odd-lab-limited-vote).
4. **Again.** Put the borders 1.5 widths to each side of the new middle. The width stays the same. Go back to the *first* column and repeat step 3. Stop when the middle no longer changes in the third decimal.
5. **Another limit.** The 1.5 is a choice. Repeat the work with 1, 2 and 3 widths.
6. **Draw again.** Now the uncertainty. Let the computer draw a new list of 24 from your list, one after the other, and each drawn result goes back before the next draw. So some results come twice or three times, and others are missing. In a spreadsheet with the results in A1 to A24, each cell of the new list is `=INDEX($A$1:$A$24, RANDBETWEEN(1,24))`. Make 200 such lists, and compute the mean and the median of each. How do the 200 means scatter, and how do the 200 medians? Draw both as dots or bars.
7. **The report.** Write two sentences that a stranger can use: the result, its uncertainty, the rule, and what happened to the far values.

::: figure fig:odd-lab-limited-vote {fig=f3-10-lab-limited-vote width=1}
Steps 2 and 3. Above: the 24 results with the borders 1.5 widths from the median. Seven lie outside. Below: they stand on the borders, and the mean of this row is the new middle. Data: [@possolo2015, example E22].
:::

:::

You never change the first column. The second one is a tool for the calculation, and nobody claims that these numbers were measured. This is what makes it different from the silent repair of @pit:odd-silent-repair.

## Compare

Do your own work first.

- **The limited vote.** The first borders are 2.60 and 4.17. Seven results lie outside, five below and two above (@fig:odd-lab-limited-vote). The middles are 3.385, 3.255, 3.219, 3.210 and so on, and they stop at 3.207. At the end the borders are 2.42 and 4.00, and six results have a limited vote: 2.2, 2.2, 2.4, 2.4, 5.28 and 28.95. NIST has 3.21 µg/g from a program for the same rule.
- **Another limit.** The table has the results in µg/g.

| Limit, in widths | 1 | 1.5 | 2 | 3 | no limit |
| --- | --- | --- | --- | --- | --- |
| Limited vote | 3.25 | 3.21 | 3.21 | 3.26 | 4.28 |

From 1 to 3 widths the result moves by 0.05. This is small against the uncertainty, as you will see now. So here the choice does little harm. It is good to know this and to write it down. @fig:odd-lab-choice has the whole range. With a tiny limit you come close to the median, and with a limit that reaches the 28.95 you are back at the mean.

::: figure fig:odd-lab-choice {fig=f3-10-lab-choice width=1}
The limited vote of the flour for each limit. In the tinted range, from 1 to 3 widths, it hardly depends on the choice. Computed from [@possolo2015, example E22].
:::

- **Draw again.** Your numbers will differ a little from ours, because the lists come from chance. We drew 4000 lists. The means scatter by 1.05, and the formula for the mean promised 1.08. Most of the gap has a plain reason: the drawing divides by 24 and the formula by 23, and this turns 1.08 into 1.06. The limited votes scatter by 0.14 (@fig:odd-lab-again). This is the uncertainty that we were looking for, and NIST has 0.14 too, in another way.

::: figure fig:odd-lab-again {fig=f3-10-lab-again width=1}
Results of 4000 lists that a computer drew from the 24. Above: the limited votes make one heap. Below: the means of the same lists make several, one for each number of times that the 28.95 was drawn. The heights of the two rows have different scales. Data: [@possolo2015, example E22].
:::

Look at the lower part of @fig:odd-lab-again. The means form no bell. They stand in clumps, and each clump has its number of copies of 28.95. In 36 of 100 lists the value is missing, in 38 it is there once, in 19 twice and in 6 three times. You can compute these shares: a list misses it with the chance $(23/24)^{24} = 0.36$. So "4.28 with the uncertainty 1.08" hides something. The number is no honest middle of one heap. It is a middle between lists with and without one odd value.

This way to find an uncertainty has a name, the [bootstrap]{.idx}. It works for every rule that a computer can follow, also for one without a formula. But it only knows your list. If all 24 results are too high, no drawing will ever tell you.

- **The median.** Here is a small surprise. The medians of the lists scatter by 0.19, and @sec:odd-four-ways gave 0.13. The 0.13 came from the rule for a bell, $1.22 \times 0.53/\sqrt{24}$, and this flour is no bell. In order, the results in the middle of the list are 3.03, 3.03, 3.1, 3.37 and 3.4. There is a gap right below the median, so in a new list it can jump across to 3.1. We trust the 0.19 more. The limited vote uses the whole heap, and so it is calmer.
- **The report.** Ours: "Copper in the flour: 3.21 µg/g with a standard uncertainty of 0.14 µg/g, from all 24 results, with a limited vote (limit 1.5 widths). Two results, 28.95 and 5.28, lie far out, and no cause is known. The mean of all 24 would be 4.28 with the uncertainty 1.08."

**What NIST did more.** It also described the results by a curve that has thicker tails than the bell, so that far values are no surprise. A computer then finds which middles fit the list. This gives 3.22 with the uncertainty 0.15, and 95 cases in 100 between 2.92 and 3.51. Of our 4000 limited votes, 95 in 100 lie between 2.97 and 3.52. Two different ways end at nearly the same place.

## Change one thing

- Write 289.5 in place of 28.95. Which of the results of step 1 and step 4 change, and which do not? Say it before you compute.
- Write 2.895 in its place, as in the third way at the start of this chapter. How far does the limited vote move now?
- Take the twenty coins of @lab:odd-coins. What does the limited vote give there? Which heap does it describe, and what does it tell about the other one? No rule for one middle can help when there are two heaps.
