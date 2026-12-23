---
title: A Spoon for a Ship
---

A builder mixes dry sand and gravel and pours the mixture on a heap. Look at the foot of the heap. The gravel lies there. The fine sand sits in the middle, below the top, although the two were well mixed before (@fig:qst-heap).

::: figure fig:qst-heap {fig=a1-01-heap-in-layers width=1}
A heap that was poured from one place, cut open. Large grains roll to the foot. Small ones stay near the middle. The three scoops hold three different mixtures. The drawing is a model and not a measured heap.
:::

A heap is not a mixture any more, once it was poured. People who take a scoop from the foot, because it is the nearest place, get gravel. They can do it ten times with great care, and they will get gravel ten times.

Two things sort the grains. A large grain rolls farther down a rough slope than a small one, since the small one falls into the first hollow. And when a layer of mixed grains moves, holes open and close between them all the time. A small grain falls through a hole that is too small for a large one. So the small ones go down and the large ones come up, as in @fig:qst-sift. People who work with powder call it sifting [@wikipediasegregation2026]. You know it from the breakfast table: the dust is at the bottom of the bag.

::: figure fig:qst-sift {fig=a1-01-why-small-goes-down width=1}
Three moments in a bag that is shaken. A hole opens below, and only a small grain fits into it. Nothing pulls the small ones down harder. They have more ways to fall.
:::

In a ship, the maize was poured from a pipe. Broken kernels are smaller than whole ones, and broken ones go bad more easily. So the bad part of the cargo does not lie everywhere, and the way to the easy place is the way to the wrong bag.

## What a good sample is {#sec:qst-representative}

You cannot see from a bag if it is a good one. Two bags with the same maize may have been filled in two ways, one careful and one careless, and the careless one was lucky. So the word for a good sample speaks about the way and not about the bag.

::: definition def:qst-representative (Representative sample) {lean="none: a definition of a way of choosing, with nothing to prove"}
A **representative sample** is a sample taken in such a way that each grain of the whole had the same chance to come into it.
:::

This is a hard demand. Each grain, also the one in the middle of the hold, below ten metres of maize! That is why the best place to sample a cargo is not the hold at all. It is the belt or the pipe through which the maize comes out. There each kernel passes you once, and a cup that crosses the whole stream every ten minutes gives each of them the same chance.

There is one way out. The chances may be unequal if you know them and correct for them. In @sec:qst-plans a small corner of a field gets more spoons than its share of the ground, and then each part of the field must count with its size (@ex:qst-layers).

::: definition def:qst-sampling-error (Sampling error) {lean="none: a definition of a difference, with nothing to prove"}
The **sampling error** is the difference between what the sample contains and what the whole contains, for a perfect analysis of the sample.
:::

It has two parts, and they behave in different ways. One is a *shift*, which comes from the place and the way: the foot of the heap, the driest corner, the hour of the day. The other one is a *scatter*, which comes from chance: this time three bad kernels, next time one. The scatter gets smaller when you take more. The shift does not. If you take a hundred scoops from the foot, you know with great certainty what is at the foot.

In 1936 an American magazine wanted to know who would become president. More than two million people sent their answers. The magazine named the wrong man, because it had taken the names from lists, such as those of its own subscribers and of people with a telephone. On these lists one party had far more friends than in the country [@wikipediasampling2026]. Two million answers had made the scatter tiny. They had done nothing to the shift.

## A river has a clock {#sec:qst-river}

Water mixes itself, so is one bottle enough? In a glass, yes. In a river, @fig:qst-river shows what can happen. Below a town, the ammonium in the water goes up in the morning when people get up, and falls at night.

::: figure fig:qst-river {fig=a1-01-river-over-a-day width=1}
Ammonium in a river below a town over two days. A bottle taken each day at nine gives 3.0 mg/L each time. The mean of the day is 2.0 mg/L. The curve is invented.
:::

Somebody who drives to the river at nine each morning gets a set of numbers that agree well with each other. They are all too high by half. The good agreement looks like quality, and it is only the clock. A pump that takes a small cup every hour, day and night, and puts all of them into one bottle, would give the mean of the day with one analysis. It would also hide the peak at nine, and if you ask for the fish, then it is the peak that you want to know. So the plan depends on the question once more.

## Three plans for a field {#sec:qst-plans}

A field has no belt. You have nine bags, and you must decide where to go with your spoon. @fig:qst-plans has three ways.

