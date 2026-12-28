---
title: How much skin?
---

One yolk weighs about 17 g. It is a small yellow ball against a full cup of oil. Can it have a skin for every drop? Guess first: is there far too little, about enough, or far too much?

To find out, you need the area of all the drops together.

## Cut it in half, and again {#sec:yol-cut}

::: figure fig:yol-halve {fig=e3-10-halve-the-drop width=1}
One drop, and the same oil in eight drops of half the width. Each small drop has a quarter of the surface, and there are eight of them. So the surface has doubled. The oil has stayed the same.
:::

@fig:yol-halve shows the rule. Make all drops half as wide, and there are eight times as many, each with a quarter of the surface. $8 \times 1/4 = 2$. *Half the width, twice the area.* It goes on like this with each cut.

One can write it at once for any size. A ball with the radius $r$ has the volume $\frac{4}{3}\pi r^3$ and the surface $4\pi r^2$. Its surface for each piece of volume is

$$ \frac{4\pi r^2}{\tfrac{4}{3}\pi r^3} = \frac{3}{r} . $$

The number of drops has dropped out. If all drops are alike, the whole oil has the same quotient as one drop.

::: law law:yol-area (The area of all drops) {lean="none: a short computation with the volume and the surface of a ball"}
A volume $V$ of oil in equal drops with the radius $r$ has the area
$$ A = \frac{3V}{r} . $$ {#eq:yol-area}
With the diameter $d = 2r$ this is $A = 6V/d$.
:::

If the drops are not alike, one takes a mean that gives a large drop its proper weight. That is the reason why papers on emulsions print a mean with two small numbers, such as $D_{3,2}$. It is the diameter of the equal drops that would have the same volume and the same area.

::: example ex:yol-area (A floor of oil)
100 mL of oil are cut into drops of 10, 3 or 1 µm diameter. How large is the area? How much emulsifier covers it?

*A guess first.* As large as a table, a room, or a sports hall?

*The area.* 100 mL are $1.0\times10^{-4}$ m³. For $d = 3$ µm
$$ A = \frac{6V}{d} = \frac{6\times1.0\times10^{-4}\ \text{m}^3}{3\times10^{-6}\ \text{m}} = 200\ \text{m}^2 . $$

*The skin.* Take a skin that is 2 nm thick, made from something with about 1 g/mL. One square metre of it has $1\ \text{m}^2 \times 2\times10^{-9}\ \text{m} = 2\times10^{-9}$ m³, which is 0.002 mL and weighs 2 mg. So 200 m² need 0.4 g.

| Diameter | Area of 100 mL of oil | Skin at 2 mg/m² |
| --- | --- | --- |
| 10 µm | 60 m² | 0.12 g |
| 3 µm | 200 m² | 0.4 g |
| 1 µm | 600 m² | 1.2 g |

*What this means.* The oil of a small cup has the area of a flat, and a pinch of something covers it. The one big ball that 100 mL would make has 0.010 m², a sheet of paper cut to a sixth. So the whisk made the border 20,000 times larger.

*How good are the 2 mg?* They are our round number for one layer. In one cream that was measured there was less protein, 0.3 to 0.8 mg on each square metre before it was whipped [@zeng2022]. So take the grams to a factor of two or three.
:::

::: figure fig:yol-area-size {fig=e3-10-area-against-size width=1}
The area of 100 mL of oil against the diameter of the drops, computed with @eq:yol-area. Both scales go in steps of ten, so the line is straight: ten times smaller, ten times the area.
:::

::: example ex:yol-count (How many drops?)
How many drops of 3 µm are there in 100 mL?

One drop has the volume $\pi d^3/6 = \pi (3\times10^{-6}\ \text{m})^3/6 = 1.4\times10^{-17}$ m³. So there are
$$ \frac{1.0\times10^{-4}}{1.4\times10^{-17}} = 7\times10^{12} $$
of them. This is about nine hundred drops for each person on earth, in half a glass of oil.
:::

## Is there enough in a yolk? {#sec:yol-enough}

Now the cup. 200 mL in drops of 3 µm have 400 m² and need 0.8 g of skin. A yolk of 17 g has about 2.7 g of protein and 1.5 g of lecithin, 4.2 g together [@wikipediaeggyolk2026]. That is *five times* what is needed.

So the guess "far too little" is wrong. One yolk could cover a cup of oil even in drops of 0.6 µm. A whisk does not make drops that small. The skin is not what ends the story.

Then what does? Look at the other side of the skin: at the water. The yolk brings 8 or 9 g of it, and some spoons of vinegar bring a little more. All the drops must fit into this small amount of water. That becomes the real limit, and @sec:yol-more-oil is about it.

One can see the same in a test. In an emulsion with 70 percent of oil, 1 percent of a protein from milk was enough to cover all drops. More of it did not make the drops smaller [@pei2023]. The extra protein stayed in the water with nothing to do.

## What if it is too little? {#sec:yol-too-little}

::: figure fig:yol-enough {fig=e3-10-enough-skin-or-not width=1}
Left: enough emulsifier, and each of the 27 drops has a whole skin. Middle: the same drops with a third of it. Where two bare places meet, the oil runs together. Right: the same oil in one ball, three times as wide. It has a third of the surface, so the skin that is there is enough.
:::

With too little emulsifier the drops have bare places. Two bare places that meet are oil against oil, and the drops join. A joined pair has less area than two drops. So the same skin covers more of it. The joining goes on until what is left is covered, and then it stops (@fig:yol-enough). So an emulsion with too little skin is not no emulsion. It is a coarse one.

This gives you a second use of @eq:yol-area. Turn it round, and it tells you the finest drops that a given amount of skin allows:

$$ d_\text{min} = \frac{6V}{A} = \frac{6V\,\Gamma}{m} , $$ {#eq:yol-finest}

with $m$ for the mass of the emulsifier and $\Gamma$ for the mass on each square metre, for which we took 2 mg/m².

::: check chk:yol-skin
1. You make the drops of an emulsion three times smaller. What happens to the area, and what to the number of drops?
2. 100 mL of oil get only 0.1 g of emulsifier with $\Gamma = 2$ mg/m². What are the finest drops that can stay?
3. A friend says: "The emulsion is coarse, so I must whisk longer." When is that right, and when does it not help?
:::

**Look back.** The area of all drops is $3V/r$. For a cup of oil it is as large as a big garden, and one yolk has several times the skin that this area needs. So the drops are covered. Do they stay where they are?
