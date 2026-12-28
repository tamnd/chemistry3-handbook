---
title: How Clean Is Clean?
---

A carrier takes the trace along. It also takes a little of everything else. Water sits between the grains, other ions stick to the outside, and a companion has come over that nobody invited. If the companion is active as well, the counter counts it too, and the counter does not ask who is speaking. So how clean must the sample be, and how do you know that it is?

::: definition def:inv-radiochemical-separation (Radiochemical separation) {lean="none: a definition, with nothing to prove"}
A **radiochemical separation** parts active nuclides of *different elements* from each other by chemistry. Its result is judged by activity, not by mass, and it holds for a stated time.
:::

The end of the sentence may surprise you. We come back to it.

## One step with colour {#sec:inv-one-step}

Nobody can see a trace. So let us first look at something that has the same arithmetic and can be seen: two dyes, one blue and one yellow, in water. On the water lies a second liquid that does not mix with it. After the shaking most of the blue has gone up into the second liquid, and most of the yellow has stayed below. Chapter 12 of Volume A3 gives this habit a number, the *distribution ratio* (@def:pre-distribution-ratio).

::: figure fig:inv-goes-over {fig=p10-08-share-that-goes-over width=1}
Two dyes and two liquids. Of the blue one, 90 of 100 molecules have gone up. Of the yellow one, 1 of 100 has gone with them. An invented pair of dyes.
:::

The upper layer looks blue, but it is not pure. One of a hundred yellow molecules has come along. The blue also has a loss, for ten of a hundred are still below. *Each step cleans, and each step costs.*

## Again, and again {#sec:inv-steps}

Now take the blue layer away and wash it with fresh water. The same thing happens once more, with the same shares: 90 percent of the blue stays above, and of the yellow only one percent of what was left. Then a third time.

::: derivation der:inv-repeated (What is left after several steps) {lean="none: a product of equal factors"}
In each step a share $s$ of a substance leaves, and the share $1-s$ stays. After the first step $1-s$ is left. The second step takes the same share of *what is left*, not of what was there at the start. So we multiply: $(1-s)(1-s)$. After $n$ steps, where $n$ is here a number that is counted,
$$ \frac{N_n}{N_0} = (1-s)^{n}. $$ {#eq:inv-repeated}
It is the law of the portions (@eq:pre-left-behind), with the share given at once. The sum needs one thing: the share must be the same in each step.
:::

::: example ex:inv-three-times (Three times)
*The question.* Of the companion 1 percent stays in each step. Of the wanted nuclide 90 percent stay. What is left of each after three steps?

*Guess first.* Is a third step worth the trouble?

*Work.* For the companion $s = 0.99$, and @eq:inv-repeated gives $0.01^3 = 10^{-6}$. One atom of a million is left. For the wanted nuclide $s = 0.10$, and $0.90^3 = 0.73$.

*Look back.* The third step made the sample a hundred times cleaner and took a tenth of the goods. Powers do this. *A small share, repeated, goes to nothing fast, and a large share, repeated, goes slowly.* That is why chemists repeat a middling step three times and do not search for one perfect step.
:::

::: figure fig:inv-again {fig=p10-08-again-and-again width=1 interactive=again-and-again}
The share of the companion that is left after one to five steps, for three values of the share that stays in each step. Each step down on the scale is a factor of ten. In the web edition you choose the share.
:::

::: figure fig:inv-clean-lost {fig=p10-08-clean-against-lost width=1}
What the same steps do to the companion and to the wanted nuclide. The companion falls by a factor of a hundred in each step. The wanted nuclide loses a tenth.
:::

When do you stop? When the companion is so small that the counter cannot tell it from the blank. More steps after this cost goods and time, and the time costs too, because the sample decays while you work.

How do you *know* the share of a step? You try the step on the companion with nothing else there. Hahn and Strassmann did so in 1938. Their question was a grave one: does uranium, or thorium, or protactinium come down with barium by accident? They let the barium salt form in a solution with an activity of about 400,000 particles per minute from such elements, and none of the wanted kind. The solid showed 14 per minute [@hahnstrassmann1939]. That is one in 29,000, in one step. It is the *blank* of the whole way, the same idea as in Volume A3 (@sec:pre-blank-goes-along). Without this dull number the great claim of that winter would have had no floor.

::: check chk:inv-how-many-steps
In @fig:inv-check-steps each line belongs to one way of cleaning.

1. A sample must hold less than one of ten thousand of the companion. How many steps does each way need?
2. The wanted nuclide loses 5 percent in each step of way A and 20 percent in each step of way B. Which way keeps more of it?
:::

::: figure fig:inv-check-steps {fig=p10-08-check-how-many-steps width=1}
For @chk:inv-how-many-steps. The share of the companion that is left, after each step, for two ways of cleaning. Invented.
:::

## Pure until Tuesday {#sec:inv-pure-until}

Barium-140 decays to lanthanum-140, and this one decays again, to a cerium that is at rest. Suppose that you have cleaned the barium so well that not one lanthanum atom is left. You write "pure" on the label. *At what time did you write it?*

One hour later 1.7 lanthanum decays come with each hundred of barium. One day later there are 35, compared with the barium that is left. Nobody has made a mistake. The barium makes its companion itself.

::: figure fig:inv-lanthanum {fig=p10-08-lanthanum-grows-back width=1}
Barium-140 is freed of its daughter at the time zero. The full discs follow the mother, the open ones the daughter. After 5.7 days both have the same activity. From then on the daughter is a little ahead. Computed from the two half-lives, 12.75 days and 1.68 days.
:::

This is the chain of two decays from F1 (@eq:req-chain). The mother has a half-life of 12.75 days, the daughter of 1.68 days [@iaealivechart2026]. The daughter grows until its activity is as large as that of the mother (@eq:req-tmax), and then the two fall together. After three days it stands at 0.65 of the first activity of the barium, after 5.7 days at 0.74, and after ten days at 0.65 again.

Now read the paper of 1939 with these eyes. One of the activities in the barium behaved in an odd way. It "increases gradually for several days, reaches a maximum, and then decreases". The authors read the growth as a half-life of less than 40 hours, and the fall as about 300 hours [@hahnstrassmann1939]. Today's values are 40.3 hours and 306 hours. *They had seen barium-140 and lanthanum-140, and they knew the times before they knew the names.* A sample that gets more active while it lies in a closed drawer is not dirty and not haunted. It has a daughter.

::: remark rem:inv-purity-date (A purity has a date)
For a stable substance "99.9 percent pure" stays true in the bottle. For a radioactive one it needs a day and an hour. This can also be a gift. If a mother with a long life keeps making a daughter with a short one, the daughter can be taken from the same mother again and again. F1 worked with such a pair (@sec:req-generator).
:::
