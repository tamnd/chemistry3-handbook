---
title: Rods on a line
---

A tray of beads can only be counted by a program. So take the smallest liquid that you can count by hand.

## Three rods, 35 ways {#sec:rdf-three-rods}

A line has ten places. Three rods lie on it, and each covers two places. The rods are alike, and they may not overlap. That is all. How many ways are there?

You could list them, and @fig:rdf-rods-35 does. There is a shorter way. Three rods take six places, so four places stay free. From left to right you have seven things in a row: three rods and four free places. A way is a choice of the three things that are rods. This gives
$$ \binom73 = 35. $$

::: figure fig:rdf-rods-35 {fig=p6-11-rods-all-35 width=1}
All 35 ways of three rods on ten places. The mark at a way says that the first two rods touch. There are 15 such ways.
:::

Now measure in each way the distance from the left end of the first rod to the left end of the second. Call it the step. The smallest step is 2, because then the rods touch.

::: example ex:rdf-rods (Which step has the most ways?)
Let the first two rods touch. Then they are like one longer thing. You have this thing, one more rod, and four free places: six things, and two of them are not free places. That is $\binom62 = 15$ ways.

Let one free place be between them. Then this place belongs to the thing, and only three free places are left. Now there are five things, and $\binom52 = 10$ ways.

It goes on like this:

| step | 2 | 3 | 4 | 5 | 6 |
| ----------- | --: | --: | --: | --: | --: |
| ways | 15 | 10 | 6 | 3 | 1 |

Table: The step from the first rod to the second. The sum is 35.

*Look back.* Touching is the most common step, with 43 % of the ways. And look at what we put in: a length, and the rule that two rods cannot overlap. We put in no pull.
:::

::: figure fig:rdf-gap-counts {fig=p6-11-gap-counts width=0.9}
The ways for each step. Three rods and four free places.
:::

How can rods be close together if nothing pulls them? Look at the third rod. When the first two touch, they leave it much room, and it has 15 ways. When the first two are far apart, they leave it one. *The near pair is common because it gives ways to the others.*

@fig:rdf-push has the same thing in the words of pushes. The rod in the middle is hit from the right by the third rod. From the left, out of the small gap, nothing comes. So, over many hits, it is driven to its neighbour. Both stories are true, and the count gives the number.

::: figure fig:rdf-push {fig=p6-11-push-from-behind width=1}
Three rods, and what the third one can do. When the first two touch, it has many places. When they are far apart, it has one place left.
:::

## A long line {#sec:rdf-long-line}

There is a snag. Our line has ends. Even two rods without a third have the steps 2, 3, 4, ... with 7, 6, 5, ... ways, only because a short pair fits into the line more often than a long one. We want a line so long that the ends do not matter. Then we can compare with chance, as in Section 1.

For such a line the count is just as short. Take rods that cover five places each. On 100 places there are 16 rods, and 20 places are free. Go to the right from the end of one rod. The next thing is either a free place or a rod, and there are 20 free places for 16 rods. So it is a free place with the chance $20/36 = 0.56$. And so on for the next thing. *Each step that is one place longer is less frequent by the same factor, 0.56.* You prove it in @exr:rdf-one-factor.

@fig:rdf-fuller has the function $g$ for this line and for two others. The number at 5 places says how much more often two rods touch than chance would have it.

::: figure fig:rdf-fuller {fig=p6-11-fuller-line-higher-peak width=1}
Rods of five places on a long line. They cover 20, 50 or 80 % of it. Computed in full from the count, without random numbers.
:::

| share of the line that is covered | 10 % | 20 % | 50 % | 80 % |
| --------------------------------- | ---: | ---: | ---: | ---: |
| $g$ at touch, 5 places | 1.09 | 1.19 | 1.67 | 2.78 |
| $g$ at 9 places | 1.00 | 0.98 | 0.80 | 0.26 |
| $g$ at 10 places | 1.00 | 0.99 | 0.95 | 1.38 |

Table: The function for rods of five places on a long line.

Three things happen when the line gets fuller.

- The first peak grows.
- Behind it comes a valley. Where the neighbour is, no other rod can begin.
- A second peak comes at 10 places. There is the neighbour of the neighbour.

And look at the other end of the table. With 10 % the function is one nearly everywhere (@fig:rdf-thin-line). In a thin gas the others are so far away that they do not push. *A peak comes from the crowd, and the crowd needs no pull for it.*

::: figure fig:rdf-thin-line {fig=p6-11-thin-line-is-flat width=0.9}
The thin line. Rods of five places cover 10 % of it. Nearer than 5 places nobody comes, and beyond that chance rules.
:::

So this is the answer to the question before Section 1. For hard balls without a pull the most common place of a second ball, for equal room, is right beside the first one.

::: check chk:rdf-rods
1. @fig:rdf-check-more-rods has three curves for rods of five places. Order them by the number of rods.
2. Four rods of two places lie on ten places. Count the ways as we did, and the ways in which the first two touch.
3. All three rods get a small pull to each other. Does the share of the ways with a touching pair go up or down? Is it zero without the pull?
:::

::: figure fig:rdf-check-more-rods {fig=p6-11-check-more-rods width=1}
For the first question. The same rods, and three different numbers of them.
:::
