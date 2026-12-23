---
title: Wash Three Times
---

The sand lies on the paper, and the last drop has fallen. The solution in the glass is clear, and the sand looks clean. How much of the salt is where?

## The film that stays {#sec:sep-film}

@fig:sep-three-views looks at the wet sand in three ways. You see only that it is dark and sticks together. Between the particles you find the reason: a film of water, held by the grains, with the ions still in it. This water does not fall, because it clings to the sand more strongly than its small weight pulls.

::: figure fig:sep-three-views {fig=a1-02-three-views-wet-sand width=1}
Wet sand in three ways. The film holds the same salt water that ran into the glass, with as many ions in each millilitre.
:::

So the sand keeps a *volume*, and with it a *share* of the salt. If 60 mL of water went in and 6 mL stay, then a tenth of the water stays and a tenth of the salt with it. The film does not know that you want the salt. It takes its share of everything that is dissolved.

This also says what washing is. Fresh water does not push the salt out. It *thins* the film, the film drains down to its old volume, and what stays is the same volume of a weaker solution.

## Sixty millilitres, two ways {#sec:sep-sixty}

Now to your prediction. F2 rinsed a wet sand with the law of the rinse (@ex:cry-rinse-the-sand). Here the sand is dry at the start, so the first wash is a special one: it has to fill the film before anything can run off. @fig:sep-salt-stays follows both plans.

::: figure fig:sep-salt-stays {fig=a1-02-salt-stays-in-the-gaps width=1}
The salt that stays in the film, after one wash with 60 mL and after each of three washes with 20 mL. The film holds 6 mL each time. The colour stands for the salt.
:::

::: example ex:sep-wash (One wash or three)
Dry sand holds 5.00 g of salt and keeps 6 mL of water. How much salt comes back with 60 mL of water, in one portion and in three?

*One portion.* 6 mL of 60 mL stay, so the share that stays is
$$ \frac{6}{60} = \qty{0.100}{}. $$
A tenth of the salt, 0.50 g, stays in the sand, and 4.50 g come back.

*Three portions of 20 mL.* After the first one 6 mL of 20 mL stay. Then 20 mL come to the 6 mL, and 6 mL of 26 mL stay, two times:
$$ \frac{6}{20} \times \frac{6}{26} \times \frac{6}{26} = \qty{0.016}{}. $$
Only 1.6 percent of the salt, 0.08 g, stays, and 4.92 g come back.
:::

The same water, the same sand, the same patience, and six times less salt is lost. If you had chosen the second line of the prediction, you were careful, and still too careful.

It looks like a trick, so ask where the gain comes from. In plan A all of the water leaves with *one* strength, and the film that stays behind has this same strength. In plan B the first 14 mL carry away seven tenths of the salt at once, and the next portion meets a much weaker film. No water is wasted on salt that is already gone.

## The law of the washes {#sec:sep-law}

Sand, filter paper, the wall of a beaker, a drop in the tip of a pipette: the story is always the same. Each wash leaves a fixed share of what it found.

