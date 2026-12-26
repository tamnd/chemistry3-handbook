---
title: Slide and mirror
---

Turns, mirrors and steps: is this the whole list for a flat pattern? Walk along a beach, look back, and you see that one move is missing.

## Footprints {#sec:wlp-footprints}

Your left foot is the mirror image of your right one. So the trail behind you has something of a mirror. But a mirror along the middle of the trail does not bring it back. It would put a left foot beside each right one, as if you had jumped with both feet together. What does bring it back? The mirror, and then a push by one pace (@fig:wlp-footprints).

::: figure fig:wlp-footprints {fig=f7-13-footprints-in-sand width=1}
Two trails. In the upper one somebody jumped with both feet, in the lower one somebody walked. The mirror brings back only the upper one.
:::

::: definition def:wlp-glide (Glide) {lean="none: a definition"}
A **glide** is one move made of two parts: a mirror, and a push along the line of the mirror. The line is called the glide line.
:::

::: figure fig:wlp-glide-parts {fig=f7-13-glide-is-not-two-moves width=1}
A pattern with a glide. The push by half a step does not fit, the mirror does not fit, and the two together do.
:::

Look at @fig:wlp-glide-parts. The push by half a step does not fit. The mirror does not fit. Both together fit. The glide is *one* move, and you may not take it apart. You know such a case already: an $S_4$ of methane is made of a turn and a mirror, and neither of the two is a move of methane (@sec:kal-s4).

How long must the push be? Do the glide twice. The two mirrors cancel, and the two pushes add up. What remains is a pure push, so it must be a step of the lattice. The push of a glide is therefore *half* of a step. This is why single things have no glide. Do it twice with a molecule, and you have moved it away from its place.

One word on counting. Where there is a mirror line, you can always add a whole step along it, and this too is a mirror with a push. Nobody calls that a glide line. We speak of a glide only where the mirror by itself does not fit.

::: misconception mis:wlp-glide-badly-drawn (A mirror that was drawn badly)
"The two halves of the pattern do not stand opposite each other, so somebody drew the mirror badly." This is easy to think, because the eye looks for mirrors first. The test is the push: if *each* piece is off by the same half step, nothing is drawn badly. It is a glide (@sec:wlp-footprints). If a pattern looks nearly like a mirror pattern and still seems to walk, look for half a step. (We know of no study of this slip either.)
:::

## Seventeen names {#sec:wlp-key}

A plane pattern can now have steps, turns of five orders, mirrors and glides. In how many ways can they go together? You could fear that there is no end of it. There is one, and it comes early.

All moves of an endless pattern with a plane lattice are its **plane group**. We say that two patterns have the same plane group if you can make the lines and centres of the one from those of the other by stretching, slanting and turning, so that mirrors stay mirrors and turns stay turns. The size of the pattern does not matter, and neither does the motif.

::: proposition prop:wlp-key-of-seventeen (Seventeen plane groups) {lean="none: stated, and not shown in this chapter"}
There are exactly 17 plane groups. **This is stated here and not shown.** Fedorov showed in 1891 that the list is complete [@wikipediawallpapergroup2026]. What this chapter does show is less: a program built 17 groups from their moves, and no two of them give the same answers to the questions of the key.
:::

::: figure fig:wlp-key {fig=f7-13-key-of-seventeen width=1}
The key. Begin at the left with the largest turn, and go to the right. At the end of each line stands a name.
:::

The key asks at most five things, and always in this order.

1. What is the *largest turn* of the pattern: 1, 2, 3, 4 or 6?
2. Has it a *mirror* line?
3. Do the mirror lines run in *more than one direction*? (You need this only when the largest turn is 2.)
4. Does *every centre* of the largest turn lie on a mirror line?
5. Is there a *glide* line that is no mirror line?

You never need all five. The line for order 6 asks one more question, and you are done.

