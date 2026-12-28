---
title: Count every way
---

Real ice is hard to draw and hard to count. So we make it flat, and small, and give it no edges.

## Ice as arrows {#sec:lef-arrows}

Put the oxygen atoms on the points of a square net. Each has four neighbours, as in real ice. Replace each hydrogen atom by an *arrow* on its line. The arrow points away from the oxygen atom that has the hydrogen near, and towards the other one. Then the first rule says: one arrow on each line. The second rule says: *at each point two arrows go out and two come in*.

::: figure fig:lef-arrows {fig=p6-09-ice-as-arrows width=1}
The same piece of flat ice twice. Left with hydrogen atoms, right with arrows. At each point two arrows go out and two come in.
:::

A small sheet has an edge, and the molecules there have too few neighbours. We cure this with a trick. A line that leaves the sheet on the right comes in again on the left, and a line that leaves at the top comes in at the bottom. The sheet has *joined edges*. Now each molecule has four lines, and a sheet with $N$ molecules has exactly $2N$ lines.

## Eighteen {#sec:lef-eighteen}

The smallest sheet has two rows of two molecules. It has eight lines, and eight arrows have $2^8 = 256$ settings. How many are good?

::: example ex:lef-two-by-two (All ways of four molecules)
*Look at the upright arrows first.* Between the two rows stand two upright lines, and two more go from the lower row over the edge to the upper row. Take one row of two molecules. Each arrow that enters the row on a level line leaves it on a level line, because the row is closed in itself. So as many upright arrows come in from below as go out above. *The number of arrows that point up is the same in each layer.* It is 0, 1 or 2.

*None up.* At each molecule one upright arrow comes in and one goes out. So one level arrow must come in and one go out. All level arrows of a row point to the right, or all to the left: 2 ways for each row, and $2\times2 = 4$ for the sheet.

*Two up.* The same with all upright arrows turned round: 4 ways.

*One up.* The arrow that points up stands on the left or on the right in the lower layer, and also in the upper layer. If it stands on the *same* side in both, the level arrows of each row have 2 ways again. This makes $2\times(2\times2) = 8$ ways. If it stands on *different* sides, one molecule has both upright arrows going out and the other one has both coming in. Then the level arrows of each row are fixed. This makes 2 ways.

*Sum.* $4 + 4 + 8 + 2 = 18$.

*Look back.* Is each good setting in exactly one of the groups? Yes: the number of arrows up is 0, 1 or 2, and two arrows stand on the same side or not. A count is finished only when you can say this.
:::

::: figure fig:lef-eighteen {fig=p6-09-two-by-two-all-18 width=1}
All 18 ways of the smallest sheet, in the four groups of the example. The arrows at the edge go on at the opposite edge.
:::

The short count gives $1.5^4 = 5.06$ for this sheet. The full count gives more than three times as many. For such a small sheet Pauling is far off, because every line closes a ring at once.

::: figure fig:lef-frozen {fig=p6-09-many-ways-to-be-frozen width=1}
Sixteen sheets of nine molecules, taken by random numbers from the 148 ways of this sheet. All of them keep both rules everywhere.
:::

Look at the sheets in @fig:lef-frozen. No rule of our model tells one from another. They are all perfect ice, and they are all different. *A crystal at 0 K has one of these ways, and it does not say which.* The two accounts of steam count exactly this.

## From one way to the next {#sec:lef-ring}

How do you get from one good sheet to another one? If you turn a single arrow, two points go wrong: one has three arrows in, the other has three out. But look for a *ring* of arrows that all run the same way round. Turn all of them. At each point of the ring one arrow came in and one went out, and after the turn it is the same.

::: figure fig:lef-turn-ring {fig=p6-09-turn-a-ring-of-arrows width=1 interactive=p6-09-turn-a-ring-of-arrows}
A ring of arrows in a sheet of flat ice, before and after it was turned round. Both sheets keep both rules. In the moving figure you choose a ring and turn it step by step. While it turns, look at the points.
:::

So the sheets are neighbours of each other, and one could wander from way to way. But a whole ring must turn. In a real crystal that takes many hydrogen atoms at the same moment, or a fault that walks round the ring. In the cold neither happens.

## Larger sheets {#sec:lef-larger}

For nine molecules there are $2^{18}$ settings, and for 36 molecules $2^{72}$. No computer goes through these one by one. But the trick of the example works for each size: *go row by row*. For each setting of the upright arrows below a row and above it, count the ways of the level arrows between them. Then join the rows. Our program does this with whole numbers, and leaves nothing out.

::: figure fig:lef-growth {fig=p6-09-growth-of-the-count width=1}
The number of ways for square sheets with joined edges, counted in full. The last two columns have the ways for each molecule and the short count.
:::

::: example ex:lef-sheets (Ways for each molecule)
A sheet with 16 molecules has 2970 ways. For each molecule this is the number $w$ with $w^{16} = 2970$:
$$ w = 2970^{1/16} = \mathrm{e}^{(\ln 2970)/16} = \mathrm{e}^{\qty{0.4998}{}} = \qty{1.648}{}. $$
For sheets of 4, 9, 16, 25 and 36 molecules it is 2.060, 1.742, 1.648, 1.608 and 1.587.

*Look back.* The numbers fall, and they fall more and more slowly. A small sheet with joined edges has short rings that no large sheet has, and these make its number too large.
:::

Where do they go? In 1967 Elliott Lieb found the number for a sheet without end. He needed no computer and no estimate.

::: law law:lef-flat-ice (Lieb's number) {lean="none: cited from the paper of 1967 and not proved here"}
A flat square sheet of ice without end has, for each molecule,
$$ w = \left(\frac{4}{3}\right)^{3/2} = \qty{1.5396}{} $$ {#eq:lef-lieb}
ways [@lieb1967]. This is exact for the model with its two rules.
:::

::: figure fig:lef-ways-per-molecule {fig=p6-09-ways-per-molecule width=1}
The ways for each molecule in sheets of 4 to 36 molecules. The upper line is Lieb's number for the sheet without end, the lower one is Pauling's short count.
:::

::: example ex:lef-flat-entropy (How good is the short count?)
For a mole of flat ice
$$ R\ln\qty{1.5396}{} = \qty{3.59}{J/(K mol)}, \qquad R\ln\qty{1.5}{} = \qty{3.37}{J/(K mol)}. $$
The short count has 2.6 % too few ways for each molecule, and 0.22 J/(K mol) too little entropy.

*Look back.* This is what we could not know before: the size of the fault. It is as large as the doubt of the measurements. With a flat crystal of this kind a good laboratory could barely see that Pauling's count is not exact.
:::

Real ice is not flat. Its rings have six molecules and not four, so the fault should be smaller. It is: a more careful count gives 3.41 for real ice [@iapws2009], and that is only 0.04 more than 3.37. No laboratory sees this difference. A simple argument and an honest count of small cases have done more here than a better calorimeter could.

::: check chk:lef-larger-sheet
1. Where will the sheet of 49 molecules lie in @fig:lef-check-larger: A, B or C? Say why, before you look at the answer.
2. Can a sheet with joined edges have fewer ways for each molecule than Lieb's number, if the row of numbers goes on as it began?
:::

::: figure fig:lef-check-larger {fig=p6-09-check-larger-sheet width=0.8}
For @chk:lef-larger-sheet. The five sheets of the text as dots, Lieb's number as a line, and three places for the sheet of 49 molecules.
:::