::: figure fig:qst-plans {fig=a1-01-three-plans width=1}
Nine samples in a field, by three plans. The dark corner has more of the analyte than the rest. The places of the first and the third plan were drawn by a computer with a fixed start, so the picture is simulated.
:::

**By chance.** You draw nine pairs of numbers and go there, also when the place is wet or far away. No secret order in the field can cheat you. But chance leaves gaps. In the picture nobody has looked at the dark corner. It was chosen for that: when the corner is one tenth of the field, 39 of 100 such plans miss it.

**By a grid.** Nine places at equal distances. There is no large gap, it is easy to do, and you find your places again next year. The danger is an order in the field that has the same step as your grid.

**By layers.** You know something already: this corner was a rubbish place, that part is wet. So you cut the field into parts that are each more or less the same, and you draw places by chance within each part. Statisticians call it stratified sampling. If your knowledge is right, it is the best of the three. The mean of the field then needs the size of each part.

::: example ex:qst-layers (The mean of a field with a dark corner)
The dark corner is one tenth of the field. Three samples from it have a mean of 200 mg/kg, and six samples from the rest have a mean of 40 mg/kg. (The numbers are invented.) What is the mean of the field?

The tempting way is the mean of the nine samples: $(3 \cdot 200 + 6 \cdot 40)/9 = 93$ mg/kg. But the corner has a third of the samples and only a tenth of the ground. Give each part the weight of its ground:

$$ \qty{0.1}{} \cdot 200 + \qty{0.9}{} \cdot 40 = 56 \text{ mg/kg.} $$

The first number would be too high by two thirds. It is a sampling error that was made at the desk, after all nine bags had come home safely.
:::

There is a fourth way, and it is the oldest: an old hand goes to the place that looks bad and takes the sample there. This is a good plan for the question "Is there anything here at all?". For the question "How much is in the field?" it is useless, because the shift is built in.

### When the grid meets a stripe

A machine spreads fertilizer in stripes. In @fig:qst-stripe a stripe comes every 6 m. Somebody walks along the field and takes a spoon of soil every 6 m, too. The ten samples agree almost perfectly, and their mean is 90 mg/kg. The mean of the field is 50.

::: figure fig:qst-stripe {fig=a1-01-plan-against-stripe interactive=plan-against-stripe width=1}
Ten spoons along a field with stripes. In print, the step of the walk is 6 m in the upper row and 5 m in the lower one. In the web edition you choose the step and watch the mean. The numbers are invented.
:::

Try the step of 5 m, and the trap is gone. So is a trap that you never knew of, if you choose the first place by chance and take a step that fits nothing on the field. The nine o'clock bottle was the same trap, by the way. The stripe there was one day wide.

## From the bag to the spoon {#sec:qst-divide}

The bag of 5 kg is home. The analysis needs 50 g. You now have a small ship on the table, and all the troubles come back: the bag was carried, so it was shaken, and the fine part is at the bottom. A spoon from the top is wrong for the same reason as a scoop from the foot.

@fig:qst-quarter shows the old way that needs nothing but a shovel and a clean floor. One heaps up the material to a cone, always over the same point, so that it falls evenly to all sides. The cone is pressed flat to a cake, and the cake is cut into four quarters. Two quarters that lie opposite go away, and the other two are mixed and make the next cone [@wikipediaconing2026]. Each round halves the mass. The cone is sorted, like each poured heap. But it is sorted from the middle to the edge, and a quarter goes from the middle to the edge, too. So each quarter has its share of everything.

::: figure fig:qst-quarter {fig=a1-01-cone-and-quarter width=1}
A cone, a cake, four quarters. Large grains lie outside in every quarter, so every quarter has the same share of them.
:::

A mill does more. It makes many small grains from each large one, and after this a spoon holds millions of grains and not a hundred. Why that helps so much needs a little arithmetic, and it is the subject of the next section.

::: check chk:qst-which-plan
@fig:qst-check-plan shows three places and the question that somebody has about each.

1. Choose a plan for each: by chance, by a grid, by layers, or by a cup in the stream.
2. A lorry with gravel has stood at the end of a bumpy road. Why is the scoop from the top too coarse?
3. Someone takes 50 scoops from the top of that lorry and says: "Fifty is enough." Which part of the sampling error did this make small?
:::

::: figure fig:qst-check-plan {fig=a1-01-check-which-plan width=1}
For the check. A cargo on a belt, a field with one wet corner, a wall of 200 equal boxes in a store.
:::