::: law law:sep-n-washes (What n washes bring back) {evidence=lab:sep-salt-back lean="none: a measured statement about washing; its mathematics is the power of a number"}
If each wash leaves the share $f$ of what it found, then after $n$ washes the share $f^n$ is left behind, and the share that has come through is
$$ 1 - f^n . $$ {#eq:sep-n-washes}
For a film of volume $r$ and washes of volume $v$ that mix with it completely, $f = r/(r+v)$. For the first wash of a dry solid, the share is $r/v$.
:::

In the example $f = 6/26 = 0.23$. Each wash takes away three quarters of what is still there, whatever that is. So the salt goes down fast at first and never reaches zero. Drawn as a mass, the curve gets flat. Drawn as a logarithm, it is a straight line, because each wash is one equal step (@fig:sep-share-left).

::: figure fig:sep-share-left {fig=a1-02-share-left-line width=1}
The share that is left after each wash with 20 mL, on a scale of equal factors. From the first wash on, the points lie on a line. A smaller film, or a larger wash, makes it steeper.
:::

The line answers the practical question: how often? You want 99 percent, so at most 0.01 may stay. For a film that is there from the start,
$$ f^n \le \qty{0.01}{} \quad\text{gives}\quad n \ge \frac{\log \qty{0.01}{}}{\log f} . $$
With $f = 0.23$ this is $2/0.64 = 3.1$. There is no tenth of a wash, so take four.

Then is it best to take the water in many tiny portions? @fig:sep-one-three gives the answer for 60 mL.

::: figure fig:sep-one-three {fig=a1-02-one-wash-three-washes width=1}
The salt that stays when the same 60 mL are shared into one, two, three or six portions. The step from one to three is worth the work. After that you earn little.
:::

From one portion to three you gain 8.4 percent of the salt, and from three to six 1.2 percent. And there is a limit from below: a portion must be large enough to reach all of the sand and to mix with the film. A spoonful wets the middle and runs through a channel. So the habit of the laboratory is *three to five portions*, and now you know that it is no superstition. @fig:sep-wash-row shows how the sand gets pale.

::: figure fig:sep-wash-row {fig=a1-02-wash-slider interactive=wash-slider width=1}
Three beds of sand, each with 60 mL of water: in one portion, in two, in three. The colour is the salt that is still in the film. In the web edition you can choose the number of portions and what the sand holds back.
:::

## When washing takes too much {#sec:sep-too-much}

Until now you wanted what is dissolved, and the solid went into the bin. In Chapter 9 it will be the other way round. There the solid is the analyte, a white powder on a filter, and washing has to free it from the film. The law of the washes is the same. But no solid is perfectly insoluble. Each wash takes the dirt away, and a little of the solid too (@fig:sep-wash-hurts).

::: figure fig:sep-wash-hurts {fig=a1-02-when-more-washing-hurts width=1}
Two errors of a washed solid, with invented numbers. The dirt falls by the same factor with each wash. The loss of the solid grows by the same amount each time. The total is smallest after three washes.
:::

The dirt goes down in factors, and the loss goes up in equal steps. So there is a best number, and it is small. The person who washes ten times "to be sure" is less sure than the one who stops at three.

## The same law with two liquids {#sec:sep-two-layers}

A solid with a film is only one case. When water that holds a dye is shaken with a little oil, the dye shares itself between the two. The layers part, the oil is taken away, and the water gets fresh oil. Each time the water keeps the same share, so $f^n$ is back (@fig:sep-two-layers).

::: figure fig:sep-two-layers {fig=a1-02-two-layers width=1}
A dye between water and oil. In the picture, each portion of oil takes three quarters of what the water still holds. After three portions 1.6 percent are left.
:::

F2 has shown how it is done with the hands, and how $f$ follows from the volumes and from the liking of the dye for the oil (@law:dis-many-portions). For an analysis there is one more thought. A share $f$ of one quarter needs four portions for 99 percent. This holds as long as $f$ stays the *same* from sample to sample. When the matrix changes, $f$ may change with it, and then the old number of portions is no longer enough. Soap in the sample would do it.

Can one be cleverer than four times? Yes: let the portions meet the solid one after the other without a pause. A [column]{.idx} is a tube with a fine powder in it, and the liquid runs through from the top. Each thin layer of the powder does what a whole funnel does, and passes its liquid on to the next layer (@fig:sep-funnel-column).

::: figure fig:sep-funnel-column {fig=a1-02-funnel-and-column width=1}
One funnel shares a dye once. A column is like many small funnels, one below the other. Two dyes that differ only a little go apart after many layers. A drawing.
:::

A single funnel cannot part two substances that like the oil almost equally. A hundred layers can, because small differences multiply just as large ones do. This is chromatography (@sec:tlc-four-tools).

::: check chk:sep-washes-for-99
1. @fig:sep-check-99 has the lines of two filters. How many washes does each need so that 99 percent come through?
2. A film of 2 mL is washed with 8 mL at a time. Which share stays after each wash, and which after three?
3. Your friend washes with 60 mL at once and says: "I used three times as much water as you did per wash, so I am three times as clean." What does he forget?
:::

::: figure fig:sep-check-99 {fig=a1-02-check-washes-for-99 width=1}
For the check. Two filters. The dashed line is the goal.
:::
