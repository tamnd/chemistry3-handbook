---
title: A map with two roads
---

An energy profile has one road. You walk from left to right, and there is nothing beside you. That is fine for a step in which one bond changes. But an elimination breaks *two* bonds, and nobody told the molecule in which order.

So put both on paper. One bond goes to the right, the other goes up. Now we have a map, and on a map one can choose a road.

## Four corners {#sec:tsx-four-corners}

A base takes a proton from one carbon atom, and a leaving group goes from the next. Two bonds break: the bond C-H and the bond C-X. Each of them can be whole or broken. That makes four corners.

::: figure fig:tsx-corners-of-elimination {fig=o3-06-corners-of-elimination width=1}
The four corners of an elimination. Below on the left is the start, with both bonds whole. Above on the right is the alkene, with both bonds broken. On the other two corners only one bond is broken.
:::

- *Only C-X is broken:* a cation, and the proton is still there. This is the corner above on the left.
- *Only C-H is broken:* an anion of carbon, and the leaving group is still there. This is the corner below on the right.

From the start to the alkene there are three kinds of road. You can go up first and then right, over the cation. That is E1. You can go right first and then up, over the carbanion. This road has a name that we need for the first time: *E1cB*. The E is for elimination, and cB is for conjugate base. (The base first takes the proton. What is left is the conjugate base of the substrate. It is one particle, and it loses the leaving group by itself. Hence the 1.) Or you can go through the middle, with both bonds half broken. That is E2.

::: definition def:tsx-more-o-ferrall-jencks (Map of More O'Ferrall and Jencks) {lean="none: a way to draw"}
A **More O'Ferrall-Jencks diagram** is a map for a reaction in which two bonds change. The two axes say how far each of the two changes has come, from 0 to 1. The height above each point is the energy. The start and the product stand on opposite corners. The two other corners are the species with only one change complete.
:::

R. A. More O'Ferrall drew such a map for eliminations in 1970 [@moreoferrall1970]. W. P. Jencks made it a tool for many kinds of reactions [@jencks1985].

## Read the hills {#sec:tsx-read-the-hills}

Now the third direction. Height is hard to draw on paper, so we do as the makers of hiking maps do. A line joins places of equal height.

::: figure fig:tsx-map-of-elimination {fig=o3-06-map-of-elimination width=0.95}
Heights over the map. The darker the ground, the higher it lies. The start and the alkene are low, and both other corners are high. Between them there is a pass, and the road goes over it. Model heights in kJ/mol, chosen so that the shape is easy to see.
:::

Read @fig:tsx-map-of-elimination like a hiker. From the start the ground rises in each direction. If you walk toward the alkene, you climb, reach the ring, and go down again. If you stand on the ring and step toward one of the two other corners, you climb again. So the ring is a pass, with the double face of @sec:tsx-one-direction. It is a peak along the road, and a valley across it.

The place of the pass tells you how far each bond has come. Here both are 48 percent broken, and that is an E2 step with a well balanced pass. But a molecule need not be so fair.

::: figure fig:tsx-road-in-the-middle {fig=o3-06-road-in-the-middle width=1}
Three passes of E2 on three maps. Only the heights of the corners have changed. Left: C-X is ahead, and the pass looks a little like the cation. Middle: both keep step. Right: C-H is ahead, and the pass looks a little like the carbanion. Model heights.
:::

So "E2" is not one pass but a whole family. They reach from nearly E1 to nearly E1cB, and the rate law cannot tell them apart. It counts the atoms on the pass, and they are the same in all of them.

## Two roads along the edge {#sec:tsx-two-edges}

What if one corner gets so low that it is a valley? Then the road goes there, and the step falls apart into two.

::: figure fig:tsx-road-e1 {fig=o3-06-road-e1 width=0.9}
E1 on the map. The cation is stable enough, for example a tertiary one in a polar solvent. The road goes up along the left edge, rests in a valley, and turns right. There are two passes. Model heights.
:::

::: figure fig:tsx-road-e1cb {fig=o3-06-road-e1cb width=0.9}
E1cB on the map. The carbanion is stable enough, for example beside a C=O group, and the leaving group is a poor one. The road goes right first, and then up. Model heights.
:::

You know the first road from Volume O1 (@def:eli-e1). The second one is common when a C=O group stands beside the C-H bond, for this group helps to carry the charge. The carbanion is then an enolate. In Volume O2 an aldol lost water in base, first H and then hydroxide (@fig:ald-water-leaves). That is this road.

> **A map is not a film.** The road shows which arrangements the molecule goes through and how high they lie. It does not say when it is where. Both axes are *how far*, and neither of them is time.

## Move the pass {#sec:tsx-move-the-pass}

Here comes the use of it all. You change a group in the molecule. One corner of the map goes up or down, and the ground tilts. Where does the pass go?

::: figure fig:tsx-move-the-pass {fig=o3-06-move-the-pass interactive=move-the-pass width=0.95}
**Slide the two corners.** A better leaving group lowers the upper edge of the map, and a stronger base lowers the right edge. First guess where the ring will go. Then slide.
:::

You may have found something odd. Make the leaving group better, step by step. The bond C-X is the one that you helped. But on the map it is hardly ahead of its old place, while the bond C-H is much *less* broken than before. Why does the other bond answer?

The upper edge has two corners, and both of them went down. The alkene is lower now, and this pulls the pass *back* toward the start. The cation is lower too, and this pulls the pass *toward* the cation. Back is to the left and down. Toward the cation is to the left and up. The two pulls agree about "left". About "up" they quarrel.

In numbers from the model, for an upper edge that is 60 kJ/mol lower:

| | C-H broken | C-X broken | height, kJ/mol |
| --- | --- | --- | --- |
| before | 0.48 | 0.48 | 110 |
| after | 0.23 | 0.60 | 78 |

So a better leaving group gives an E2 pass with less carbanion in it and a bond C-H that is broken less. This is a statement that an experiment can test. Chapter 3 shows how: a heavy hydrogen atom in this bond feels how far the bond has come.

::: figure fig:tsx-check-place-on-the-map {fig=o3-06-check-place-on-the-map width=0.85}
For the questions. Three passes, P, Q and S, on one map without heights.
:::

::: check chk:tsx-place-on-the-map
1. For each of the three passes in @fig:tsx-check-place-on-the-map say which bond is ahead. Which one is nearest to E1, and which one to E1cB?
2. A stronger base lowers the right edge of the map. Without the slider: which bond is *less* broken at the new pass?
3. The rate law of an elimination is $v = k[\text{base}][\text{substrate}]$. Which of the three roads does this rule out, and which not?
:::
