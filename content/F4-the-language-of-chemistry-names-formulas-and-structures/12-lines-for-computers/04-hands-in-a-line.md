---
title: Hands in a Line
---

`CC(C(=O)O)N` is alanine. Which one? Proteins are built with L-alanine, and its mirror image has the same atoms and the same bonds. If your friend draws from this line, she must leave the hand open, because nothing in it tells her.

Could you say *the nitrogen is on a wedge*? She would ask back: seen from where? Her drawing is turned in another way than yours. What you need is a message that stays true however the paper lies.

## Look from the first {#sec:smi-look}

Here is one. Four neighbours sit around the centre. Take one of them as the place of your eye and look at the centre from there. The other three stand around it like marks on the face of a clock, and you can name them in order, *with the clock* or *against the clock*. Turn the molecule as you like: if you look from the same neighbour, the order stays. In the mirror image it is the other way round.

A line has an order of the neighbours already. They come one after the other as you read. So one sign is enough, and @fig:smi-look shows how to read it:

::: definition def:smi-turn (Turn signs) {lean="none: a rule for writing"}
Look at the centre from the neighbour that comes first in the line. The sign `@` says that the other three, in the order of the line, go round against the clock. The sign `@@` says that they go round with the clock.
:::

To remember which is which, draw an `@` with a pen. You begin at the small a in the middle, and your hand goes round against the clock [@opensmiles2016]. Two such signs mean the other way.

::: figure fig:smi-look {fig=f4-12-look-from-the-first width=1 interactive=at-chooser}
The eye is at the first neighbour. For `@` the numbers 2, 3 and 4 go round against the clock, and for `@@` with the clock.
:::

The sign stands inside square brackets with the atom. There nothing is added for you, so you write the hydrogen too: `[C@H]` or `[C@@H]`. This hydrogen is one of the four neighbours. Its place in the order is where you read it, right after the atom from which the walk came.

::: example ex:smi-alanine (Read the hand of L-alanine)
The line is `C[C@@H](C(=O)O)N`.

*The order.* First the methyl group, then the hydrogen in the brackets, then the carbon of the $\ce{COOH}$ group, then the nitrogen.

*The view.* You look from the methyl group. The sign is `@@`, so H, $\ce{COOH}$ and $\ce{NH2}$ go round with the clock.

*The drawing.* Put the methyl group nearest to your eye, on a wedge. Draw the other three around the centre like the arms of a Y, with the clock: H, $\ce{COOH}$, $\ce{NH2}$. That is L-alanine. If you prefer the usual zigzag, turn it with the moves of Chapter 6. @fig:smi-both has the result, and its mirror image beside it.
:::

::: figure fig:smi-both {fig=f4-12-alanine-both width=1}
L- and D-alanine. One sign more or less, and the two drawings are mirror images.
:::

## Change the order, change the sign {#sec:smi-exchange}

Another person walks through the same molecule on another way and meets the neighbours in another order. What happens to the sign?

Try it with the clock. Three marks go round as 2, 3, 4 with the clock. Exchange the names of two of them, and the order 2, 3, 4 now runs against the clock. So each exchange of two neighbours turns `@` into `@@` or back. Exchange twice, and you have the old sign again. This also holds when one of the two is the neighbour with your eye. If you doubt it, test it on a model of clay and toothpicks, with the safety box of @lab:dep-clay-chain in front of you.

These four lines are all L-alanine:

| Line | Order of the four neighbours |
|:-----|:-----|
| `C[C@@H](C(=O)O)N` | $\ce{CH3}$, H, COOH, $\ce{NH2}$ |
| `C[C@H](N)C(=O)O` | $\ce{CH3}$, H, $\ce{NH2}$, COOH |
| `N[C@@H](C)C(=O)O` | $\ce{NH2}$, H, $\ce{CH3}$, COOH |
| `OC(=O)[C@H](C)N` | COOH, H, $\ce{CH3}$, $\ce{NH2}$ |

From the first row to the second there is one exchange, of COOH and $\ce{NH2}$, and the sign has changed. From the first to the third there are two, and it has not.

::: pitfall
`@` does not mean R, and `@@` does not mean S. L-alanine is S in the letters of Chapter 11, and you have now seen it with both signs. The letters depend on what the neighbours are. The signs depend on the order in which this one line names them.
:::

## Two strokes for a double bond {#sec:smi-strokes}

But-2-ene has two forms. Its methyl groups are on the same side of the double bond or on opposite sides, and nothing turns one form into the other at room temperature. The line `CC=CC` fits both.

Here the line needs *up* and *down*. A stroke between two atoms stands for a single bond and says which of the two is higher on the paper. At `/` the later atom is the higher one, and at `\` it is the lower one. The strokes look like what they say: `/` goes up as you read, and `\` goes down. @fig:smi-strokes writes both lines in this way.

::: figure fig:smi-strokes {fig=f4-12-strokes-of-a-double-bond width=1}
The two forms of but-2-ene. Follow each line from left to right, and go up at `/` and down at `\`.
:::

Read `C/C=C/C`. From the first carbon you go up to the double bond, so the first methyl group is below it. After the double bond you go up again, so the last methyl group is above it. They are on opposite sides, and this is the *E* form. In `C/C=C\C` you go up, along, and down. Both methyl groups are below: the *Z* form.

One stroke without the other says nothing, because *below* has no meaning without the other end. And the same molecule can have its line upside down: `C\C=C\C` is the *E* form again.

::: example ex:smi-cinnamaldehyde (The smell of cinnamon)
Cinnamaldehyde has a benzene ring at one end of a double bond and a CHO group at the other, on opposite sides. Write the line with its hand on the bond.

*Without strokes.* Start at the oxygen: `O=CC=Cc1ccccc1`.

*With strokes.* The double bond that matters is the one between two carbons. The atom before it is the carbon of the CHO group, the atom after it is the first of the ring. Go up to the double bond, `/`, so the CHO group is below. The ring must be above, so go up again: `O=C/C=C/c1ccccc1`.

*Does* `O=C` *need a stroke?* No. The oxygen has no other neighbour, so nothing can be on one side of it or on the other.
:::

A line without these signs is not a wrong line. It says less. `CC(C(=O)O)N` can mean that the hand is not known, or that both hands are in the bottle, or that somebody was in a hurry. The line does not tell you which, so ask.

::: check chk:hands
1. Is `N[C@H](C)C(=O)O` L-alanine or D-alanine?
2. How many carbon atoms of menthol, `CC1CCC(C(C1)O)C(C)C`, can have a turn sign?
3. The smell of cut grass has a part from the alcohol `CC/C=C\CCO`. Are the two parts of the chain on the same side of the double bond?
4. Write a line for the *E* form of but-2-ene that begins at a carbon of the double bond: `C(/C)=C`, and so on.
:::
