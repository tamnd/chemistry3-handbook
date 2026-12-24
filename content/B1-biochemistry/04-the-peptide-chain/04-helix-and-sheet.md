---
title: Helix and sheet
---

A chain folds up, and its middle goes out of the water. For the oily side chains this is good, as you know from Chapter 2. For the backbone it is a problem.

## Two that miss a partner {#sec:pep-hungry}

Each link has an N-H and a C=O. In water both have a partner: the H points to the oxygen of a molecule of water, and the O takes a hydrogen from another one. When the link goes to the inside of a protein, it loses these partners. A hydrogen bond is worth 6 to 30 kJ/mol, and each link would lose two of them. A chain of a hundred links that hides them all and gets nothing back would never fold.

There is one way out. *The N-H of one link can meet the C=O of another link of the same chain.* Then nothing is lost. But this must work for each link inside, and not for one by good luck. How do you give the same partner to all of them? You repeat. If the chain does the same thing at each residue, then what fits once fits everywhere.

So take the same pair of φ and ψ at each corner. What shape do you get? A step up a stair, the same turn at each step: that is a winding stair. *A chain with the same pair of angles at each residue is always a screw.* Some screws are tight and some are stretched almost flat. Two of them bring N-H and C=O together, and they lie in the open windows of the map.

## The helix {#sec:pep-helix}

Set all pairs near $-60°$ and $-45°$, and the chain winds up like the cord of an old telephone (@fig:pep-helix-atoms).

::: figure fig:pep-helix-atoms {fig=b1-04-helix-from-atoms interactive=b1-04-helix-from-atoms width=0.9}
The helix of ubiquitin, residues 23 to 34, from 1UBQ. *First:* all atoms of the backbone with the hydrogen bonds. *Then:* the same helix as a ribbon. A ribbon is a drawing of the path and no thing.
:::

::: definition def:pep-alpha-helix (α helix) {lean="none: a definition"}
An **α helix** is a stretch of a chain, wound like a right-handed screw, in which the O of residue $i$ takes a hydrogen bond from the N-H of residue $i + 4$. One turn has 3.6 residues and is 5.4 Å high.
:::

The rule "$i$ to $i + 4$" is the whole pattern. @fig:pep-ladder shows it on a chain that is laid out flat. The O of residue 1 goes to the N of residue 5, the O of 2 to the N of 6, and so on. All these bonds run along the axis of the screw, and all of them point the same way.

::: figure fig:pep-ladder {fig=b1-04-helix-ladder width=1}
The pattern of an α helix on a chain that is laid out flat. Each arc is a hydrogen bond, from the O of one residue to the N-H of the fourth one after it. Four N-H at the amino end and four C=O at the acid end have no partner in the helix.
:::

At the two ends the pattern stops. The first four residues have an N-H with nobody below them, and the last four have a C=O with nobody above. A helix of $n$ residues has $n - 4$ of these bonds. This is one reason why a helix of five residues in water falls apart: it has one bond and pays for all the corners.

::: example ex:pep-helix-24-33 (A helix with the ruler)
In 1UBQ the ten residues 24 to 33 have a mean φ of $-65°$ and a mean ψ of $-40°$. Their distances from the O of residue $i$ to the N of residue $i + 4$ are 2.87 to 3.09 Å. Along the axis each residue adds 1.53 Å, and around the axis it turns by 100°. Does this fit the definition?

*Solution.* With 100° for each residue a full turn takes $360/100 = 3.6$ residues. It is then $3.6 \times 1.53 = 5.5$ Å high. The definition says 5.4 Å. A hydrogen bond has about 2.8 to 3.1 Å from O to N, and all of them are in this range.

*Check.* Take the ends. From residue 24 to 33 there are nine steps, so the helix is $9 \times 1.53 = 13.8$ Å long. The same ten residues in a stretched chain would have $9 \times 3.64 = 32.8$ Å.
:::

Where are the side chains? Look down the axis (@fig:pep-side-places). They all point outwards and a little back, like the branches of a fir. There is no room for them in the middle, which is full of backbone. *The hydrogen bonds that hold the helix belong to the backbone.* The side chains have no part in them. This is why most side chains can be in a helix, and the pattern asks for no special letters.

::: figure fig:pep-side-places {fig=b1-04-where-side-chains-go width=1}
*Left:* the view down a helix. Each side chain stands 100° further round than the one before. *Right:* a strand from its edge. The side chains point up and down in turn.
:::

But the angles do ask for something. Seven residues are nearly two full turns, $7 \times 100° = 700°$, only 20° short of 720°. So a side chain has the seventh one after it almost above it, and also the third and the fourth on nearly the same side. If the oily ones come every three or four letters, one face of the helix is oily and the other likes water. You will need this in Chapter 5.

