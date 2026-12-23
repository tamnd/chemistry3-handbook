---
title: Meet the data
---

So far somebody gave us $k_1$ and $k_2$, and we drew the curve. In the laboratory you have a few points and want the two constants. And you want one thing more: which of them belongs to the first step? Guess before you read on. Will the points tell you?

## A rod that wakes up {#sec:req-rod}

You know the gas from @sec:the-gas-that-halves. Thorium gives it off, Rutherford called it the emanation, and half of it is gone in a minute. But it leaves something behind. Rutherford's book of 1905 tells of a brass rod that stood in this gas for ten minutes [@rutherford1905, pages 304 and 305]. Then it came out, and a co-worker, whom he calls Miss Brooks, followed its activity with an instrument. The gas was gone. But the rod was active, because an invisible deposit lay on it. @fig:req-rutherford-setup shows the two parts.

::: figure fig:req-rutherford-setup {fig=f1-07-rutherford-setup width=1}
The two parts of the experiment, drawn after the words of the book and not to scale. Left: the rod stands in the gas for ten minutes, and the deposit forms on it. Right: the rod in a clean vessel. The radiation of the deposit lets a small current pass, and the current shows the activity.
:::

A deposit that decays should get weaker from the first minute on. This one got *stronger*, for nearly four hours. Only then did it fall. The book gives six readings, as shares of the highest one [@rutherford1905, page 353]:

| Time, min | 15 | 30 | 60 | 120 | 220 | 305 |
| --- | --- | --- | --- | --- | --- | --- |
| Activity | 0.23 | 0.37 | 0.63 | 0.91 | 1.00 | 0.96 |

You have seen this shape. It is the curve of B. So Rutherford supposed that two changes follow each other. The gas leaves a substance A on the rod, and A gives no radiation that his instrument can find. A turns into B. When B turns into C, there is radiation. So the instrument does not see A. It sees only how much of B changes per minute, and this is $k_2[\mathrm{B}]$. In @fig:req-rutherford-points this curve runs through the six points. How to find its two half-lives is our next question.

::: figure fig:req-rutherford-points {fig=f1-07-rutherford-points width=0.85}
The six readings of the book and the curve of the chain for the half-lives of 11 hours and 55 minutes.
:::

## Two numbers from one curve {#sec:req-two-numbers}

Each part of the curve knows one of the constants best.

*The end.* Late on, only the slower exponential is left (@sec:req-follows). The six readings stop too early for this. But the book says that after five hours the activity falls by half in 11 hours, again and again. This is the slow constant: $\ln 2/\qty{660}{min} = 0.00105$ per minute.

*The top.* It comes after 220 minutes. In @eq:req-tmax one constant is known now, and the other one is missing. We cannot solve this equation for it, because the constant stands in the logarithm and also outside. But we can try values.

::: example ex:req-second-half-life (The second half-life by trial)
One half-life is 660 min. *Which other half-life puts the top at 220 min?*

Try 50 min. Then the fast constant is $\ln 2/50 = 0.01386$ per minute, and
$$ t_\mathrm{max} = \frac{\ln(\qty{0.01386}{}/\qty{0.00105}{})}{(\qty{0.01386}{} - \qty{0.00105}{})/\mathrm{min}} = \frac{\qty{2.580}{}}{\qty{0.01281}{}/\mathrm{min}} = \qty{201}{min}. $$
That is too early. Go on:

| Half-life, min | 50 | 55 | 57 | 60 |
| --- | --- | --- | --- | --- |
| Top after, min | 201 | 215 | 220 | 228 |

So it is about 57 minutes (@fig:req-trial). Rutherford found 55 in this way.
:::

::: figure fig:req-trial {fig=f1-07-trial width=0.85}
The time of the top for each guess of the fast half-life. The points are the four guesses of the table. The band shows what an error of 10 minutes at the top does to the half-life.
:::

How sure is this? Look at the readings around the top. The curve is so flat there that nobody can say within ten minutes when it was highest. And ten minutes at the top are nearly four minutes in the half-life. We used one point of six, and a bad one. The others know something too.

## How well does it fit? {#sec:req-fit}

