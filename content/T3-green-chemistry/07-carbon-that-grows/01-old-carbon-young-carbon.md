---
title: Old Carbon, Young Carbon
---

Hold a plastic bag in one hand and a stalk of grass in the other. Both are full of carbon. The carbon of the grass was in the air in spring. The carbon of the bag was in the air once too. But this is so long ago that no human being had been born.

## Two circles {#sec:cgr-two-circles}

::: figure fig:cgr-three-views {fig=t3-07-three-views-young-carbon width=1}
One thing, three views. What one sees is a plant and a bottle. In the chain one carbon atom in a million million is carbon-14, so it is drawn far too often here. The number is what a laboratory writes down.
:::

A plant takes carbon dioxide from the air and builds sugar from it. The sugar becomes a leaf, a stalk or a grain. The leaf falls and rots, or somebody eats it. Then the carbon goes back to the air. A leaf does this round in a year, and an old tree in a hundred years or more. This is the *fast circle*.

A small part drops out. It sinks into mud, and more mud covers it. In the course of millions of years it turns to coal, oil or gas. It would come back to the air one day, when the rock is lifted and worn away. This is the *slow circle*. We have opened a short cut in it, with drills and mines.

::: figure fig:cgr-two-circles {fig=t3-07-two-circles-of-carbon width=1}
The two circles of carbon with their times. Both begin and end in the air. The dashed arrow is the short cut that people have opened.
:::

Chemistry can begin at both circles. If it begins at the slow one, it takes *fossil* carbon. If it begins at the fast one, its raw material has a name.

::: definition def:cgr-biomass-feedstock (Biomass feedstock) {lean="none: a definition, with nothing to prove"}
A **biomass feedstock** is a raw material of chemistry that has grown a short time ago: a plant, a part of a plant, or what is left of plants and animals after another use. "A short time" means years up to a few lifetimes of trees, and not millions of years.
:::

Sugar from cane, starch from maize, oil from seeds, straw, sawdust and used frying oil are examples. The definition does not say that such a material is better. It says where the carbon was before.

::: figure fig:cgr-look-here {fig=t3-07-look-here-first width=1}
Three arrows on one bottle. Most quarrels about "bio" come from one person who speaks about the first arrow and another one who speaks about the third.
:::

## A clock in the carbon {#sec:cgr-clock}

How can a laboratory tell the two bottles apart, if the molecules are the same? The atoms are *not* all the same. In the air about one carbon atom in a million million is carbon-14. It is made high up in the air all the time, and it decays with a half-life of 5700 years (@sec:dec-carbon). While a plant lives, it takes in new carbon each day, and its share stays that of the air. When it is cut, the supply stops, and the clock starts [@oxfordradiocarbon].

For cane that was cut last year the clock has hardly moved. For oil it ran out long ago.

::: figure fig:cgr-count-young {fig=t3-07-count-the-young-ones width=1}
The share of carbon-14 that is left, against the age. A bottle from cane stands at the far left and coal far beyond the right end. Between them no raw material of a plastic can be found.
:::

This is what makes the test so good. There is young carbon with a share of 1, and there is old carbon with a share of 0. Nearly nothing lies between. So a value in the middle does not mean "middle-aged". It means a *mixture*. Let $f$ be the share of the carbon atoms that are young. Then the counter shows
$$ \frac{\text{carbon-14 in the sample}}{\text{carbon-14 in the air of its year}} = f \times 1 + (1 - f) \times 0 = f. $$ {#eq:cgr-young-share}
This number is what a report calls the *bio-based carbon*. A common rule for it is the standard D6866 of a body in the United States. It counts the carbon-14 to certify how much of a product comes from living things [@wikipediabioplastic2026].

"In the air of its year" is not there for nothing. When bombs were tested in the open air, the carbon-14 of the air nearly doubled [@graven2020]. So wood that grew in 1965 shows more than 1. A laboratory has to correct for this, and an old board in a sample can spoil the number by a little.

## The same chain {#sec:cgr-same-chain}

::: figure fig:cgr-same-chain {fig=t3-07-same-chain width=1}
A piece of polyethylene from oil and one from cane. Every bond is the same. A bottle does not know where its carbon grew up.
:::

Look at the two chains. The strength, the melting point and the way it lets light through depend on the chain, and not on its past. So does the time that the thing survives in a ditch. This is good news for a maker: the machines need no change. It is bad news for a buyer who hopes that the plant bottle will rot like a plant.

::: example ex:cgr-a-fifth-of-the-carbon (Two true numbers for one bottle)
PET is made from two parts, a glycol with two carbon atoms and an acid with eight. In 2009 a bottle came to the market in which the glycol came from plants, and the acid still from oil [@siracusa2020]. How much of such a bottle is from plants?

A guess first: two parts, so one half?

*By carbon.* The unit of PET is C₁₀H₈O₄. Two of the ten carbon atoms are young.
$$ f = \frac{2}{10} = \qty{0.20}{}. $$

*By mass.* The part that comes from the glycol is C₂H₄O₂ with 60.05 g in 192.2 g.
$$ \frac{\qty{60.05}{}}{\qty{192.2}{}} = \qty{0.31}{}. $$

*Look back.* The young part has two atoms of oxygen, and they are heavy. So its share of the mass is larger than its share of the carbon. The counter only sees carbon, and it says 20. The label of the bottle said 30. Nobody lied. But a number "from plants" without the word *carbon* or *mass* beside it is only half a number.
:::

::: example ex:cgr-false-age (The bottle from the Ice Age)
A museum sends a crumb of this bottle to a laboratory for old bones and forgets to say what it is. The clerk reads a share of 0.20 and computes an age. What will the report say?

From $f = (1/2)^{t/5700}$ comes
<!-- chb:allow U003 years are words here -->
$$ t = -\frac{5700 \text{ years}}{\ln 2} \ln \qty{0.20}{} = \qty{13200}{} \text{ years}. $$

*Look back.* The bottle is one week old. The sum is right and its first step is wrong: the clerk took a mixture for an old thing. Laboratories print such ages with an older value of the mean life, 8033 years [@wikipediaradiocarbon2026]. Then the report says about 12,900 years. Both numbers are nonsense for the same reason. A count of atoms is a fact. An age, or a share, is a *reading* of the fact, and it needs a story.
:::

::: figure fig:cgr-which-bottle {fig=t3-07-check-which-bottle width=1}
Three bottles and what the counter shows for each. The names have been covered.
:::

::: check chk:cgr-which-bottle
1. In @fig:cgr-which-bottle one bottle is polyethylene from cane, one is polyethylene from oil, and one is PET with a glycol from plants. Which is which?
2. A fourth bottle shows 0.50. Its maker says: "It is polyethylene that was half made from cane." Can the counter confirm this? Can it say anything about how much land was needed?
3. Old bottles from oil are melted and made into new ones. What will the counter show for a bottle that is "100 percent recycled"?
:::
