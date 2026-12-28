---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. "Over the chondrite" means that a content is divided by the content of the same element in the chondrite, and "our mantle rock" is the one of @ex:ppm-bulk-d. "Batch" always means @eq:ppm-batch. No problem asks you to look for a stone or to test one. Where a lava, a rock or a sentence is invented, we say so.

## First steps

::: exercise exr:ppm-three-first-drops {level=1 kind=computation}
In our mantle rock potassium has $D = 0.009$, strontium 0.031 and ytterbium 0.127.

- *(a)* How many times richer than the rock is the first drop, for each of the three?
- *(b)* How many times richer is a batch at 2 percent?
- *(c)* Which of the three loses the largest part of its lead between the first drop and 2 percent? Why this one?
:::

::: exercise exr:ppm-strontium-line {level=1 kind=computation}
@fig:ppm-strontium-line shows $D$ of strontium in rocks that have only olivine and plagioclase. Olivine has 0.014, and plagioclase has 1.83.

::: figure fig:ppm-strontium-line {fig=e4-05-problem-strontium-line width=1}
From a rock of olivine on the left to a rock of plagioclase on the right. Computed with @eq:ppm-bulk.
:::

- *(a)* Read $D$ at 25 percent plagioclase, and then compute it.
- *(b)* From which share on is strontium compatible in such a rock?
- *(c)* A rock has half plagioclase and half diopside, with 0.12 for the diopside. What is $D$ now?
:::

::: exercise exr:ppm-divide-by-the-chondrite {level=1 kind=data}
A basalt of the Moon, brought back by Apollo 11, has 15 ppm of samarium, 2.0 ppm of europium and 20 ppm of gadolinium [@anderson1972]. The chondrite has 0.156, 0.0601 and 0.211.

- *(a)* Divide each by the chondrite.
- *(b)* In ppm, gadolinium is the largest of the three. Is it so over the chondrite, too?
- *(c)* Compute $\mathrm{Eu/Eu^{*}}$.
- *(d)* How many ppm of europium would the stone have without a notch?
:::

::: exercise exr:ppm-what-stays-behind {level=1 kind=computation}
Our mantle rock, with 2.7 over the chondrite, gives a batch of 10 percent. $D$ is 0.0212 for cerium and 0.1272 for ytterbium.

- *(a)* What do melt and crystals have of both elements?
- *(b)* Test both balances.
- *(c)* What is $(\mathrm{Ce/Yb})_\mathrm{N}$ in the melt, in the rock and in the crystals? Put the three in order and say what you see.
:::

## A little further

::: exercise exr:ppm-share-from-one-witness {level=2 kind=derivation}
Somebody knows the rock from which an invented lava came. An element with $D = 0.010$ is 15 times as rich in the lava as in the rock.

- *(a)* Solve @eq:ppm-batch for $F$, with signs first.
- *(b)* Compute $F$ for the lava.
- *(c)* The factor 15 is known to 10 percent, so it lies between 13.5 and 16.5. Between which shares does $F$ lie?
- *(d)* Somebody else finds a lava with a factor of 120 for the same element. What does your formula say, and what do you conclude?
:::

::: exercise exr:ppm-steep-end {level=2 kind=data views=true}
@fig:ppm-steep-end shows the pattern of an invented lava.

::: figure fig:ppm-steep-end {fig=e4-05-problem-a-steep-end width=1}
An invented lava. On the left it lies high, and at the right end it falls steeply.
:::

- *(a)* Which mineral may have stayed behind in the rock? From what do you see it?
- *(b)* What would this say about the depth?
- *(c)* Change the view. Draw the place in the rock where it happened, with four grains and a little melt between them. Put ten atoms of cerium and ten of ytterbium into your picture, in the places where most of them sit.
- *(d)* Sketch the pattern of the crystals that stayed behind, on the same axes.
- *(e)* Name another story that gives the same pattern of the lava.
:::

::: exercise exr:ppm-nickel-leaves {level=2 kind=computation}
A melt has 300 ppm of nickel and 20 ppm of cerium. It cools, and 30 percent of it leave as crystals of olivine. For nickel we take $D = 10$, a round number of ours, and for cerium 0.0069.

- *(a)* What does the rest of the melt have of both? Use @eq:ppm-crystals.
- *(b)* How much nickel do the olivine crystals have on the average?
- *(c)* What does the melt have when only 10 percent have left?
- *(d)* One of the two elements tells you that olivine has left. The other tells you how much of the mantle had melted. Which is which, and why?
:::

::: exercise exr:ppm-ask-the-notch {level=2 kind=data}
**Ask the stone.** An invented lava has 14.6 of samarium, 13.1 of europium and 14.6 of gadolinium, over the chondrite. We suppose that it had a flat pattern with 10 for all three before plagioclase left it. The coefficients of plagioclase are in @sec:ppm-one-mineral.

- *(a)* Which share of the melt has become plagioclase? Try 10 percent, a third and a half.
- *(b)* What did the stone keep, and what did it lose?
- *(c)* When did it lose it? What can you say from these three numbers, and what not?
:::

::: exercise exr:ppm-a-ratio-that-stays {level=2 kind=derivation}
Two traces start with the contents $C_{0,1}$ and $C_{0,2}$.

- *(a)* Write the ratio $C_1/C_2$ in a batch. Sort it into the ratio of the rock, times a second factor.
- *(b)* When does the second factor come close to 1? Answer with a sentence about $D$ and $F$.
- *(c)* In our mantle rock potassium has 0.0094 and rubidium has 0.0140. Compute the factor for potassium over rubidium at 2, 5 and 10 percent.
- *(d)* Compute it also for potassium over ytterbium, with 0.1272.
- *(e)* You want to know the ratio of two elements *in the mantle*, and you have only a lava. What do you look for? You want to know the melted share. What do you look for then?
:::