To use all points we need a number that says how far the curve is from them. For each reading take the difference between the point and the curve. Square the differences, so that plus and minus do not cancel. Take the mean, and then the root:
$$ s = \sqrt{\frac{(y_1 - f_1)^2 + (y_2 - f_2)^2 + \dots + (y_n - f_n)^2}{n}}. $$ {#eq:req-misfit}
Here $y$ is a reading and $f$ the value of the curve at the same time. We call $s$ the *misfit*. It is a typical distance between the points and the curve.

::: example ex:req-misfit (The misfit of 11 hours and 55 minutes)
The curve is @eq:req-chain, divided by its value at the top.

| Time, min | 15 | 30 | 60 | 120 | 220 | 305 |
| --- | --- | --- | --- | --- | --- | --- |
| Reading | 0.23 | 0.37 | 0.63 | 0.91 | 1.00 | 0.96 |
| Curve | 0.214 | 0.388 | 0.642 | 0.904 | 1.000 | 0.963 |
| Difference | $+0.016$ | $-0.018$ | $-0.012$ | $+0.006$ | $0.000$ | $-0.003$ |

The squares have the sum 0.00077. Divided by 6 this is 0.000128, and the root is 0.011. *The curve misses the points by about 1 percent of the top.* The readings have two decimals, so you cannot ask for much more.
:::

Now try other half-lives. With 11 hours for the slow one, the misfit is

| Fast half-life, min | 40 | 50 | 55 | 56 | 60 | 70 |
| --- | --- | --- | --- | --- | --- | --- |
| Misfit, % of the top | 7.3 | 2.6 | 1.1 | 1.1 | 1.9 | 4.8 |

The best value is 56 minutes, and 54 or 58 would do nearly as well. This is the whole idea of a fit: change the constants until the misfit is as small as it can be. @fig:req-misfit shows the six differences for three of the guesses.

::: figure fig:req-misfit {fig=f1-07-misfit width=1}
Reading minus curve at the six times, in percent of the top, for three guesses of the fast half-life. The band is the misfit, up and down from zero. A poor guess gives differences with a shape: first all on one side, then on the other.
:::

We held the slow half-life. If you let both of them move, each pair is a point on a map, and the misfit is the height of the land. @fig:req-fit-valley shows this map. A good pair lies in a valley. And look what the map has: *two* lowest places.

::: figure fig:req-fit-valley {fig=f1-07-fit-valley width=1 interactive=two-half-lives}
Left: the misfit for each pair of half-lives. In the dark places it is below 2 percent of the top, and in the light band below 5 percent. The three marks belong to the three curves on the right. In the moving version you choose the pair and look at the curve and its misfit.
:::

The band also shows a second thing. Each of the two dark places is long. A slow half-life of 400 or of 1000 minutes, each with its best partner, misses the six readings by 1.5 percent or less, and 660 is hardly better. So without the late hours, the points would not have given the slow constant. A good fit tells you that these constants are possible. Ask at once which others are possible too.

## The curve that forgets the order {#sec:req-swap}

Why are there two lowest places? The map is a mirror picture of itself, and the mirror is the line of equal half-lives. The pair 660 and 55 fits exactly as well as the pair 55 and 660. This is no accident of the six readings.

::: derivation der:req-swap (The exchange of the two constants)
1. *What the instrument sees* is $k_2[\mathrm{B}]$. Take $[\mathrm{B}]$ from @eq:req-chain:
$$ k_2\,[\mathrm{B}] = [\mathrm{A}]_0\,\frac{k_1k_2}{k_2 - k_1}\left(\mathrm{e}^{-k_1t} - \mathrm{e}^{-k_2t}\right). $$ {#eq:req-signal}
2. *Exchange 1 and 2.* The product $k_1k_2$ stays. The denominator changes its sign, and the bracket changes its sign.
3. Two changes of the sign cancel, so the right side is what it was, *at every time*.
:::

::: lean der:req-swap
**A computer checked this.** Lean took two chains with the same A at the start and no B, and with the two constants exchanged. It checked that the activity $k_2[\mathrm{B}]$ of the one is equal to the activity of the other at every later time. Here $k_2$ stands for the constant of the second step, so it is a different number in each chain. The proof also covers two equal constants. That each step is of first order went in as it is.
:::

So the activity is the same curve in both orders, in shape and in height. The *amount* of B is not. With the slow step first there is never more of B than 6.6 percent of the start. With the fast step first it is 80 percent, twelve times as much. But if there is twelve times as much of a B that decays twelve times more slowly, the instrument counts the same number of changes per minute (@fig:req-swap).

::: figure fig:req-swap {fig=f1-07-swap width=1}
The two orders of the half-lives 660 and 55 minutes. Left: the activity, one curve for both. Right: the amount of B, in percent of the start.
:::

Rutherford saw this and wrote it down. From the agreement of the curve, he says, one cannot settle which constant belongs to the first change [@rutherford1905, page 352]. More readings do not help, and better ones do not help. The two orders do not differ by a little. They do not differ at all.

The same thing waits for you in chemistry. Suppose that B is coloured and A and C are not. You measure the colour in time, and it rises and falls. If you know how strongly a given amount of B is coloured, then the height decides between the two orders. If you do not know it, you only have the shape, and then the two orders fit equally well.

## What decides {#sec:req-decide}

If one experiment cannot answer a question, look for another one. Here the question is: does B have the short half-life? Then get B by itself and watch it.

The book tells how that was done [@rutherford1905, page 354]. A platinum wire with the deposit on it was heated by an electric current, for a few minutes. At about 1000 °C nearly all of A had left the wire, and B was still there. From then on the activity of the wire fell by half in about one hour. So the fast constant belongs to B. *The slow step comes first*, 11 hours, and then the fast one, 55 minutes.

Today the two substances have names. A is lead-212 with a half-life of 10.63 hours, and B is bismuth-212 with 60.5 minutes [@lnhb]. Put them into the formula, and the misfit for the six readings is 1.8 percent. The old readings favour 56 minutes, four or five minutes too short. We do not know why. One suspect is the start: the deposit did not come at one moment but over ten minutes, and our formula does not know that.

What have you learned about fits? A curve that misses the points shows that something in the model is wrong. A curve that meets the points shows less than you would like. It shows that the model is *possible*. Whether it is the only one, you have to ask the mathematics, and sometimes it answers with a second model that nobody can tell from the first.

::: check chk:meet-the-data
1. The late part of an activity curve halves every 8 hours. Which of the two constants is this, $k_1$ or $k_2$?
2. A fit of a chain gives $k_1 = 0.4$ and $k_2 = 0.05$ per minute. Name another pair that fits the activity equally well.
3. Why does @eq:req-misfit square the differences? What would the mean of the differences themselves tell you?
4. Two students fit the same six readings. One finds 600 and 58 minutes, the other 800 and 53 minutes, both with a misfit of about 1 percent. Who is right?
5. A curve of B is measured in mol/L, and the start $[\mathrm{A}]_0$ is known. Can the order of the steps be found now? How?
:::

The chapter began with a column in a hospital that fills again overnight. You can now compute when, and you know what a curve can say about the steps behind it. The next pages have a chain that you can play with your own hands.
