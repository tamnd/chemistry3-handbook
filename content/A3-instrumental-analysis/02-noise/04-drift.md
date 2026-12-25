---
title: Drift
---

## The lamp gets up in the morning {#sec:noi-drift}

It is eight o'clock, and you switch on the instrument. Its lamp is cold. For half an hour it gets a little brighter with each minute, until it is as warm as it will be (@fig:noi-morning). In this half hour each reading is a little higher than the one before. You did nothing wrong, and the cup did not change.

::: figure fig:noi-morning {fig=a3-02-lamp-in-the-morning width=1}
The light of a lamp in the first hour, in percent of what it gives when it is warm. In the grey part nobody should measure. A model.
:::

::: definition def:noi-drift (Drift) {lean="none: a definition of a word, with nothing to prove"}
**Drift** is a slow change of the reading in one direction while nothing changes in the sample.
:::

In the scatter of ten quick readings a drift does not show. It is in all of them, and nearly the same in each. And the mean? In a mean, errors shrink that go up as often as down. A drift goes one way. Repeats do not wear it away. They give it time.

## When to stop {#sec:noi-when-to-stop}

Let us compute this for one case. You read a blank, set it to zero, and then you read your sample $n$ times. One reading trembles by $s$. From one reading to the next the instrument drifts by $d$. What is the error of the mean?

- The *noise* of the mean is $s/\sqrt{n}$. It falls.
- The *drift*: the last reading is off by about $nd$ and the first one by about nothing. The mean is off by half of it, $nd/2$. This part grows.

The two do not know of each other, so their squares add:

