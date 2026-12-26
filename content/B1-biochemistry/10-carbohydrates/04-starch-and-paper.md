---
title: Starch and paper
---

Two rings with an α link or a β link differ by a little. Now do the same step a thousand times, always in the same direction. Small differences add up when they all go the same way, and the two chains no longer look like relatives.

## Long chains {#sec:swe-long-chains}

::: definition def:swe-polysaccharide (Polysaccharide) {lean="none: a definition, with nothing to prove"}
A **polysaccharide** is a long chain of linked monosaccharides, with or without branches. It has more than about ten units, and often thousands. Its name says which unit it has and which links.
:::

::: example ex:swe-chain-mass (The mass of a chain)
**What does a chain of 1000 glucose units weigh?** *Glucose has 180.16 g/mol and water 18.02 g/mol.*

*Count the water.* For each link one molecule of water has left. A chain of 1000 units without branches has 999 links. So the molar mass is
$$ 1000 \times \qty{180.156}{} - 999 \times \qty{18.015}{} = 162\,159 \text{ g/mol,} $$
or about 162,200 g/mol.

*A shorter way.* One unit in the chain has $180.156 - 18.015 = 162.141$ g/mol. For $n$ units take $n \times 162.141$ and add one water, 18.0, for the two ends. For a long chain the last step makes no difference.

*Check.* The short formula for $n = 2$ gives $324.28 + 18.02 = 342.30$ g/mol. This is maltose, $\ce{C12H22O11}$.
:::

How long are real chains? In cellulose from wood there are 300 to 1700 units, and in cotton 800 to 10,000 [@wikipediacellulose2026]. In the straight part of starch there are 300 to 3000 [@wikipediaamylose2026]. No chain has one fixed length, as a protein has. A cell makes them long, and it does not count.

## One link up, one link down {#sec:swe-up-down}

Look at what a link does to the *next* ring. Take one ring in your hand, with its flat edge towards you. The bond from carbon 4 leaves it flat, on the left side. If the bond from carbon 1 is flat too, it leaves at the right side in nearly the same direction. Then the next ring sits in line with the first one. If the bond from carbon 1 is upright, it leaves downward. Then the next ring sits below and at an angle.

::: figure fig:swe-up-down {fig=b1-10-up-link-down-link width=1}
The same rings with two links. Above, the β link: the chain goes straight on, and every second ring is turned over. Below, the α link: the second ring is set at an angle to the first. The arrows show the direction from one link oxygen to the next.
:::

An angle that comes back at each step makes a circle, or a coil if it also climbs. You know this from a spiral staircase, where each step is turned by the same small amount. In the coil that starch makes around iodine, six units go round once, and one turn climbs by about 8 Å [@pesek2024]. (In this section we measure atoms, so we count in ångström. 1 nm is 10 Å.) In cellulose two units take 10.38 Å [@mazumder2023]. Divide, and you have the length of the chain for each unit:

| Chain | Turn for each unit | Length for each unit | 1000 units |
| ------------------ | -------------- | -------------- | -------------- |
| coil of starch (α-1,4) | 60° | 8/6 = 1.3 Å | 133 nm |
| band of cellulose (β-1,4) | 180° | 10.38/2 = 5.19 Å | 519 nm |

The same number of units makes a band four times as long as the coil. The coil has its length wound up.

::: figure fig:swe-coil-band {fig=b1-10-coil-and-band interactive=coil-and-band width=1}
Eight glucose units with α links, and eight with β links, at one scale. On the left you look at the coil from the side and from the end. On the right is the band. We computed the places of the atoms for this page from the measured height of a turn and the measured length of a unit, with the bond lengths of the single ring.
:::

## Why paper does not dissolve {#sec:swe-bands}

A unit in either chain has three OH groups left, at carbon 2, 3 and 6. So both chains have the same number of hands for hydrogen bonds. The difference is who takes them.

::: figure fig:swe-bands {fig=b1-10-bands-side-by-side width=1}
Two bands of cellulose side by side. Dotted lines are hydrogen bonds. Some lie inside one band, from ring to ring, and keep it stiff. Others go from band to band. Every OH group in the sheet has a partner, and none is left for water.
:::

*The bands* lie flat, one beside the other, as in @fig:swe-bands. The groups of one band stand exactly where the groups of the next one can reach them. So the OH groups are busy with each other. Water comes to the outside of such a bundle and finds no free hands inside. Pull a single link of this net, and all the others hold. In water cellulose keeps its order up to 320 °C, and that needs a pressure of 25 MPa so that the water stays liquid [@wikipediacellulose2026].

