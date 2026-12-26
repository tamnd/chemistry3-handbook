---
title: The table of 1913
---

Now take the table and get the two numbers out of it. We do it twice. The first way is quick and a little rough, and the second one uses every sample. On the way you will see the data tell us that something is missing in the law.

*Do you want to find the numbers yourself?* Then stop here and go to @lab:mmk-invertase-1913 first. This section gives the answers away.

## The slope at the start {#sec:mmk-slope-start}

The law speaks of a rate at a known amount of substrate. In a run the substrate gets less all the time. Only at the start do you know what is in the tube, namely what you put in. So you need the slope of each run *at time zero* (@fig:mmk-start).

::: figure fig:mmk-start {fig=b1-08-start-of-a-run width=0.97}
The run with 41.6 mmol/L. The line through zero and the first sample is steeper than the dashed one to the sample at 91 minutes. The second sample lies a bit above the first line, because each sample has its scatter. The slope at zero must be steeper than both lines.
:::

There is a difficulty. Nobody can take a sample at time zero. The first sample of this run comes after ten minutes, and in the run with 83 mmol/L after nearly fifty. You have to go back to zero with a ruler, or with a rule of calculation, and different people do this in different ways.

In @lab:cat-invertase you did it like this: divide the product by the time for each sample, plot this mean rate against the time, and follow it back to zero. That gave five starting rates:

| Sucrose at the start, mmol/L | 20.8 | 41.6 | 83 | 166.7 | 333 |
| ------------------------- | --- | --- | --- | --- | --- |
| Starting rate, mmol/(L min) | 0.45 | 0.52 | 0.68 | 0.69 | 0.75 |

Before you compute anything, guess. Draw a curve through the five dots by hand (@fig:mmk-first-guess). Where will it flatten? About at 0.8. Half of it is 0.4, and there the curve is left of the first dot, at some 15 or 20 mmol/L. So you have both numbers after half a minute, and no machine can tell you nonsense from now on.

::: figure fig:mmk-first-guess {fig=b1-08-first-guess width=0.97}
The five starting rates and a curve by hand. Guess the flat end first, go to half of it, and read the substrate there.
:::

A fit by least squares gives $K_\mathrm{M}$ = 16.7 mmol/L and $r_\mathrm{max}$ = 0.78 mmol/(L min) for these five dots. That sounds fine, and it is even the $K_\mathrm{M}$ of the authors. But shift the first dot by no more than 0.04 up or down, which nobody would notice by eye. $K_\mathrm{M}$ then goes to 13.9 or 19.6. All five dots lie *above* $K_\mathrm{M}$, so the first one has to say nearly everything about the lower part of the curve.

## A line that looks better than it is {#sec:mmk-straight-line}

