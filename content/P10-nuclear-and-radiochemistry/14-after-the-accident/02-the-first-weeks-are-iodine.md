---
title: The first weeks are iodine
---

So far we have looked at what is left after decades. Now go back to the first day. On that day caesium is not the main thing. For the accident of 1986 the committee of the United Nations gives about 1760 PBq of iodine-131, and that is twenty times the caesium-137 [@unscear2020annexb].

A newspaper calls all of this "the radioactivity". A chemist sees a mixture. *Each element in it goes its own way, and each nuclide has its own time.*

::: figure fig:fal-three-roads {fig=p10-14-three-elements-three-roads width=1 interactive=three-elements-three-roads}
One rain, three roads. Iodine goes by grass and milk to the thyroid. Caesium goes with potassium into the flesh, and much of it stays in the clay. Strontium goes with calcium to the bone. A drawing, not a map.
:::

## The short road {#sec:fal-short-road}

Iodine stands in group 17, below chlorine and bromine. The body needs a little of it, and only one organ collects it: the thyroid, a small gland at the throat. It builds the iodine into its hormone. It cannot tell iodine-131 from ordinary iodine-127, because isotopes of an element have the same chemistry. Medicine makes use of this, and after an accident the same thing does harm.

How does the iodine come from a cloud into a gland? By a road that is as short as it is harmless on any other day.

::: figure fig:fal-grass {fig=p10-14-grass-cow-milk width=1}
The short road of iodine-131 in a summer. A cow grazes over a wide piece of grass each day. What lies on many square metres comes together in a few litres of milk.
:::

The cow is the surprise in it. A person who stands in a meadow touches a square metre. A cow mows a wide piece of it each day, and part of the iodine goes into the milk. So the road does two things at once. It *collects* from a large area, and it is *fast*. Milk is in the shop after a day or two, while iodine-131 still has nearly all its atoms.

## Eight days, eighty days {#sec:fal-eighty-days}

::: example ex:fal-eighty-days (A thousandth)
*Given.* Iodine-131 has a half-life of 8.03 days. *After how many days is a thousandth of it left?*

*Plan.* Halve until a thousandth is reached. Ten halvings give $1/2^{10} = 1/1024$.

*Compute.* $10 \times 8.03 = 80$ days. With logarithms it is $8.03 \times \log_2 1000 = 8.03 \times 9.97 = 80.0$ days.

*Compare.* In the same 80 days caesium-137 loses 0.5 percent.

*Look back.* Three numbers are enough to remember: 8 days for a half, 27 days for a tenth, 80 days for a thousandth.
:::

::: figure fig:fal-first-weeks {fig=p10-14-first-weeks width=1}
The share of iodine-131 that is left, day by day. Marked are 8 days, 27 days and 80 days. Model from the half-life only; what rain and growth do to the grass is not in it.
:::

There is a day on which the caesium takes over. At the start iodine-131 had $1760/85 = 20.7$ times the activity of caesium-137. To lose this lead it needs $\log_2 20.7 = 4.4$ half-lives, and that is 35 days. This holds for the sum of all that was set free. In a single village the mixture was a different one, since iodine and caesium do not travel in the same way.

## Which days weigh most {#sec:fal-which-days}

Now count what the milk brings, not what is on the grass. Take the simplest model: each day a herd eats the same amount of grass, and the iodine on the grass decays and does nothing else. On which days does the milk carry the most?

::: derivation der:fal-first-days (The share of the first days) {lean="none: a sum of halvings"}
The milk of a day carries an amount that is proportional to what is left on that day. So the sum up to day $t$ is the area under the curve of decay from 0 to $t$. The area under the whole curve belongs to all atoms. The atoms that have decayed by day $t$ are the share $1 - 2^{-t/t_{1/2}}$, and the area grows in the same way:
$$ \text{share up to day } t = 1 - 2^{-t/t_{1/2}} $$ {#eq:fal-first-days}
:::

After 8 days a half of all that the milk will ever carry has been carried. After 16 days it is three quarters, and after 27 days nine tenths. *The first week weighs as much as all the weeks after it.*

::: figure fig:fal-milk {fig=p10-14-what-the-milk-carries width=1}
What the milk has carried so far, as a share of all it would ever carry. The steps mark one, two and three half-lives. Model with decay only, from @eq:fal-first-days. On a real meadow rain and new grass make the first days weigh still more.
:::

## Where it was stopped, and where it was not {#sec:fal-stopped-or-not}

The curve explains a piece of history. After an accident the milk of the first weeks is a matter for the authorities, and it has to be fast. The two large accidents differ in just this.

In 1986 it was the end of April. Cows were on the grass in many regions. The people around the plant, above all in the villages, were not told in time, and the milk was drunk [@unscear2020annexb]. The committee writes that milk and leafy vegetables were the road by which the iodine reached the thyroid, and that the glands of children were hit hardest [@unscearchernobyl2026].

In 2011 it was March, and in Japan the grass had hardly begun to grow. Most cattle stood in barns and ate stored feed. The authorities measured food and held back what was above their limit [@unscear2020annexb].

So the difference had two parts, a season and an announcement. The first was luck. The second was a decision, and it needed people who measured, people who spoke and people who believed them.

What came of the iodine for the children of 1986 is in @sec:fal-thyroid. Here is one more thing about time: a dose from iodine-131 is received in weeks, but the illness that can follow needs years. *The cause has long decayed when the effect is counted.*

::: figure fig:fal-check-who {fig=p10-14-check-who-is-who width=1}
The shares of three nuclides that are left after a month, a year and ten years. The names are missing.
:::

::: check chk:fal-who-is-who
In @fig:fal-check-who the three rows belong to iodine-131, caesium-134 and caesium-137.

1. Which row belongs to which nuclide?
2. A sample of grass was taken a year after a rain and never measured. Can a laboratory still find the iodine-131 in it?
3. Someone says: "They found only caesium in the soil, so there was no iodine." What is wrong with this?
:::