And proline breaks the pattern. Its N has no H, so it gives no hydrogen bond. Its ring also needs room where the turn before should be. In the middle of a helix it makes a bend of about 30°. In the first turn it does no harm, for there the N-H has no partner anyway [@wikipediaalphahelix2026]. Glycine is rare in helices for the opposite reason. It is so loose that it has the most freedom to lose.

## The sheet {#sec:pep-sheet}

The other crowd on the map is near $-110°$ and $+135°$. With this pair the screw is pulled out so far that it is nearly flat. It is a zigzag with about 3.3 Å for each residue, and it is called a *β strand*. One strand by itself has no partners: its N-H and C=O point sideways, to the left and to the right in turn. But put a second strand beside it, and they meet.

::: definition def:pep-beta-sheet (β sheet) {lean="none: a definition"}
A **β sheet** is made of two or more stretched parts of a chain, or of several chains, side by side, with hydrogen bonds from the N-H of one strand to the C=O of its neighbour. The strands can run in opposite directions (*antiparallel*) or in the same direction (*parallel*).
:::

@fig:pep-sheet has both kinds. In the antiparallel sheet two residues face each other and share two bonds, and the next two share none. The bonds are straight. In the parallel sheet each residue holds hands with two residues of its neighbour, and the bonds lean. In ubiquitin you find both in one sheet: strands 1 to 7 and 10 to 17 are antiparallel, and strands 1 to 7 and 64 to 72 are parallel. The strands are about 5 Å apart.

::: figure fig:pep-sheet {fig=b1-04-sheet-two-ways width=1}
Two strands side by side. *Left:* in opposite directions. *Right:* in the same direction. The dotted lines are hydrogen bonds from N-H to C=O. The dark arrows run from the amino end to the acid end.
:::

A sheet has *two edges*, and there the N-H and C=O of the last strand still have no partner in the sheet. This is a risk as well as a chance. Another strand can always come and join. In Chapter 5 you will see what happens when this goes on without an end.

The side chains stand above and below the sheet in turn (@fig:pep-side-places). So a strand in which every second letter is oily has one oily face.

| | α helix | β strand in a sheet |
| ---------------- | ---------------- | ---------------- |
| usual φ and ψ | $-65°$, $-40°$ | $-110°$, $+135°$ |
| each residue adds | 1.5 Å | 3.3 Å |
| who bonds with whom | O of $i$ with N of $i + 4$ | a neighbour strand, near or far in the chain |
| side chains | all outwards | up and down in turn |
| without a partner | four N-H and four C=O at the ends | the two edges |

In drawings of whole proteins a helix is a wound ribbon and a strand is a flat arrow whose head is at the acid end. From now on you can read them.

## Back to the hair {#sec:pep-hair}

Now the two threads. Most of the protein in hair, *keratin*, is α helix. Two helices are wound about each other, and many such pairs lie side by side in a thin fibre. Around the fibres is keratin without a regular shape. Silk is the opposite. Its long chain repeats Gly-Ser-Gly-Ala-Gly-Ala, and these parts lie in antiparallel sheets, stretched out along the thread [@wikipediafibroin2026].

Pull the hair (@fig:pep-wool). A helix can get longer in one way: its hydrogen bonds let go, one after the other, and the chain goes over to the stretched form. Each residue then adds 3.3 Å and not 1.5 Å, more than twice as much. The chain itself does not break, and no bond between C and N has to give. That is why a hair can become so much longer at an almost steady load. In air this happens between about 4 % and 18 % of stretch [@paquin2006].

::: figure fig:pep-wool {fig=b1-04-wool-stretches width=1}
A picture of the idea, not to scale. A helix is pulled, some of its turns open and become strands, and they can wind up again when the pull stops.
:::

Pull the silk. Its sheets are stretched already. To make them longer you would have to pull on the bonds of the backbone, and these hardly give. What does give are the parts between the sheets, and they do not come back by themselves.

And the water? It offers a partner to every N-H and C=O that is outside of a regular part. Links that held on to each other can hold on to water and slide. So both threads get softer when they are wet. For hair the way back is also easier in water: of a stretch by 30 % only 8 % is left, against 20 % in air [@paquin2006].

One warning. The picture explains the direction of what you see, and most of the size. It is a picture of an idea all the same. A hair is built in many layers, and in a real one only a part of the helices opens. How fibres carry a load is a matter for Volumes E1 and M1.

Is there more that brings the hair back? Yes. Hair has another kind of bond that does *not* open in water, and it is the subject of the next section.

::: check chk:helix-and-sheet
1. In @fig:pep-check-errors two of the hydrogen bonds are wrong. Which ones, and how should they be drawn?
2. How many hydrogen bonds of the backbone does a helix of nine residues have?
3. A strand of ten residues and a helix of ten residues: which one is longer, and by about how much?
4. A chain has an oily side chain at each second place. Is it more useful as a strand or as a helix, if one face is to be oily?
:::

::: figure fig:pep-check-errors {fig=b1-04-check-find-errors width=1}
For check question 1. An α helix laid out flat, with two mistakes.
:::
