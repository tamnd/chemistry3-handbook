---
title: The First Seconds of Sugar
---

A leaf takes in carbon dioxide and makes sugar. For a hundred years people knew what goes in and what comes out, and nobody knew the way between. The way is short: a few seconds after the gas has gone in, the first sugar is there. How do you look into something that is over so quickly? You mark the carbon atom, and then you *stop the time*.

## Twenty minutes are not enough {#sec:fol-twenty-minutes}

Carbon has a radioactive isotope that clicks well, carbon-11. Between 1938 and 1942 Samuel Ruben and Martin Kamen in Berkeley did hundreds of experiments with it, in plants, algae and bacteria [@wikipediaruben2026]. They had to run. Carbon-11 has a half-life of 20.36 minutes [@iaealivechart2026].

::: example ex:fol-short-mark (A mark that does not wait)
*Question.* What share of the carbon-11 is left after 41 minutes, after three hours, and after a day?

*Plan.* Divide the time by the half-life, and halve so many times.

*Work.* $41/20.364 = 2.01$ half-lives, so $2^{-2.01} = 0.25$. After three hours it is $180/20.364 = 8.84$ half-lives, and $2^{-8.84} = 0.0022$. After a day it is 70.7 half-lives, and $2^{-70.7} = 5 \times 10^{-22}$.

*Check.* Ten half-lives make a factor of about 1000. Seventy make $1000^7 = 10^{21}$. That fits.

*What it means.* A sample with 1000 decays in a second has 1.8 million atoms of carbon-11. A day later not one of them is left. Whatever you want to do with your sample, you have to do it in two or three hours.
:::

To find *in which substance* the mark is, you have to part the substances of a cell from each other. In those years that took much longer than an hour. The work of Ruben and Kamen also had another trouble: the marked substance stuck to the proteins of the cells, and so it seemed to be something that it was not [@wikipediaruben2026]. You know this from Chapter 8. A trace of a substance sticks to whatever is there.

In February 1940 Kamen and Ruben found another isotope, carbon-14 [@wikipediakamen2026]. Its half-life is 5700 years. Now there was all the time in the world.

::: figure fig:fol-twenty-minutes {fig=p10-09-twenty-minutes-or-five-thousand-years width=1}
What is left of two marks during a day. Carbon-11 is practically gone after three hours. Carbon-14 has not even lost one part in a million. Computed from the half-lives [@iaealivechart2026].
:::

## Algae in a lollipop {#sec:fol-lollipop}

After the war Melvin Calvin, Andrew Benson, James Bassham and many others in Berkeley took up the question with carbon-14. They used green algae, single cells that all do the same at the same time. The algae floated in a flat round glass between two lamps. It looked like a lollipop, and so they called it.

::: figure fig:fol-lollipop {fig=p10-09-lollipop-of-algae width=1}
The idea of the lollipop, not a plan to build one. The algae work in steady light with common carbon dioxide. At the time zero the gas carries a mark. After a chosen time all of the algae fall into alcohol, and everything in them stands still. A drawing of ours after the lecture of 1961 [@nobelcalvin1961].
:::

The clever part is not the glass. It is the clock. The algae make sugar all the time, before the mark and after it. Nothing starts at time zero but the *mark*. And at the end nothing stops slowly: the cells are killed at once. So the experiment has one thing to choose, the time between. It went from many minutes down to parts of a second [@nobelcalvin1961].

## Spots on paper {#sec:fol-spots}

How do you see where the mark is? A drop of the juice is put on the corner of a sheet of paper. A liquid creeps through the paper and takes the substances along, some far and some less far. Then the sheet is turned, and another liquid creeps in the other direction. At the end each substance sits at a place of its own. This is paper chromatography. You see nothing, for the amounts are far too small.

Now lay a photographic film on the paper and wait. Where a marked substance sits, the electrons of the carbon-14 blacken the film. *The atoms draw their own map.*

::: figure fig:fol-spots {fig=p10-09-spots-on-paper width=1}
Two sheets as a sketch. Left, after 30 seconds of marked carbon dioxide: more than a dozen spots. Right, after 5 seconds: a few, and one of them is much darker. The places are invented. That there are many after 30 seconds and that few rule after 5 is from the lecture [@nobelcalvin1961].
:::

A spot has no name on it. To find the names of the spots after 30 seconds took about ten years of work by many people [@nobelcalvin1961]. They cut out a spot, washed the substance off, let chemistry work on it, and looked where the mark went.

After 30 seconds the carbon has already gone through a whole network. So many spots tell little about the *order*.

## Five seconds, and less {#sec:fol-five-seconds}

