---
title: Which step is first?
---

**A lab on paper.** You need the two tables below, a calculator and graph paper, or a spreadsheet. We typed the numbers from the printed pages of the scan and compared them with the pictures of these pages.

## The question

@sec:meet-the-data told you how two half-lives come out of the curve of a brass rod. Now you do it yourself, and with better care. You get the slow half-life from another run and the fast one from all six readings together. Then you ask how sure the result is. Does it agree with the 60.5 minutes that tables have today? And can you say which of the two steps comes first?

::: lab lab:req-active-deposit (The two half-lives of 1905) {kind=data data=rutherford-1905}

This is work with numbers only. Thorium, its gas and the deposit are radioactive, and no part of the experiment belongs in a home.

**A rod after a long time in the gas** [@rutherford1905, page 302]. The current at the start is called 100.

| Time, h | 0 | 7.9 | 11.8 | 23.4 | 29.2 | 32.6 | 49.2 | 62.1 | 71.4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Current | 100 | 64 | 47.4 | 19.6 | 13.8 | 10.3 | 3.7 | 1.86 | 0.86 |

**A rod after ten minutes in the gas** [@rutherford1905, page 353]. The highest activity is called 1.

| Time, min | 15 | 30 | 60 | 120 | 220 | 305 |
| --- | --- | --- | --- | --- | --- | --- |
| Activity | 0.23 | 0.37 | 0.63 | 0.91 | 1.00 | 0.96 |

**Your work.**

1. **The slow half-life.** Calculate $\ln$ of each current of the first table and plot it against the time. Do the points lie on a line? Get the half-life from the slope. Give it in minutes.
2. **A curve for each guess.** Keep the slow half-life. Guess 50 min for the fast one. Calculate the time of the top with @eq:req-tmax, and then the six values of the curve as shares of the top with @eq:req-lab-share.
3. **Three guesses.** Subtract the values from the readings, square the six differences and add them. Call the sum $Q$. Do the same for 57 min and for 64 min. In a group, each person takes one guess.
4. **The lowest point.** Near its lowest point $Q$ is nearly a parabola. Find that point with @eq:req-lab-lowest. This is your fast half-life.
5. **The exchange.** Take 57 min for the first step and the slow half-life for the second. Calculate the curve at 60 min and at the top. What has changed? Calculate also $[\mathrm{B}]/[\mathrm{A}]_0$ at the top for both orders.
6. **The clock.** The deposit formed during ten minutes. The table does not say when the clock started. So try both ends. Suppose it started when the rod came out. Then the deposit was already about 5 minutes old on average, so put $t + 5$ min for $t$ in the curve, and do steps 2 to 4 again. Suppose next that it started when the rod went in, and take $t - 5$ min.
7. **Your judgement.** What is the fast half-life, and how sure are you? Which step is first?

:::

## The formulas that you need

The share of the top, for a reading at the time $t$, is
$$ f(t) = \frac{\mathrm{e}^{-k_1t} - \mathrm{e}^{-k_2t}}{\mathrm{e}^{-k_1t_\mathrm{max}} - \mathrm{e}^{-k_2t_\mathrm{max}}}. $$ {#eq:req-lab-share}
The factors in front of the brackets are the same above and below, so they are gone.

Let $Q_-$, $Q_0$ and $Q_+$ be the sums for the guesses $g - h$, $g$ and $g + h$. Here $g$ is 57 min and $h$ is 7 min. The parabola through three such points has its lowest point at
$$ g_\mathrm{best} = g - \frac{h}{2}\cdot\frac{Q_+ - Q_-}{Q_- + Q_+ - 2Q_0}. $$ {#eq:req-lab-lowest}

## Compare

Do your own work first. We found these numbers.

- **The slow half-life.** The logarithms are 4.61, 4.16, 3.86, 2.98, 2.62, 2.33, 1.31, 0.62 and $-0.15$. They fall along a line, and the rests go up to 0.13. The slope is $-0.0662$ per hour, so the half-life is 10.5 h or 630 min, with an uncertainty of 0.2 h. The book says about 11 hours. The table of today has 10.63 h [@lnhb].
- **The three guesses:**

| Fast half-life, min | 15 | 30 | 60 | 120 | 220 | 305 | $Q$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 50 | 0.232 | 0.416 | 0.677 | 0.928 | 0.997 | 0.946 | 0.0048 |
| 57 | 0.210 | 0.381 | 0.634 | 0.899 | 1.000 | 0.964 | 0.0007 |
| 64 | 0.193 | 0.353 | 0.597 | 0.870 | 0.999 | 0.978 | 0.0047 |

- **The lowest point** is at 57.0 min (@fig:req-lab-parabola, the middle curve). The misfit there is 1.1 percent of the top.
- **The exchange.** At 60 min the curve has 0.634 in both orders, and the top is at 217 min in both. Nothing has changed. But at the top B is 7.1 percent of the start when the slow step is first, and 79 percent when it is second.
- **The clock** (@fig:req-clock). With $t + 5$ min the parabola has its lowest point near 64 min, and with $t - 5$ min near 47 min. These points lie at the edge of the three guesses or outside, where the parabola is only a sketch. With finer guesses you find 65 and 49 min.

::: figure fig:req-lab-parabola {fig=f1-07-lab-parabola width=1}
Left: the logarithms of the first table and the best line. Right: the sum $Q$ for each guess of the fast half-life. The three curves belong to three beginnings of the clock. The vertical line is the half-life of today.
:::

**How sure is it?** The scatter of the six readings leaves some room. For all values from 54 to 59 min the misfit stays below 1.5 percent. But the clock does more. Five minutes in the time move the half-life by about eight minutes.

::: figure fig:req-clock {fig=f1-07-clock width=1}
Three beginnings of the clock, and the first reading 15 minutes after each of them. The deposit is on average as old as the time since the dashed line, the middle of the ten minutes in the gas. So the age is $t + 5$, $t$ or $t - 5$ minutes, and each clock has its own best half-life.
:::

Does the fit notice? A little. With its best half-life the misfit is 1.1 percent for the clock as it stands, 1.9 percent for $t + 5$ min and 2.9 percent for $t - 5$ min. In @fig:req-lab-parabola the three curves have their floors at three heights. So the plain clock fits best and the early start fits worst. But a shift of one or two minutes does not show in six readings with two decimals.

So does the rod of 1905 agree with 60.5 min? With the clock as it stands in the formula, the best value is three to four minutes too low. Now add 2 minutes to each time. Then the curve for 60.5 min misses the readings by 1.2 percent, as little as the best one did. So a small shift *could* explain the difference, and it is tempting to stop here.

But the book hints at the other direction. In its figure the time axis begins with the exposure. The text says that the activity rose to five times its initial value after the rod had come out [@rutherford1905, pages 304 and 305], and a fifth is not far from the first reading, 0.23. So perhaps this reading was taken only five minutes after the removal. That is the clock with $t - 5$ min. It takes the half-life further away from 60.5 min, and it fits worst. The two hints do not agree, and we do not know the reason for the difference. What the six readings give you is this: about one hour, and the clock leaves an uncertainty of nearly ten minutes.

**Which step is first?** The two tables cannot tell you, however long you fit. The heated wire of @sec:req-decide can. What was left on it fell by half in about one hour, so the fast half-life belongs to B, and the slow step comes first.

## Change one thing

- Leave out the reading at 15 minutes and find the lowest point again. Is this reading important?
- Take 660 min for the slow half-life and not 630. How far does the fast one move?
- Fit the first table again without its last reading. Then fit it without the first one. Which of the two matters more?