For many years people turned the curve into a straight line first. Take one over both sides of @eq:mmk-law:
$$ \frac{1}{r} = \frac{1}{r_\mathrm{max}} + \frac{K_\mathrm{M}}{r_\mathrm{max}}\cdot\frac{1}{[\mathrm{S}]}. $$ {#eq:mmk-reciprocal}
Plot $1/r$ against $1/[\mathrm{S}]$, and the law is a straight line. It is a good picture, because the eye sees at once whether dots lie on a line. As a tool for measuring it is bad (@fig:mmk-line-plot).

::: figure fig:mmk-line-plot {fig=b1-08-straight-line-plot width=0.97}
The same five dots, each with a doubt of 0.04 up and down. *Left:* the curve. *Right:* one over the rate against one over the substrate. The same doubt has become five bars of different length, and the longest one sits far out, where it can turn the line.
:::

What happens there? One over a small number is a large number. The smallest rate, which you know worst in percent, becomes the dot that is farthest out. With the first rate at 0.49 the fit of the curve gives a $K_\mathrm{M}$ of 13.9, and the line gives 12.0. *A line does not make data better.* Look at it if you like, and fit the curve (@sec:hel-three-ways-to-read has a larger test of this).

## Use every sample {#sec:mmk-every-sample}

We have used five slopes. The table has 31 samples, and each of them knows something about the two numbers. How do you use a sample that was taken late, when a good part of the sugar has gone?

The law holds at every moment, with the substrate of *that* moment. Let $P$ be the product that has been made. Then the substrate that is left is $[\mathrm{S}]_0 - P$, and the rate is the growth of $P$. Add up all the short steps from zero to $t$, and you get a formula for the whole run. If you forget what the products may do, it is
$$ r_\mathrm{max}\,t = P + K_\mathrm{M}\ln\frac{[\mathrm{S}]_0}{[\mathrm{S}]_0 - P}. $$ {#eq:mmk-integrated-simple}

You know both halves. If all pockets were full all the time, $P$ would be $r_\mathrm{max}t$, a straight line. If nearly all were empty, you would have the logarithm of a reaction of order one. A run has both in it, first more of the one and then more of the other.

::: example ex:mmk-no-products (The simple law, and what is left over)
Let a computer choose $K_\mathrm{M}$ and $r_\mathrm{max}$ so that @eq:mmk-integrated-simple misses the samples as little as possible. We use 29 samples. Two more were taken after 23 hours, when the sugar was nearly gone, and they say little about a rate.

*Result.* $K_\mathrm{M}$ = 19.6 ± 2.4 mmol/L and $r_\mathrm{max}$ = 0.684 ± 0.036 mmol/(L min). A typical sample misses by 0.034, counted as a share of all the sugar in the run.

*Check.* The numbers have the size of the guess. But look at the misses themselves before you believe them.
:::

::: figure fig:mmk-bend-early {fig=b1-08-runs-bend-early width=0.97}
What the simple law misses, measured minus computed. In a good fit the dots would jump up and down. In the three weak runs they begin above zero and end below it.
:::

@fig:mmk-bend-early shows the misses. If only chance were at work, plus and minus would follow each other without any order. Here they have an order. The weak runs begin with a plus and end with a minus: the enzyme is *faster than computed at first and slower than computed later*. Something slows it down while the run goes on, and the falling substrate is already counted. What else changes in the tube?

## The products come back {#sec:mmk-products}

Products gather in the tube. Sucrose is made of a glucose and a fructose. So each of the two has the shape of one half of the substrate, and each fits a part of the pocket. While one of them sits there, no sucrose can come in (@fig:mmk-in-the-pocket). At the start there is none of them. In the end there is nothing else.

::: figure fig:mmk-in-the-pocket {fig=b1-08-products-in-the-pocket width=0.97}
Twelve pockets early and late in one run (computed for 83 mmol/L; the places are drawn by chance). Late in the run there is less sucrose, and glucose and fructose take some of the pockets for a while.
:::

Michaelis and Menten measured this too. They put glucose or fructose into the tube at the start and saw how much slower it was. The two products take seats with the constants 91 and 58.8 mmol/L [@johnson2011]. Large numbers here mean loose guests: one needs about that much to fill half of the pockets that would be empty otherwise. And since both come in equal amounts $P$, one number is enough for the two:
$$ a = \frac{1}{\qty{58.8}{mmol/L}} + \frac{1}{\qty{91}{mmol/L}} = \qty{0.0280}{L/mmol}. $$

::: derivation der:mmk-with-products (The law with a brake)
A pocket is now empty, full of S, or taken by a product. Let the empty share be $e$. The share with S is $e[\mathrm{S}]/K_\mathrm{M}$, as before. The share with a product is $e\,a[\mathrm{P}]$. The three add up to one:
$$ e\left(1 + \frac{[\mathrm{S}]}{K_\mathrm{M}} + a[\mathrm{P}]\right) = 1. $$
The rate is $r_\mathrm{max}$ times the share with S. Multiply above and below by $K_\mathrm{M}$:
$$ r = r_\mathrm{max}\,\frac{[\mathrm{S}]}{[\mathrm{S}] + K_\mathrm{M}\,(1 + a[\mathrm{P}])}. $$ {#eq:mmk-with-products}
:::

Read it: the highest rate stays, and $K_\mathrm{M}$ *seems* larger, by the factor $1 + a[\mathrm{P}]$. With 36 mmol/L of each product the factor is two. A flood of substrate pushes the products aside, because the two compete for the same seat. Chapter 9 of this volume is about guests of this sort.

::: figure fig:mmk-brake {fig=b1-08-slide-the-products width=0.97 interactive=slide-the-products}
Two runs with the brake of the products and without it, computed with the same two numbers. In the thin solution and in the thicker one the brake shows late. Switch it on and off and look at the first ten minutes, where nearly nothing happens.
:::

::: derivation der:mmk-integrated (The formula for a whole run)
Put $[\mathrm{S}] = [\mathrm{S}]_0 - P$ into @eq:mmk-with-products and turn it over. The time for a small step $\mathrm{d}P$ is
$$ r_\mathrm{max}\,\mathrm{d}t = \left(1 + K_\mathrm{M}\,\frac{1 + aP}{[\mathrm{S}]_0 - P}\right)\mathrm{d}P. $$
Split the fraction. Since $1 + aP = (1 + a[\mathrm{S}]_0) - a([\mathrm{S}]_0 - P)$, it is
$$ \frac{1 + aP}{[\mathrm{S}]_0 - P} = \frac{1 + a[\mathrm{S}]_0}{[\mathrm{S}]_0 - P} - a . $$
Now each part can be added up from zero to $P$:
$$ r_\mathrm{max}\,t = P\,(1 - K_\mathrm{M}a) + K_\mathrm{M}\,(1 + a[\mathrm{S}]_0)\ln\frac{[\mathrm{S}]_0}{[\mathrm{S}]_0 - P}. $$ {#eq:mmk-integrated}
With $a = 0$ this is @eq:mmk-integrated-simple again, as it must be.
:::

::: lean der:mmk-integrated
**A computer checked this.** Lean checked that each run that starts without products and follows @eq:mmk-with-products obeys this formula, as long as substrate is left. At each time only one amount of product fits the formula. It also checked the three shares of @der:mmk-with-products. That the products sit in the same pocket, and that $a$ and $K_\mathrm{M}$ stay the same during the run, went in as it is.
:::

::: example ex:mmk-one-row (One sample by hand)
In the run with 83 mmol/L the share 0.575 has reacted after 90 min. Which $r_\mathrm{max}$ does this one sample give, if $K_\mathrm{M}$ is 16.4 mmol/L?

*Solution.* The product is $P = 0.575 \times 83 = 47.7$ mmol/L. The first part of @eq:mmk-integrated is $47.7 \times (1 - 16.4 \times 0.0280) = 25.8$ mmol/L. The second part is $16.4 \times (1 + 0.0280 \times 83) \times \ln(1/0.425) = 16.4 \times 3.32 \times 0.856 = 46.6$ mmol/L. So
$$ r_\mathrm{max} = \frac{\qty{25.8}{} + \qty{46.6}{}}{90} = \qty{0.80}{mmol/(L min)}. $$

*Check.* The mean rate of the first 90 minutes is $47.7/90 = 0.53$ mmol/(L min). The highest rate must be larger than that, and it is.
:::

## Five runs vote {#sec:mmk-five-vote}

You can now turn every sample into a value of $r_\mathrm{max}$, if you assume a $K_\mathrm{M}$. All five tubes got the same amount of enzyme, so $r_\mathrm{max}$ has to be *the same in all of them*. That is a test. Try five values of $K_\mathrm{M}$ and take the mean $r_\mathrm{max}$ of each run:

| Assumed $K_\mathrm{M}$, mmol/L | run 20.8 | run 41.6 | run 83 | run 166.7 | run 333 |
| --------------- | --- | --- | --- | --- | --- |
| 5 | 0.44 | 0.49 | 0.57 | 0.68 | 0.69 |
| 10 | 0.58 | 0.61 | 0.66 | 0.71 | 0.71 |
| 16.4 | 0.75 | 0.77 | 0.78 | 0.75 | 0.73 |
| 20 | 0.85 | 0.86 | 0.85 | 0.77 | 0.74 |
| 30 | 1.12 | 1.10 | 1.04 | 0.84 | 0.77 |

Table: Mean of the highest rate from each run, in mmol/(L min), computed with the products in the pocket.

With 5 the weak runs speak for a slow enzyme and the strong ones for a fast one. With 30 it is the other way round. Only near 16 do the five agree. Look along the last column too. The run with 333 hardly cares which $K_\mathrm{M}$ you take: its pockets are full anyway. It tells you $r_\mathrm{max}$. The two weak runs then tell you $K_\mathrm{M}$.

::: example ex:mmk-fit-1913 (Both numbers from 29 samples)
Least squares does the same thing with all samples at once. With the products in the pocket the result is
$$ K_\mathrm{M} = \qty{16.4}{} \pm \qty{1.2}{mmol/L}, \qquad r_\mathrm{max} = \qty{0.764}{} \pm \qty{0.028}{mmol/(L min)}. $$

*Check.* A typical sample now misses by 0.019. Without the products it was 0.034. No number was added to the fit, because $a$ was measured in other tubes. Michaelis and Menten found 16.7 mmol/L with pencil, ruler and tables [@johnson2011].
:::

::: figure fig:mmk-fit {fig=b1-08-fit-with-products width=0.97}
All 29 samples and the five computed runs, with two numbers for all of them. *Below:* what is left over. The misses are half as large as before.
:::

Is everything explained now? Look at the lower part of @fig:mmk-fit once more. The run with 333 mmol/L still falls behind at its end, by 0.025. The authors saw that above about 0.4 mol/L of sugar the rate goes *down* again [@johnson2011]. So the strongest run may already feel something that our law does not have. We leave it open. An honest fit has a place where it does not fit, and the page should say where.

## How sure are the two numbers? {#sec:mmk-how-sure}

Behind each number stands a "±". It is one standard error: the size of the change that the scatter of the samples can bring about by chance. Where does it come from? Move the two sliders of @fig:mmk-slide-fit and watch the sum of the squares.

::: figure fig:mmk-slide-fit {fig=b1-08-slide-the-fit width=0.97 interactive=slide-the-fit}
The runs for three pairs of numbers. *Left:* $K_\mathrm{M}$ too small. *Middle:* the best pair. *Right:* $K_\mathrm{M}$ too large, with the $r_\mathrm{max}$ that suits it best. Under each stands the sum of the squares of the misses.
:::

You will find a surprise. Make $K_\mathrm{M}$ a bit too large, and the fit gets worse. Now make $r_\mathrm{max}$ larger as well, and most of the damage is repaired. With 16.4 and 0.764 the sum is 0.0094. With $K_\mathrm{M}$ = 20 it goes up to 0.030 if you leave $r_\mathrm{max}$ where it is, and only to 0.012 if you raise $r_\mathrm{max}$ to 0.84. *The two numbers can lie together.* On a map of the sum this is a long, narrow valley (@fig:mmk-valley).

::: figure fig:mmk-valley {fig=b1-08-valley-of-the-fit width=0.97}
The sum of the squares as a map, computed for the 29 samples. The dot is the best pair. The inner line holds the pairs that are about one standard error away, and it is long and thin. The dashed line has all pairs with the same ratio $r_\mathrm{max}/K_\mathrm{M}$.
:::

The valley leans the same way as the dashed line, and it is less steep. On the dashed line the ratio $r_\mathrm{max}/K_\mathrm{M}$ stays the same, and by @eq:mmk-low-end this ratio is the slope at low substrate. In percent, our samples know $K_\mathrm{M}$ to 7.6 and $r_\mathrm{max}$ to 3.6. They know the ratio to 4.4, better than $K_\mathrm{M}$ itself. When you read two constants of an enzyme in a paper, remember that their errors come as a pair.

::: example ex:mmk-leave-one-out (Take one run away)
Fit again with one run left out, five times.

| Without the run | 20.8 | 41.6 | 83 | 166.7 | 333 |
| --------------- | --- | --- | --- | --- | --- |
| $K_\mathrm{M}$, mmol/L | 14.7 | 16.8 | 16.0 | 17.1 | 17.6 |
| $r_\mathrm{max}$, mmol/(L min) | 0.73 | 0.77 | 0.75 | 0.78 | 0.79 |

The values lie between 14.7 and 17.6. The weakest run and the strongest run matter most, one for each end of the curve.

*Check.* This spread has the size of the ± of the fit, and no assumption about chance went into it. It is a rough test that you can explain to anybody.
:::

You can go one step further and take the measured brake away as well. Let the 29 samples find three numbers, $K_\mathrm{M}$, $r_\mathrm{max}$ and $a$. They give 16.4, 0.764 and $a$ = 0.028 ± 0.006 L/mmol. The authors had measured 0.0280 in *other* tubes. Nobody told the fit about this. When two ways that know nothing of each other meet in one number, you may begin to trust the picture.

::: figure fig:mmk-check-fit {fig=b1-08-check-which-fit width=0.97}
For the check below. The misses of three fits (invented for this page), measured minus computed, along the time of a run.
:::

::: check chk:the-table-of-1913
1. Which of the three fits in @fig:mmk-check-fit would you believe? What do the misses of the other two tell you?
2. Why does the run with 333 mmol/L say so little about $K_\mathrm{M}$?
3. A friend measures five rates at 100, 200, 300, 400 and 500 mmol/L of sucrose. Which of the two numbers will be good, and which one bad?
4. What is $1 + a[\mathrm{P}]$ after half of an 83 mmol/L solution has been split? What does this mean for the enzyme?
:::