$$ \text{error} = \sqrt{\frac{s^2}{n} + \left(\frac{n\,d}{2}\right)^{2}}. $$ {#eq:noi-error-of-mean}

At first the error falls, and then it rises. Between them lies a best number:

$$ n_\mathrm{best} = \left(\frac{2\,s^2}{d^2}\right)^{1/3}. $$ {#eq:noi-best-n}

One of the problems at the end of the chapter lets you find this formula yourself (@exr:noi-best-number). Here we test it.

::: example ex:noi-when-to-stop (When to stop)
One reading trembles by 0.5, and the instrument drifts by 0.02 with each reading. How many readings are best?

A guess first: the drift is 25 times smaller than the noise. So perhaps it does not matter for the first hundred.

| Readings $n$ | Noise $s/\sqrt{n}$ | Drift $nd/2$ | Error |
| ---: | ---: | ---: | ---: |
| 1 | 0.50 | 0.01 | 0.50 |
| 4 | 0.25 | 0.04 | 0.25 |
| 11 | 0.15 | 0.11 | 0.19 |
| 16 | 0.13 | 0.16 | 0.20 |
| 64 | 0.06 | 0.64 | 0.64 |
| 100 | 0.05 | 1.00 | 1.00 |

By the formula, $n_\mathrm{best} = (2 \times 0.25/0.0004)^{1/3} = 1250^{1/3} = 10.8$, so eleven readings. The table says the same.

*What this means:* a hundred readings are twice as bad as a *single* one. Between 6 and 18 readings the error is never more than 16 percent above its lowest value, so you need not hit the best number exactly. But you have to know that it exists.
:::

::: figure fig:noi-stop {fig=a3-02-two-errors-cross width=1 interactive=stop-in-time}
The noise of the mean falls, the drift grows, and the error is lowest near the place where they cross. For the numbers of @ex:noi-when-to-stop. On the web you choose the noise and the drift, and the best number moves. Computed.
:::

Everybody who runs an instrument should know these two numbers of it, its $s$ and its $d$. The next problem is how to beat the $d$.

## Blank, sample, blank {#sec:noi-between}

You cannot stop the drift, but you can ask it how far it has come. Read the blank *again* after the sample. If the drift is steady, the blank at the moment of the sample was halfway between the first blank and the second one (@fig:noi-between):

$$ \text{signal} = y_\mathrm{sample} - \frac{y_\mathrm{B1} + y_\mathrm{B2}}{2}. $$ {#eq:noi-between}

::: figure fig:noi-between {fig=a3-02-blank-sample-blank width=1}
A reading climbs by itself. With the first blank only, the signal looks too large. With the line between the two blanks it is right. A model.
:::

Take a first blank of 20.0, a sample of 51.0 and a second blank of 24.0. With the first blank only, the signal is 31.0. With both it is $51.0 - 22.0 = 29.0$. With the second blank only it would be 27.0. Two of these three analysts are wrong by 2 units each, and each of them has seen with his own eyes what he reports.

This trick is old, and weighing uses it too: A, B, and A again (@der:tru-drift). It costs a third reading, and it takes in a little more noise. The price is $\sqrt{1 + 1/2} = 1.22$ times the noise of one reading. With one blank it would be $\sqrt{1 + 1} = 1.41$. So it is even cheaper than reading one blank once.

It works as long as the drift is *steady* between the two blanks. If it bends, or if it turns back, bring the blanks closer together.

## Two ways for one lamp {#sec:noi-two-beams}

What if the lamp changes from second to second? No hand is quick enough to put in a blank. But light can be sent down two ways at the same time (@fig:noi-two-beams). A mirror divides the beam. One half goes through the sample, the other half goes through the blank, and the instrument divides one reading by the other. If the lamp gets weaker by 3 percent, both readings do, and the ratio does not feel it.

::: figure fig:noi-two-beams {fig=a3-02-two-beams width=1}
One lamp and two ways. What the lamp does is in both readings, so it drops out of the ratio. What each detector does by itself stays in.
:::

The ratio takes away what the two ways *share*. It does not take away the shot noise, because the photons of the left way know nothing of those of the right way. In your home lab a white strip beside the card does the same service as the second way.

## A real floor {#sec:noi-real-floor}

So far all records of this chapter were invented. Here is one that an instrument made (@fig:noi-real). A liquid ran through a detector for 15 minutes. In the last three minutes nothing came any more. Only the pure liquid was left. On the screen of the instrument this is a level line, because the largest peak has nearly four million counts. We enlarged it until it trembled.

::: figure fig:noi-real {fig=a3-02-real-baseline width=1}
Left: the last three minutes of a real record, one reading each 0.64 s. Right: how far two neighbouring groups of readings are apart, if one takes the means of 1, 2, 4 and up to 32 readings. The broken line is what the root law would give. Measured. Data: Fischer and others [@fischer2023], CC BY 4.0; our drawing.
:::

You see a fine trembling, slow waves of about half a minute, and a drift downward. Is it any use here to take the mean of many neighbours? The right half of the figure answers. Take the readings in pairs of groups, and ask how far the means of two neighbouring groups are apart. For single readings it is 16 counts. If they knew nothing of each other, groups of 16 readings would be apart by only 4 counts. They are apart by 36.

Most of this comes from the steady fall, and a blank on each side would take that away. So we took the straight fall out of the record and computed again. Now groups of 16 are apart by 17. This is still four times as much as the root law allows, and now the slow waves are to blame.

So with this instrument it does not pay to look at one place for ten seconds or longer. The waves and the drift have eaten all that the mean has gained. This is no fault of the people who made the record. Their peaks are thousands of counts high, and the floor did not disturb them. But a person who looks for a *small* peak in this record has met the limit, and it is not the photons.

::: check chk:noi-chart
In @fig:noi-check-chart somebody has read the same blank 60 times in two hours, on two instruments.

1. Which instrument has the larger noise from reading to reading?
2. Which one has a drift?
3. You can read a sample once, right after a blank. Which instrument do you take? And if you have to read thirty samples after one blank?
:::

::: figure fig:noi-check-chart {fig=a3-02-check-a-chart width=1}
For @chk:noi-chart. Simulated.
:::