::: exercise exr:ppm-full-of-metals {level=2 kind=context}
**Check a sentence.** On an invented tour of a volcano the guide says: "This lava is full of rare metals, so the mantle down there must be full of them, too."

- *(a)* What is right in the sentence?
- *(b)* Our mantle rock gives a lava with 19 ppm of cerium at 7 percent. How many ppm did the rock have?
- *(c)* What would be a better sentence? Write it with one number in it.
- *(d)* Is there an element for which the lava is *poorer* than the mantle? Name one, and give the reason.
:::

## Hard ones

::: exercise exr:ppm-two-unknowns {level=3 kind=derivation views=true}
An invented lava has 40 of element X and 9.0 of element Y, over the chondrite. In its rock $D_\mathrm{X} = 0.010$ and $D_\mathrm{Y} = 0.20$. The rock had the same content $C_0$ of both, over the chondrite. Both $C_0$ and $F$ are unknown.

- *(a)* Write the two equations, and find $F$ and $C_0$.
- *(b)* Change the view. Each equation gives $C_0$ for each $F$, and this is a straight line. Draw both lines for $F$ from 0 to 0.10. Where is your answer in the picture?
- *(c)* The measurement of Y was 10 percent too low, so the true value is 9.9. How do $F$ and $C_0$ change? Look at your picture first, and then compute.
- *(d)* What would the picture look like for two elements with nearly the same $D$? Why is such a pair a bad choice?
:::

::: exercise exr:ppm-three-lavas {level=3 kind=data}
Three invented lavas come from one volcano. Two traces were measured in each. In the rock below, $D$ is 0.005 for P and 0.10 for Q.

| Lava | P, ppm | Q, ppm |
| :--- | ---: | ---: |
| 1 | 402 | 85 |
| 2 | 118 | 58 |
| 3 | 200 | 40 |

Table: Three invented lavas.

::: figure fig:ppm-three-lavas {fig=e4-05-problem-three-lavas width=1}
The three lavas in one plot. Both axes go in powers of ten.
:::

- *(a)* Suppose that lava 1 was a batch of 2 percent. Which contents did its rock have?
- *(b)* Can lava 2 come from the same rock? With which share?
- *(c)* Can lava 3?
- *(d)* Draw the line of all batches of the rock of lava 1 into the figure. What do you see about the three points?
- *(e)* Tell the simplest story that fits all three. What would you measure next?
:::

::: exercise exr:ppm-fifteen-times {level=3 kind=estimation}
In orthopyroxene the measured pairs for cerium go from 0.0026 to 0.038, a factor of 15. For ytterbium they go from 0.11 to 0.67 [@arth1976]. Our means are 0.024 and 0.34.

::: figure fig:ppm-fifteen-times {fig=e4-05-problem-two-ranges width=1}
The measured pairs of two elements in orthopyroxene. The square is the mean. Data from [@arth1976].
:::

A melt from our mantle rock has 30.1 of cerium and 14.3 of ytterbium, and the rock had 2.7 of both.

- *(a)* Guess first: which element gives the better value for $F$?
- *(b)* Compute $F$ from cerium with the lowest, the mean and the highest coefficient. The other two minerals stay as they are.
- *(c)* Do the same with ytterbium.
- *(d)* One of the six answers is impossible. What does it tell you?
- *(e)* The range of cerium is wider by its factor, and still it does less harm. Why?
:::

::: exercise exr:ppm-an-earlier-loss {level=3 kind=derivation}
A rock with a flat pattern loses melt drop by drop, by @eq:ppm-fractional. $D$ is 0.0212 for cerium and 0.1272 for ytterbium, and $p$ is the share that has left.

- *(a)* Show that the crystals keep $C_\mathrm{s}/C_0 = (1-p)^{1/D-1}$.
- *(b)* Find a formula for the ratio of cerium to ytterbium in the crystals.
- *(c)* At which $p$ has the ratio fallen to one half? Are you surprised?
- *(d)* The same share leaves as *one batch*. What is the ratio then?
- *(e)* Later, 10 percent of the rock of (c) melts as a batch. Does the new basalt rise or fall to the right?
:::

::: exercise exr:ppm-one-wrong-number {level=3 kind=data}
A rock melts by 8 percent in one batch. Somebody measured five elements in the rock, the melt and the crystals and typed the invented table by hand. One number is wrong.

| Element | Rock, ppm | Melt, ppm | Crystals, ppm |
| :--- | ---: | ---: | ---: |
| P | 200 | 2240 | 22.4 |
| Q | 12 | 95 | 4.8 |
| R | 50 | 189 | 73.9 |
| S | 30 | 20.5 | 30.8 |
| T | 2000 | 269 | 2151 |

Table: An invented analysis with one mistake.

- *(a)* Which number is it? You do not know any $D$.
- *(b)* What should stand there, and what kind of mistake was it perhaps?
- *(c)* Compute $D$ for all five elements. Which are incompatible?
- *(d)* For T the melt has far less than the rock. Is this a second mistake?
:::

::: exercise exr:ppm-notch-and-hill-together {level=3 kind=computation}
Take the two stones of @fig:ppm-two-moon-rocks. Over the chondrite the basalt has Sm 96.2, Eu 33.3 and Gd 94.8. The anorthosite has 0.32, 13.5 and 0.24.

- *(a)* In thought, mix one part of the basalt with nine parts of the anorthosite. Has the mixture a notch or a hill?
- *(b)* Do the same with one part to four.
- *(c)* Find the mixture in which nothing is left to see. Two digits are enough.
- *(d)* Somebody says: "So the Moon has five times as much bright rock as dark rock." What is wrong with this step?
:::
