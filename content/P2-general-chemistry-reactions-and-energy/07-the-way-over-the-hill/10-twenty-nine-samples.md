---
title: Twenty-nine samples from 1913
---

**A lab on paper.** You need the table below, a calculator and graph paper, or a spreadsheet. A program read the numbers from the article, so nobody typed them.

## The question

Leonor Michaelis and Maud Menten followed five solutions of cane sugar with the same amount of invertase at 25 °C (@sec:cat-five-runs). From such rows come the two numbers of an enzyme, $r_\mathrm{max}$ and $K_\mathrm{M}$. @sec:enzymes used the numbers of the authors. Now you find them yourself, in two ways. How well do they agree, and how sure can you be?

::: lab lab:cat-invertase (The invertase of 1913) {kind=data data=michaelis-menten-1913}

**The five runs.** Each entry has the time in minutes and then the part of the sugar that was split [@johnson2011, Table 1].

| Sugar at the start $a$, mmol/L | Time, min: part that was split |
| ----------- | ------------------------------------------------------------ |
| 20.8 | 17: 0.331; 27: 0.452; 38: 0.611; 62: 0.736; 95: 0.860 |
| 41.6 | 10.25: 0.1147; 30.75: 0.3722; 61.75: 0.615; 90.75: 0.747; 112.7: 0.850; 132.7: 0.925; 154.7: 0.940 |
| 83 | 49.5: 0.352; 90: 0.575; 125: 0.690; 151: 0.766; 208: 0.900 |
| 166.7 | 8: 0.0350; 16: 0.0636; 28: 0.1080; 52: 0.1980; 82: 0.3000; 103: 0.3780 |
| 333 | 7: 0.0164; 14: 0.0316; 26: 0.0528; 49: 0.0923; 75: 0.1404; 117: 0.2137 |

**Your work, first way: the starts.**

1. **Sugar that was split.** Multiply each part by $a$. This is $p$, in mmol/L. Then divide by the time. $p/t$ is the average rate from the start up to this sample.
2. **The rate at the start.** For each run, plot $p/t$ against $t$ and draw a straight line. Leave out the samples with more than 80 percent split. Read the line at $t = 0$: an average over no time at all is the rate at the start, $r_0$.
3. **A straight line for the law.** Plot $a/r_0$ against $a$ for the five runs. By @eq:cat-lab-line the slope is $1/r_\mathrm{max}$, and the line meets the axis at $K_\mathrm{M}/r_\mathrm{max}$. Give both numbers with their standard errors.

**Your work, second way: all the samples.**

4. **One constant from each sample.** Compute the constant $C$ of @eq:cat-lab-constant for each of the 29 samples, with $K_\mathrm{M}$ = 16.7 mmol/L and $q$ = 0.0280 L/mmol. Give the mean and the standard deviation. If the law is right, $C = r_\mathrm{max}/K_\mathrm{M}$. What is $r_\mathrm{max}$?
5. **Is the way free?** Do step 4 again with $q = 0$, as if the products never got into the pocket. Look at each run from its first sample to its last. What do you see?
6. **A slip.** The table of the article has one sample more for the thinnest solution: 1372 min, 0.990 split, and the constant 0.058 per minute. Compute it yourself. What went wrong?

:::

## The two formulas that you need

Turn both sides of @eq:cat-saturation upside down and multiply by the sugar at the start, $a$:

$$ \frac{a}{r_0} = \frac{K_\mathrm{M}}{r_\mathrm{max}} + \frac{1}{r_\mathrm{max}}\,a. $$ {#eq:cat-lab-line}

The second formula holds for a whole run. Glucose and fructose get into the pocket too, and while they sit there, no sugar can. The authors measured how much this matters: $q$ = 1/(58.8 mmol/L) + 1/(91 mmol/L) = 0.0280 L/mmol. With this, each step of the run follows the law, and the sum of all the steps gives

$$ C = \frac{1}{t}\left[\left(\frac{1}{K_\mathrm{M}} - q\right)p + (1 + q\,a)\,\ln\frac{a}{a-p}\right]. $$ {#eq:cat-lab-constant}

Look at its two ends. With little sugar, $p$ and $q\,a$ are small beside the logarithm times 1, and $C\,t = \ln\frac{a}{a-p}$ is the law of order one from Chapter 6. With much sugar and few products the first term wins, and $p$ grows evenly with the time.

## Compare

Do your own work first. The numbers below come from a program of ours that does the same steps.

::: figure fig:cat-lab-starts {fig=p2-07-lab-starts width=1}
The first way. (a) The average rate up to each sample. The lines meet the axis at the rate at the start. The numbers are mmol/L of sugar. (b) The line of the law, and below it the distance of each point from the line.
:::

- **The starts.** The rates are 0.45, 0.52, 0.68, 0.69 and 0.75 mmol/(L min), with standard errors from 0.01 to 0.04 (@fig:cat-lab-starts). A line is only a makeshift here: with 333 mmol/L the rate falls fast in the first half hour and then hardly at all.
- **The line.** It gives $r_\mathrm{max}$ = 0.79 ± 0.01 mmol/(L min) and $K_\mathrm{M}$ = 18 ± 3 mmol/L. The authors have 0.76 and 16.7. The value of $K_\mathrm{M}$ agrees well. The one of $r_\mathrm{max}$ is two of our standard errors higher.
- **All samples.** The mean of $C$ is 0.0455 per minute, and one sample scatters by 0.0034. So $r_\mathrm{max}$ = 16.7 × 0.0455 = 0.76 mmol/(L min).
- **The way is not free.** With $q = 0$ the constant is not constant. It falls from 0.048 to 0.032 in the thinnest solution, and from 0.044 to 0.033 with 83 mmol/L (@fig:cat-lab-constant). The more products there are, the more the reaction lags behind. With the products counted, the run with 83 mmol/L stays between 0.045 and 0.049.
- **The slip.** Our value is 0.0058 per minute. The printed one is ten times as large, a zero that got lost. And even the right value is far too low. After 23 hours the sugar is nearly gone, and a small error in the last percent moves the logarithm far. The authors put this sample in brackets.

::: figure fig:cat-lab-constant {fig=p2-07-lab-constant width=1}
The second way. The constant from each sample, against the part that was split. (a) As if the products were not in the way: it falls as more sugar is split. (b) With the products counted. The band is one standard deviation on each side of the mean.
:::

**Which uncertainty is honest?** In @fig:cat-invertase-rate we read the same starts in another way, as the slope of a parabola through $p$. Put those five rates into step 3, and you get $K_\mathrm{M}$ = 7 ± 3 mmol/L. That is less than half of 18, from the same samples and the same law! We tried both ways on samples that we computed from the law, with no scatter, and there both came out right, between 17 and 18. So neither way is wrong. But a real sample is a little off, and the two ways listen to different samples: $p/t$ to the early ones, the parabola to the late ones. The ± of a fit does not know that you could have done it otherwise. A fair report says: $K_\mathrm{M}$ is between 7 and 18 mmol/L if you take only the starts, and the whole runs say 16.7.

This also answers a question of @sec:enzymes, at least in part. The misses in @fig:cat-invertase-rate had a pattern, and most of the pattern at much sugar came from our way to read the start.

## Change one thing

- Leave out the run with 333 mmol/L in step 3. How far do $K_\mathrm{M}$ and its error move?
- In step 4 take $K_\mathrm{M}$ = 10 mmol/L. Does the constant still agree between the runs?
- Which run tells you most about $r_\mathrm{max}$, and which one most about $K_\mathrm{M}$? Change the rate of one run by 5 percent and look.
