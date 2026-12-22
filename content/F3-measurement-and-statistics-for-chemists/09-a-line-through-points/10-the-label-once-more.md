---
title: The label, from the numbers of NIST
---

**A lab on paper.** You need a computer with a spreadsheet and 71 ratios from the net. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

In @sec:reading-back we gave you the line of the gas standards and the label of C05. Here you make them yourself, from the single ratios. Then you ask two things that we have left open. The fractions of the standards are not perfect either, so what does the doubt of the $x$ change? And how would you notice that one of the five labels is wrong?

Write down a guess for the second one. You leave a standard out, draw the line through the other four, and read the fifth back. Its label and your result will differ by about ______ µmol/mol.

::: lab lab:fit-sulfur-dioxide (The label of C05) {kind=data data=tn1900-so2}

**Get the numbers.** They are in Example E18 of NIST Technical Note 1900, Exhibits 28 and 29 [@possolo2015], and in three small tables of this book, in the folder `data/F3/tn1900-so2/extract`:

- `standards.csv`: the fraction of each of the five standards, with its standard uncertainty;
- `ratios.csv`: ten ratios of each standard;
- `cylinder-c05.csv`: 21 ratios of C05, with the day of each.

If your computer writes decimals with a comma, change the points into commas first.

**Your work.**

1. **The line.** Compute the mean ratio of each standard, and the best line of these five means against the fractions. Find $u$, $u_A$ and $u_B$.
2. **What is left.** Compute the five residuals. Give each point a bar: the standard deviation of its ten ratios, divided by $\sqrt{10}$. How many bars does the line cross?
3. **The way back.** Read C05 from the mean of its 21 ratios, with its uncertainty.
4. **The doubt of the $x$.** If a point is wrong by $u(x)$ to the side, it misses the line by $B\,u(x)$ upwards (@fig:fit-lab-doubt-of-x). Compute this for each standard, and add it to the bar of step 2, as squares. Then find the line once more with these new bars as the $u_i$ of @eq:fit-weights. How far does C05 move?
5. **One left out.** Do what you guessed above, for each of the five in turn. The uncertainty is that of @eq:fit-read-back, with $N = 4$ and $M = 1$.
6. **Two far ratios.** NIST put the lowest and the highest ratio of C05 aside. Repeat step 3 without them. What changes, and what does not?
7. **The days.** C05 was read on four days. Compute the fraction from each day. Do the four differ by more than chance?

::: figure fig:fit-lab-doubt-of-x {fig=f3-09-lab-doubt-of-x width=1}
Left: a doubt to the side becomes a doubt upwards. The slope is the factor. Right: the bars of the five standards, in ten-thousandths of the ratio. They come from the ten runs, from the label, and from both together. Data: [@possolo2015, example E18].
:::

:::

## Compare

Do your own work first.

- **The line.** $A = -0.0068 \pm 0.0022$ and $B = 0.020165 \pm 0.000044$, with $u = 0.00072$. The residuals are $-4.8$, $+10.1$, $-5.1$, $-1.6$ and $+1.4$ in units of $10^{-4}$, and the line crosses four of the five bars.
- **The way back.** C05 has $49.521 \pm 0.023$ µmol/mol.
- **The doubt of the $x$.** It is about half as large as the doubt of the ratios. Since squares add, it makes each bar only 10 to 21 percent longer. The table has the three bars in units of $10^{-4}$.

| | S117 | S097 | S113 | S119 | S101 |
| --- | --- | --- | --- | --- | --- |
| From the runs | 6.6 | 4.7 | 6.4 | 6.4 | 7.5 |
| From the label | 3.0 | 3.2 | 3.2 | 3.6 | 4.0 |
| Together | 7.3 | 5.7 | 7.1 | 7.3 | 8.5 |

With these bars the line has $A = -0.0061 \pm 0.0023$ and $B = 0.020153 \pm 0.000047$, and C05 has 49.516. It has moved by 0.005, a fifth of its uncertainty. So the simple line was good enough here. It would not be if the labels were ten times worse.

- **One left out.** @fig:fit-lab-one-left-out has the five results. Four of the labels agree with the other standards. S097 does not look good: it reads back 0.072 too high, and the uncertainty is 0.012.

::: figure fig:fit-lab-one-left-out {fig=f3-09-lab-one-left-out width=0.85}
Each standard read back from the line of the other four, minus its label. Thick bars: one uncertainty to each side. Thin bars: 95 cases in 100, with $t_{95} = 4.30$ for two degrees of freedom. Computed from [@possolo2015, example E18].
:::

Is the label of S097 wrong? Three things speak for patience. The 0.012 rests on only two degrees of freedom, because four points scatter about a line that they have made themselves. Here they happen to lie on it far better than their own bars allow. By the table of Student a miss of this size comes in 3 cases of 100, and you have tried five times. So you had a chance of about one in eight to see such a thing somewhere. And with its full bar of 5.7, S097 lies only 1.8 bars from the line of all five. NIST kept it, and so do we. Without it, C05 would be 49.536, and this is well inside its uncertainty.

- **Two far ratios.** They are 0.98855 and 0.99519, both a little more than two standard deviations from the mean. One is low and one is high, so the result stays at 49.521. The standard deviation falls from 0.0015 to 0.0011.
- **The days.** The four days give 49.530, 49.531, 49.490 and 49.540. They scatter by 0.022. From the scatter inside a day we expect $0.0015/(0.0202\sqrt{5}) = 0.033$. So the days show nothing (@fig:fit-lab-days).

::: figure fig:fit-lab-days {fig=f3-09-lab-days width=0.85}
The 21 ratios of C05, each read back to a fraction. The long line is the mean of all, and the short lines are the means of the days. Open circles: the two far ratios. Computed from [@possolo2015, example E18].
:::

**What NIST did more.** Its method takes the doubts of both axes into one sum and also counts that each bar comes from ten runs only. A computer then repeats the whole work 5000 times with new errors. We programmed these steps too, and C05 comes out at 49.517.

At one place we do not agree. For a single ratio of C05, with the doubt of the line, the example prints an uncertainty of 0.12 µmol/mol. Our program gives 0.058, and the program that our second reader wrote gives 0.057. The last step adds the 0.19 for the years on the shelf. With our number the squares give 0.20, and this is what NIST prints on the label. With 0.12 they would give 0.22. We do not know where the 0.12 comes from. If you find it, tell us.

## Change one thing

- Make the uncertainties of the five labels ten times larger and repeat step 4. Which standards have the largest votes now?
- Use all 50 ratios as 50 points in place of the five means. The line stays the same, because each group has ten. What happens to $u_B$? Is this a fair number?
- Take the task that NIST made for people who write programs: the 36 pairs of Norris, on the page of the reference data [@nistnorris]. We do not print them, because they are under copyright. Can your spreadsheet find the certified slope of 1.00211681802045, to the last digit?