So shorten the time! After five seconds the phosphates of a few sugars and sugar acids rule the picture. In parts of a second one single substance stands out. It holds more than 80 or 90 percent of all marked carbon. Its name is phosphoglyceric acid, and it has *three* carbon atoms [@nobelcalvin1961].

Compare with your prediction. For five seconds the answer lies between *A* and *B*: a few substances, and one far in front. The thousands of reactions of a cell do run in these five seconds. But the marked carbon has only one door to come in, and behind the door the ways branch step by step.

Now look at the rule, for it holds for each chain of reactions. *Do not ask which spot is the darkest. Ask which spot takes a larger share, the shorter the time gets.*

::: example ex:fol-line-to-zero (Back to time zero)
*Question.* Three invented substances share the mark in this way. Which one is the first?

| Time, s | First column | Second column | Third column |
| ---: | ---: | ---: | ---: |
| 5 | 82 | 17 | 1 |
| 10 | 68 | 29 | 3 |
| 30 | 37 | 44 | 19 |
| 60 | 20 | 39 | 41 |

: Shares of the whole mark in percent. Invented, from the program in `data/P10/pools-model`.

*Plan.* Draw each share against the time, and follow it back to zero. At time zero only the first substance can have a mark.

*Work.* Take the two shortest times and a straight line. The first column goes from 68 up to 82 when the time gets 5 seconds shorter. Five seconds more, and it is $82 + 14 = 96$. The second goes to $17 - 12 = 5$, and the third to $1 - 2 = -1$, that is, to nothing.

*Check.* The three numbers at zero must add up to 100, and they do: $96 + 5 - 1 = 100$. The curves are bent, and with the right bend the first column goes to 100 and the second to 0.

*What it means.* The first column is the first substance. Look at the row for 60 seconds, too: there it has the *smallest* share of the three. Somebody who looks once, after a minute, gives the prize to the wrong one.
:::

::: figure fig:fol-first-substance {fig=p10-09-first-substance width=1 interactive=first-substance}
The shares of the mark in the three substances of @ex:fol-line-to-zero. The first substance begins with all of it and loses its share all the time. The second one goes through a top. The third keeps what it gets. A model with invented numbers.
:::

::: note {for=history}
The lecture of 1961 names one person after another, and still it left out much. Andrew Benson, who did a large part of the work with the paper and the film, stands in it only among others. He wrote his own memories forty years later [@benson2002], and we have read the summary of them. The cycle has the name of Calvin in many books, and the names of three people in others.
:::

## Three carbon atoms from five and one {#sec:fol-five-and-one}

The first substance has three carbon atoms, and the marked one sits at the end, in the acid group. So people did an easy sum: three is one plus two. For years they looked for a substance with *two* carbon atoms that takes up the carbon dioxide. They did not find it [@nobelcalvin1961].

The mark had told the truth. The sum was the mistake. A piece of three carbon atoms can also be a *half*:

::: figure fig:fol-five-and-one {fig=p10-09-three-carbons-from-five-and-one width=1}
A sugar with five carbon atoms, ribulose bisphosphate, takes up one marked carbon dioxide and falls into two equal parts of phosphoglyceric acid, with three carbon atoms each. Only one of the two has the mark. The phosphate groups are drawn as a P.
:::

Five and one are six, and six are two times three. How did they find the five? With the light switch. In light the marked substances reached a steady level. Then the lamp was turned off. At once the phosphoglyceric acid *rose*, and the sugar with five carbon atoms *fell*. So the step from the sugar to the acid goes on in the dark, and the step that uses the acid up needs light [@nobelcalvin1961]. Then they did the opposite and left the lamp on, but took the carbon dioxide away. Now the acid fell and the sugar rose.

Think of two pools with a pipe between them. Close the pipe behind a pool, and it fills. Close the pipe before it, and it runs empty. The whole cycle is in Volume B2 (@def:psn-calvin-cycle), and @sec:psn-five-threes shows how three carbon atoms become five again. You need no plant to see that. Paper strips will do (@lab:psn-strips-of-carbon).

::: check chk:fol-who-is-first (Who is first?)
@fig:fol-check-first shows the shares of the mark in three substances *K*, *L* and *M* after different times.

1. Which substance is the first?
2. Which one has the largest share after 40 seconds? Is it an earlier or a later one?
3. *L* and *M* both go to zero at time zero. Which of them comes first, and how do you see it?
4. An experiment has only one time, 40 seconds. What would people think?
5. All shares together are 100 percent at each time. Does this mean that the whole mark stays the same?
:::

::: figure fig:fol-check-first {fig=p10-09-check-who-is-first width=1}
For @chk:fol-who-is-first. Shares of the mark in three invented substances, a model.
:::
