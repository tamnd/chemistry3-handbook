---
title: A measured gel
---

A count on paper is cheap. Does a real mixture turn into a gel where the count says?

## One mixture, 111 minutes {#sec:gel-one-measured}

A group in Prague and Clermont-Ferrand [@strachota2019] mixed two sorts of molecules. The first one has arms at the ends of a long, flexible chain. By design it has four. But the synthesis went to 95 percent only, so some molecules lack an arm. As a mean over the mass it has 3.84 arms. The partner has two arms, and the two sorts were in balance.

They put the mixture between two plates at \qty{70}{\celsius}. One plate turned to and fro a little, once in each second. At the same time they followed the conversion with infrared light. At the start the mixture answered like a liquid. After 111 minutes the elastic part of the answer overtook the liquid part. At this moment the conversion was 0.66 (@fig:gel-strachota-2019).

::: figure fig:gel-strachota-2019 {fig=m1-06-strachota-2019 width=1}
What was measured, as a sketch: two plates, one of which turns to and fro, and the two parts of the answer. They cross after 111 minutes, at a conversion of 0.66. The numbers are measured [@strachota2019]. The forms of the two curves are drawn freely.
:::

What does the count say? With exactly four arms and a partner it is $1/\sqrt3 = 0.577$. With the 3.84 arms of the real material it is $1/\sqrt{2.84} = 0.593$. So there are two numbers for the count, and the second one belongs to this mixture. The experiment came later than both.

## An older estimate {#sec:gel-older-estimate}

Before the count on the tree there was another way to foretell a gel. It uses the number average. A molecule without limit should make the *mean* size endless, so one asks when $X_\mathrm{n}$ has no limit. Count as in @der:gel-mass-average: $N_0$ molecules have $N_0f_\mathrm{av}$ arms, and there are $\tfrac12N_0f_\mathrm{av}\,p$ links. So $X_\mathrm{n} = 1/(1 - \tfrac12f_\mathrm{av}\,p)$.

::: law law:gel-carothers-too-late (The number average speaks too late) {lean="none: compares two formulas of this chapter"}
The number average has no limit at
$$ p = \frac{2}{f_\mathrm{av}}. $$ {#eq:gel-older}
For units with three or more arms this lies above the gel point of the tree. It is a conversion at which a gel must have come already, and not the one at which it comes.
:::

The reason stands in @sec:gel-stand-on-a-unit. At the gel point the number average is still small, because the many small molecules hold it down.

::: example ex:gel-two-estimates (Three numbers for one mixture)
A unit with four arms and a partner with two arms are in balance. Compute both estimates and compare them with the measurement.

*The tree.* $p_\mathrm{c} = 1/\sqrt3 = 0.58$, and with the real 3.84 arms 0.59.

*The older estimate.* One molecule with four arms needs two partners. Three molecules have eight arms, so $f_\mathrm{av} = 8/3$ and $p = 0.75$.

*The experiment.* 0.66 lies between them (@fig:gel-three-numbers-on-a-line).

*Which one is wrong?* The older one asks the wrong question. The tree asks the right one, and one of its assumptions does not hold.
:::

::: figure fig:gel-three-numbers-on-a-line {fig=m1-06-three-numbers-on-a-line width=1}
Three answers for one mixture on the axis of the conversion. The value 0.59 was computed for the 3.84 arms of the real material, 0.66 was measured, and 0.75 is the older estimate for four arms.
:::

## A ring wastes a link {#sec:gel-ring-wastes}

The tree assumed that each link goes to a new unit. In a real mixture two arms of the *same* molecule can meet. Their link makes a ring (@fig:gel-a-ring-wastes-a-link). It uses up two arms, and the molecule is not larger than before. For the way from wall to wall this link is wasted.

::: figure fig:gel-a-ring-wastes-a-link {fig=m1-06-a-ring-wastes-a-link width=1}
The same six units with links in two ways. Left: each link goes to a new unit. Right: one link closes a ring, and one unit is left outside. The number of links is the same.
:::

How many links must be wasted to explain the measurement? The net needs 59 good links where the count has 59. When the gel came, 66 of 100 arms had reacted. So 7 of them went into rings, and that is about one link in nine.

The authors did this with their full theory. When 6 of 100 arms close rings, the theory gives a gel at 0.65, and with 11 it gives 0.70 [@strachota2019]. The measured 0.66 lies in this range.

## A test that can fail {#sec:gel-test}

One can explain nearly everything afterwards. A good explanation also says what should happen in *another* experiment. If rings are the reason, then a partner that cannot bend back should bring the gel to the place of the count.

The same paper has this experiment. One partner has a short flexible chain between its two arms. Another one is stiff, with benzene rings in the middle. The first arm of the stiff partner sits on a molecule, and its second arm points away from it. Both nets were opened in the heat first, and then they formed again.

::: figure fig:gel-test-with-a-stiff-partner {fig=m1-06-test-with-a-stiff-partner width=1}
The conversion at the gel point for a flexible and for a stiff partner. The line is the count for 3.84 arms. Measured [@strachota2019]. Both values are given in the paper with the sign for "about".
:::

With the flexible partner the gel came at about 0.65. With the stiff one it came at about 0.59, where the count has it (@fig:gel-test-with-a-stiff-partner). The explanation could have failed here, and it did not.

There is a third case, and it sounds like a contradiction. A partner with a *very long* flexible chain made hardly any rings. Think of the distance: its second arm is far from the first one, and on the way it meets many strangers. So a ring is likely when the chain can bend and is short.

One more thing is special in these mixtures. Their links open again in the heat. The authors can make the net, undo it above the temperature of the gel, and make it again.

::: check chk:gel-a-measured-gel
1. Why does the section have two numbers for the count, 0.577 and 0.593?
2. In @fig:gel-check-why-later you see four mixtures at the moment when they become a gel. In which one is the largest share of the links wasted?
3. A mixture is made much thinner with a solvent. Do you expect more rings or fewer? Does the gel come sooner or later?
4. Somebody measures a gel point of 0.50 for a mixture with four arms and a partner. Can rings explain it?
:::

::: figure fig:gel-check-why-later {fig=m1-06-check-why-later width=1}
The conversion at the gel point in four mixtures, by the count and in the experiment. Invented numbers.
:::