The names are not as wild as they look. The first letter is p, or c for a centred lattice. Then comes the largest turn. An m stands for a mirror and a g for a glide, the first one across the first step of the cell, the second one in another direction. A 1 only keeps a place free. So p2mg has half turns, mirrors one way and glides the other way. Older books write shorter names: pmm for p2mm, cmm for c2mm, p4m for p4mm, p6m for p6mm. You will meet both.

::: figure fig:wlp-names {fig=f7-13-seventeen-names width=1}
The 17 names in the order of their largest turn, with the short names in grey. There are 4, 5, 3, 3 and 2 of them.
:::

::: figure fig:wlp-seventeen {fig=f7-13-seventeen-in-one-page width=1}
All 17 plane groups with one motif, a flag. Blue flags come from turns and steps, orange ones from a mirror or a glide. A program with the moves of each group set every flag.
:::

::: example ex:wlp-brick-wall (A brick wall)
*The pattern.* Bricks of equal size lie in rows, and each row is moved by half a brick against the one below. We leave out the colour and look only at the outlines.

*Largest turn.* Half a turn about the middle of a brick brings the wall back. A quarter turn does not, because it would stand the bricks on end. So the order is 2.

*Mirrors.* An upright line through the middle of a brick is a mirror. It goes through the joint in the next row, which is also in the middle. A level line through the middle of a row is one as well. So there are mirrors, and in two directions.

*Does every centre lie on a mirror?* Try the point halfway between the middle of a brick and the middle of its slanting neighbour. A half turn about this point exchanges the two bricks, and the wall fits. But no mirror goes through it. So the answer is no.

*The name.* The key says $c2mm$. The c tells you that the lattice is centred: the bricks of the next row sit over the middle of the cell.

*Check with the lattice.* The shortest steps of this wall go from a brick to a neighbour in the next row, one to the left and one to the right. They are equally long, and the angle between them is neither 60° nor 90° for most bricks. This is the centred lattice of the table in @sec:wlp-five-kinds.
:::

::: example ex:wlp-key-with-a-floor (A honeycomb and a chessboard)
*Honeycomb.* The largest turn is 6, about the middle of each cell. There are mirrors. The key asks nothing more: $p6mm$.

*Chessboard with its two colours.* A quarter turn about the middle of a white field brings the board back. So does one about the middle of a black field. The point where four fields meet has only a half turn, because a quarter turn would exchange black and white. The largest turn is 4. There are mirrors: level and upright ones through the middles of the fields, and slanting ones along the diagonals. Does each centre of order 4 lie on one of them? Yes, white and black middles both do. The name is $p4mm$.

*A trap.* The upright line *between* two columns of fields is no mirror, because it would put black on white. If you leave out the colour, it becomes one. The name is $p4mm$ in both cases, but with the colour the shortest step goes along the diagonal and is 1.414 times as long. Always say whether you count the colours.
:::

::: figure fig:wlp-maker {fig=f7-13-moving-pattern-maker width=1}
One stroke of a pen, and what four plane groups make of it. The mirror lines are orange, the glide lines are green, and the centres of turns have filled signs.
:::

Turn the key round, and it becomes a tool for making patterns. Draw one stroke, choose a name, and let the moves of the group do the rest (@fig:wlp-maker). The four pictures come from the same stroke. What makes them look so different is only the group. Try it with pencil and thin paper: choose p2gg, and you will be surprised how much life comes into a stroke that looked like nothing.

::: figure fig:wlp-check-bricks {fig=f7-13-check-brick-wall width=1}
For the check: three ways to lay the same bricks.
:::

::: check chk:wlp-names
1. Name the plane group of each wall in @fig:wlp-check-bricks. Leave out the colours.
2. A pattern has a largest turn of 3, and mirrors. You find a threefold centre that lies on no mirror line. What is its name?
3. Why has no snowflake a glide, although its crystal has some?
4. Which of the 17 have neither a mirror nor a glide?
:::
