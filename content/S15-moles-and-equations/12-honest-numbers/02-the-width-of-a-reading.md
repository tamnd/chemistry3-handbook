---
title: The width of a reading
---

"5.0 g" looks like a point on a line. It is a piece of the line. How long is this piece?

## Half a step to each side {#sec:sig-half-a-step}

A scale with steps of 0.1 g can show 4.9, 5.0 and 5.1, and nothing in between. So it takes the nearest one. Everything from 4.95 g to 5.05 g comes out as 5.0 g.

::: figure fig:sig-half-a-step {fig=s15-12-half-a-step width=1}
What a display of 5.0 g can hide. The dots are three spoons of soda with different masses, and the scale calls all of them 5.0 g.
:::

The piece goes half a step down and half a step up. Half of 0.1 g is 0.05 g. We write this as

$$ \qty{5.0}{g} \pm \qty{0.05}{g}, $$

and we say "five point zero grams, give or take 0.05 grams".

::: informal (In this book we say)
*Give or take* 0.05 g means: the mass lies between 0.05 g below the number and 0.05 g above it. We call the 0.05 g the *half width*, and we draw the whole piece as a *band*. Volume F3 works with the *standard uncertainty*. It is written with the same sign ±, but it is a smaller number, and Chapter 1 of that volume tells how to find it.
:::

Half a step is the least that you have to give. A scale can also be badly set, it can stand crooked, or air can push on it [@nist2019gmp10]. The display does not tell you about these things.

## The same loss on three scales {#sec:sig-three-scales}

In the milestone lab the reading is a difference. You read the scale before the bubbles and once more after them. Each reading has its half step, so the loss has two half steps, or one whole step. The next section tells why they add.

::: example ex:sig-loss-on-three-scales (Which scale can see the gas?)
A cup loses 2.62 g. What do three scales say?

**In words.** The loss is one display minus the other. Its half width is one step of the scale. Divide it by the loss, and you have it in percent.

| Steps of the scale | What it says about the loss | Half width in percent |
| ---: | --- | ---: |
| 0.01 g | 2.62 g ± 0.01 g | 0.4 |
| 0.1 g | 2.6 g ± 0.1 g | 4 |
| 1 g | 3 g ± 1 g | 38 |

**Check by estimate.** Each scale is ten times coarser than the one before it. The percent must grow ten times too, and it does.
:::

::: figure fig:sig-bands-of-three-scales {fig=s15-12-bands-of-three-scales width=1}
One loss, seen by three scales. The dashed line is the loss of 2.62 g.
:::

The kitchen scale with steps of 1 g is not a bad scale. For 500 g of flour it is fine. For the gas in the cup it is the wrong tool, and @fig:sig-bands-of-three-scales shows it at once.

## A jug has a width too {#sec:sig-jug}

A display makes its steps for you. On a jug you do it with your eye.

::: figure fig:sig-reading-a-jug {fig=s15-12-reading-a-jug width=1}
A jug with a mark at each 50 mL. The water stands nearer to 100 than to 150. An eye at the height of the water reads it best.
:::

The marks of this jug are 50 mL apart. The water stands a little over the mark for 100. With half a step you say 100 mL ± 25 mL. Many people can halve the gap once more by eye, and then they may say 110 mL ± 15 mL. What counts is that you say what you did.

## When two bands meet {#sec:sig-two-bands-meet}

Here is the question from the first page. You foretold 2.6 g, and the cup lost 2.5 g. Is something wrong?

Two points on a line are nearly never the same. Two bands can meet. The recipe with its 5.0 g ± 0.05 g gives a band from 2.59 g to 2.65 g. The loss on your scale has a band too. Make it wider and smaller in @fig:sig-two-bands-meet.

::: figure fig:sig-two-bands-meet {fig=s15-12-two-bands-meet width=1 interactive=two-bands-meet}
A prediction on top and three results of 2.50 g with three widths. With ±0.01 g the bands stay apart. With ±0.10 g they meet. With ±0.50 g they meet as well, but such a wide band would meet nearly everything.
:::

- **The bands meet.** The two numbers agree as well as anybody can tell. You have no reason to look for a mistake. This does not show that the sum is right.
- **The bands stay apart.** Something is there that you have not counted. It can be a slip, a wrong idea, or a thing in the cup that you forgot.
- **The bands meet, and one of them is much wider than the other.** Then you have learned little. Take a finer scale. More soda is not the way here, because 5 g is the most for this cup.

So a doubt is a help. Without the two widths you could not even say if 2.5 and 2.6 agree.

::: misconception mis:sig-doubt-is-a-mistake (A doubt is a mistake)
*"Give or take 0.1 g? Then you have made a mistake. A good scientist gets the exact number."* The half width says how far the tool can see (@sec:sig-half-a-step). The best tool has one too, and it is only smaller. Nineteen students of physics at two universities in the United States were asked where the doubt of a measurement comes from [@stump2020]. The authors say that the answers fit what earlier studies had found: students tend to mix the doubt with mistakes. In everyday speech an "error" is a mistake, and in a laboratory it is not. @fig:sig-misconception-doubt-is-a-mistake shows who is more honest.
:::

::: figure fig:sig-misconception-doubt-is-a-mistake {fig=s15-12-misconception-doubt-is-a-mistake width=1}
Two reports about one cup. Lan gives a band, and it holds the true loss. Minh gives a point with no doubt, and it is wrong. The numbers are invented.
:::

## One step further: ten readings {#sec:sig-spread}

Ten classes do the milestone lab, each with a scale with steps of 0.01 g. We invented their results for @fig:sig-spread-of-ten-readings.

::: figure fig:sig-spread-of-ten-readings {fig=s15-12-spread-of-ten-readings width=1}
Ten invented losses, each from 5.0 g of soda. The line is their mean, and the band goes from the smallest to the largest. The dashed line is the mass from the sum.
:::

Each of the ten readings is good to 0.01 g. But they lie between 2.41 g and 2.52 g. So the scale is not what makes them differ. One class swirled longer, and another one had a taller cup. When you do a thing many times, the spread tells you about everything that changes from one time to the next.

The mean is 2.47 g. It has a second message. It lies 0.15 g under the 2.62 g of the sum, and no class comes near it. If some of the gas stays in the liquid each time, then each loss is too small. No number of readings can cure that. Many readings help against chance, and they do not help against something that is always there.

Volume F3 shows in Chapter 3 how to turn such a spread into one number.

::: check chk:the-width-of-a-reading
1. A scale has steps of 0.2 g and shows 7.4 g. Between which two masses can the true one lie?
2. In @fig:sig-check-band, which of the results A, B and C agree with the prediction? Which one tells you the least?
3. A result is far from the prediction, and both bands are narrow. A friend says: "Then make the band wider until they meet." Why is this no way out?
:::

::: figure fig:sig-check-band {fig=s15-12-check-band width=0.95}
A prediction and three results for the second question.
:::
