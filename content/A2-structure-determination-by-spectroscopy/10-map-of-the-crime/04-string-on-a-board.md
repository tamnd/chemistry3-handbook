---
title: String on a Board
---

## Count the joints first {#sec:crs-count-joints}

Back to the board. Four cards hang on it, and each has free ends. Before you take the first thread, count.

::: figure fig:crs-four-cards {fig=a2-10-four-cards width=1 interactive=string-board}
The four cards of linalool with their free ends. A ring at the edge is a place for a joint. On the screen you put in thread after thread, and a joint that is wrong stays without one.
:::

::: example ex:crs-count-joints (Six ends)
How many joints does linalool need, and is there a ring?

The cards have $1 + 2 + 1 + 2 = 6$ free ends. A joint uses two ends, so there are three joints. Four cards with three joints make one chain, and a chain is not closed. Now ask the formula: $D = 2$, and the two double bonds are already on the cards. So no ring is left to be found. The two counts agree.

If they did not, you would stop here. A card would be wrong, or a card would be missing.
:::

Three joints are not much. But six ends can be paired in 15 ways, as @exr:crs-pair-the-ends shows, and the list of suspects is what a detective wants to see first. Many of the 15 are no whole molecule. They fall into two, for example when the two ends of $\ce{CH2-CH2}$ hold each other. The mass spectrum excludes them: the ion of the whole molecule has 154 u, and none of the two parts has. What stays are 8 ways, and they give only two different molecules.

::: figure fig:crs-other-ways {fig=a2-10-other-ways-to-join width=1}
What the four cards can give. The first molecule is linalool. The second has the same cards in another order, and it is 2,4-dimethylocta-2,7-dien-4-ol. In the third row the ends are paired so that two molecules come out. The dashed arrow is the thread that the second molecule cannot explain.
:::

So the question is small and sharp: which card stands beside the C-OH, and on which side?

## Three joints, one after the other {#sec:crs-three-joints}

We write a line for each joint, and into the line go the threads. A thread is a spot that this joint explains. One thread is a hint. Two threads that come from different protons are good. If you find none, say so.

*Joint 1: $\ce{CH2=CH}$ to the C-OH.* In HMBC b and d, the two hydrogen atoms of the $\ce{CH2=}$, both see E, over three bonds. The proton a sees E over two. From the other side i sees A. Four threads, from four different protons, and three of them have more than 500 times the height of the noise.

*Joint 2: the C-OH to $\ce{CH2-CH2}$.* The proton signal i sees F, over three bonds. The $\ce{CH2}$ protons h see E over two bonds and G over three. So it is the carbon atom F that touches E, and not I.

*Joint 3: $\ce{CH2-CH2}$ to $\ce{CH=C(CH3)2}$.* This one was found in COSY: c with e. In HMBC c sees I, and e sees both C and B.

| Joint | COSY | HMBC |
| --- | --- | --- |
| A to E | none, there is a wall | a, b, d to E; i and h to A |
| E to F | none, there is a wall | i to F; h to E and G; e to E |
| I to C | c with e | c to I; e to C and B; h to C |

::: figure fig:crs-solved {fig=a2-10-linalool-solved width=1}
Linalool with its threads. The letters of the carbon lines stand at the atoms. Blue: COSY. Dashed: HMBC, from the hydrogen atoms at the start of the arrow to the carbon atom at its tip.
:::

Now take the second suspect of @fig:crs-other-ways seriously, as a lawyer would. In that molecule the $\ce{CH2-CH2}$ stands between the $\ce{CH2=CH}$ and the C-OH. The $\ce{CH3}$ protons i would then be five bonds away from A. But the spot i with A has a height of 5308, as tall as its two brothers. A spot over five bonds with this height is excluded. And there is a second clue from another witness: the hydrogen atom a would have a $\ce{CH2}$ as neighbour. Its comb would have more teeth, and COSY would show a third spot. It has the four teeth of two partners. The suspect is struck out, and by two clues that do not depend on each other.

One molecule of our list is left. Note what this sentence says, and what it does not say. It speaks of *our list*. The list came from four cards, and the cards came from thinking. If one card had been cut wrongly, all the threads would hold a wrong picture together.

## Check the end against the beginning {#sec:crs-check-the-end}

David Cartrette and George Bodner gave spectra to 15 people who had studied chemistry for years, and watched how they worked out the structure. What did those with more success do? They drew pieces of the molecule, they took more out of the spectra, and at the end they held the finished structure against the spectra again [@cartrette2010]. We know the study from its summary.

So do it. Go through the lists once more, now from the structure to the lines, and not from the lines to the structure.

- *The formula.* Ten C, eighteen H, one O. $D = 2$, two double bonds. Good.
- *The carbon list.* Ten different places, ten lines. Two of them carry no hydrogen, B and E. Good.
- *The proton list.* Nine signals with 1, 1, 1, 1, 2, 3, 3, 2 and 3 hydrogen atoms make 17. The eighteenth is the OH, which the list does not have.
- *The maps.* Is there a tall spot that the structure does not explain? We found none. Is there a weak one? Yes: f and g see F with heights of 172 and 120, and that is five bonds away. We cannot explain it, and it goes into the report.
- *The hand.* C-OH has four different neighbours, so there are two mirror images. No map in this chapter can tell which one lies in the tube.

The two mirror images of linalool have different scents, and lavender has mostly one of them [@wikipedialinalool2026]. Chapter 12 looks at the clues for shape.