Bands in a bundle, bundles in a fibre, fibres in a wall: this is how a tree stands. Wood is 40 to 50 percent cellulose [@wikipediawood2026]. A band cannot be made longer by pulling, for it is already straight. This is the reason why a thread of cotton hardly gives when you pull it.

*The coils* cannot do this. A coil is round and hollow, and two round things touch along a line and not along a face. In a grain of starch the chains do have some order. Many of them lie in pairs, twisted around each other. But they have gaps, and most of the chains are branched, which makes order harder. When a grain of starch is warmed in water, the water gets between the chains and holds the OH groups. The grain swells and gets soft. For some kinds this begins at 55 °C and for others at 85 °C [@wikipediagelatinization2026]. Every thick sauce is made of this.

So *insoluble* does not mean that a molecule does not like water. It is a competition for the same hands. Cellulose is full of OH groups, and a drop of water spreads on paper at once. It wets the bundles, but it cannot part them.

## A row of iodine in a tunnel {#sec:swe-iodine}

The coil has one more property that the band cannot have. It is hollow. Its OH groups sit on the outer side and at the rims, and the inner wall is made of C-H groups and of the oxygen atoms of the links. The tunnel is about 5 Å wide [@pesek2024]. This is the width of an iodine atom with its electron cloud.

::: figure fig:swe-iodine {fig=b1-10-iodine-in-the-coil width=1}
Iodine atoms in the coil, cut open along its length. The atoms stand about 3.1 Å apart, so there are between two and three for each turn. A row of about 14 atoms needs five to six turns. The coil and the distances are to scale. What the row is made of, in detail, is still open.
:::

Brown iodine tincture has iodine molecules, $\ce{I2}$, and iodide ions, $\ce{I-}$, and together they make longer ions. In the tunnel they stand in a row, and the electrons can move along the row. Such a long row takes up orange and red light, near 600 to 620 nm [@pesek2024]. What is left for the eye is blue. How the iodine atoms share their electrons in this row is not settled, after two hundred years of blue starch [@wikipediastarchtest2026].

The colour is a ruler, too. A row needs a tunnel of enough length:

| Units in the coil | Colour with iodine |
| ------------------ | ------------------ |
| fewer than 10 | no new colour |
| 10 to 25 | orange |
| 25 to 40 | red |
| 40 to 130 | blue |

These borders come from chains of known length [@pesek2024]. So a drop of iodine says more than "starch or no starch". Straight starch goes blue. The branched kind has short coils and goes reddish violet [@pesek2024]. And cellulose, with its flat band, has no tunnel at all.

## Why an enzyme stops {#sec:swe-enzyme}

Now to the leaf of paper on your plate. Our saliva has an enzyme, amylase, that cuts the α-1,4 link of starch. We have no enzyme for the β-1,4 link of cellulose. Is the β link stronger? Nothing in this chapter says so. Both are the same kind of acetal, and in water the balance is on the side of the cut pieces for both.

The reason is place. Remember lysozyme from Chapter 7: two acid groups of the enzyme must stand at the link, one on each side, and water must reach carbon 1. In amylase the pocket is a groove with a bend in it, and a piece of the coil fits there. Its α links then lie in front of the cutting groups. A flat band does not fit the bend. Even if a piece of it lay there, its links would point elsewhere.

::: figure fig:swe-enzyme {fig=b1-10-why-the-enzyme-stops width=1}
One groove, two chains. On the left a bent piece with α links lies in the groove, and a link stands at the two cutting groups. On the right a straight piece with β links touches the rim, and no link comes near. A drawing of the idea, not of a real enzyme.
:::

There are enzymes for the β link too, the *cellulases*. Their groove is straight. Most of them belong to microbes and fungi, and some live in the stomach of a cow or in a termite [@wikipediacellulase2026]. A heap of leaves in the garden is glucose, and most animals walk past it hungry.

::: check chk:swe-which-material
@fig:swe-which-material has four cards. Each one says which links a material has.

1. Which card belongs to cotton, which one to straight starch, which one to branched starch and which one to the glycogen of the next section?
2. Which cards go blue with iodine, and which one does not change it?
3. The enzyme for α-1,4 links gets all four. On which card does it do nothing?
4. "Cotton is made of another sugar than starch." Correct this sentence.
:::

::: figure fig:swe-which-material {fig=b1-10-check-which-material width=1}
For @chk:swe-which-material. Four materials, and the links that hold their glucose units.
:::
