---
title: Order without a step
---

Now the two sentences stand against each other. A lattice allows no turn by a fifth or a tenth: we have an argument, and it is sound. The alloy of Shechtman shows ten sharp points in a ring: we have a measurement, and it is sound too. If neither is wrong, then we have put something between them that does not belong there. What is it?

## A row of long and short {#sec:wlp-long-short}

Begin with something much simpler than an alloy, a row of pieces on a line. There are long ones, L, and short ones, S. Start with one L, and use this rule again and again: *replace each L by L S, and each S by L.*

::: example ex:wlp-row-of-long-and-short (A row with a rule and without a step)
| Line | The row | Pieces |
| ---- | ------------------------------------------ | ---- |
| 1 | L | 1 |
| 2 | LS | 2 |
| 3 | LSL | 3 |
| 4 | LSLLS | 5 |
| 5 | LSLLSLSL | 8 |
| 6 | LSLLSLSLLSLLS | 13 |
| 7 | LSLLSLSLLSLLSLSLLSLSL | 21 |

: The first seven lines.

*See how a line is made.* Each line is the line before it, followed by the line before that one. So the numbers of pieces add in the same way: 1, 2, 3, 5, 8, 13, 21.

*Count the kinds.* The seventh line has 13 L and 8 S. The number of L over the number of S is 13/8 = 1.625. In the next line it is 21/13 = 1.615, then 34/21 = 1.619. It comes nearer and nearer to one number. Which one? If a line has $r$ times as many L as S, the next line has $1 + 1/r$ times as many. A number that stays as it is must obey $r = 1 + 1/r$. This gives $r = \tfrac12(1 + \sqrt5) = 1.618$, the golden ratio.

*Is there a step?* Suppose that the endless row repeats after some block, say one with $p$ long and $q$ short pieces. Then the ratio over a long row is $p/q$, a fraction. So we ask if the golden ratio can be a fraction. Let $p/q$ be this fraction, with the smallest whole numbers that do it. From $r = 1 + 1/r$ follows $r = 1/(r - 1) = q/(p - q)$. This is the same ratio with *smaller* whole numbers, and that cannot be. So it is no fraction, and the row has no step.
:::

You know this kind of argument: take the smallest one, and find one that is smaller. In the second section it threw out the turn by a fifth. Here it throws out the step.

::: figure fig:wlp-long-short {fig=f7-13-long-and-short-row width=1}
The row grows line by line. Each line begins with the line above it, and no block comes back in the same rhythm for ever.
:::

And yet this row is not chaos. You never find two S side by side, and never three L. Someone who knows the rule can write down the piece number one million. The row has order. What it does not have is a step.

## Two tiles {#sec:wlp-two-tiles}

The same thing exists on the plane. In the middle of the 1970s Roger Penrose found floors made of only two tiles, which can lie in endless rows but never with a step [@nobel2011chemistry]. One pair of such tiles are two rhombs with equal sides: a thick one with angles of 72° and 108°, and a thin one with 36° and 144° (@fig:wlp-two-tiles).

::: figure fig:wlp-two-tiles {fig=f7-13-two-tiles-no-step width=1}
A floor of thick and thin rhombs, made by a rule that cuts each tile into smaller ones. Each kind of tile stands in only five directions.
:::

Count the thick tiles and divide by the thin ones. In our picture with 1140 tiles we get 1.59, and with more tiles the number goes to 1.618. It is the golden ratio again, and again it is no fraction. So here too there can be no step.

Take a copy of this floor on clear foil, and slide it over the floor (@fig:wlp-copy). On a wall of bricks the copy fits after one step, and it fits everywhere. Here you slide and slide. Suddenly half of the corners fit, and the rest does not. Go on, and you find a better place, and then a better one further away. We let a program look for the best place. Up to 3.5 edges from the start the best slide brings 61 % of the corners onto corners. Up to 5.5 edges it is 75 %, up to 8.5 edges 83 %, up to 13.5 edges 88 %. It never comes to 100 %.

::: figure fig:wlp-copy {fig=f7-13-copy-that-never-fits width=1 interactive=copy-that-never-fits}
The corners of the floor, and a copy of them that was pushed. Large parts fit, and in between there are islands where nothing does.
:::

So a floor like this *almost* repeats, as well as you like, if you are willing to go far enough. This "almost" is what the microscope of Shechtman saw.

## Why ten bright points {#sec:wlp-ten-points}

How can one know from outside if a thing has order inside? You send waves through it, electrons or X-rays, and look where they come out. Each atom sends on a small part of the wave. In most directions these parts are out of step and cancel. In a few directions they are in step, and you get a bright point. (Volume A6 does this properly. Here a computer adds the waves.)

For a row with a step we expect sharp points, and the first graph in @fig:wlp-points shows them. For a disordered row there is only the one in the middle, the light that goes straight ahead. There all waves are in step for any row, so it tells you nothing. Beside it there are only low and broad hills. And for the row of L and S? Look at the third graph. *The points are just as sharp.* They stand at other places, and between two strong ones there are always weaker ones. But they are points. So sharp points do not say "there is a step". They say "the order reaches far".

::: figure fig:wlp-points {fig=f7-13-points-from-a-row width=1}
The strength of the wave in each direction for three rows with 144 pieces: with a step, with the pieces mixed by chance, and with the rule of L and S.
:::

Do the same with the corners of the floor of Penrose. The result was the first picture of this chapter (@fig:wlp-opening). Alan Mackay had made this test with discs in the place of atoms already before Shechtman's paper, and had found ten bright points in a circle [@nobel2011chemistry].

But why *ten*, if pentagons and angles of 72° point to five? Look at one direction and at the opposite one. For the opposite direction each wave comes with the opposite sign, for all atoms at the same time. If they are in step in the one direction, they are in step in the other. So the strengths are equal, and each point has a partner across the middle. A ring of five becomes a ring of ten.

## The sentence that was missing {#sec:wlp-missing-sentence}

Go back to @sec:wlp-turned-step and read the argument against five once more. It says: "take a shortest step". Here is the hole, and it is no hole in the argument. It is a condition. *If* there is a step, *then* there is no turn by a fifth. The alloy has the turn. So it has no step. That is all. It breaks no law.

What people had believed was a different sentence: "Where there is order, there is a step." This one was never shown by anybody. It was only so usual that nobody said it aloud.

::: misconception mis:wlp-never-five (Five can never be)
"A crystal lets a turn by a fifth never happen, so no solid can have one." The first half is right for a crystal *with a lattice*. The second half forgets the condition. @sec:wlp-two-tiles has a pattern with perfect order and no step, and its points stand in rings of ten. When you use a law, say its "if" together with its "then". (We know of no study that counted this slip. But the story of 1982 shows that experts made it too.)
:::

::: definition def:wlp-quasicrystal (Quasicrystal) {lean="none: a definition"}
A **quasicrystal** is a solid with order that reaches as far as in a crystal, so that waves give sharp points, but without a lattice of steps.
:::

The name came on Christmas Eve 1984 from Paul Steinhardt and Dov Levine, five weeks after the paper of Shechtman and his colleagues. Not all were glad. Linus Pauling, with two Nobel Prizes, was one of the hardest critics. In 1992 the union of the crystal scientists changed its own definition. Before, a crystal was a substance with a "regularly ordered, repeating" pattern. Now it is any solid whose "diffraction diagram" is, in the main, "discrete" [@nobel2011chemistry]. Discrete means: separate points. The word "repeating" is gone. By the new definition a quasicrystal *is* a crystal, and in this chapter we have to say "a crystal with a lattice" when we mean the old kind.

Since then hundreds of quasicrystals have been made in laboratories. In 2009 one was found in nature, in samples from the river Khatyrka in the east of Russia. It is made of aluminium, copper and iron, and is called icosahedrite [@nobel2011chemistry]. The icosahedron is the body with twenty faces and six axes of order 5. You met its moves in Chapter 2 on the football of carbon (@sec:knd-cube). There they belonged to a single thing. Now they belong to a solid as well.

::: check chk:wlp-quasi
1. Continue the row LSLLS by two lines without looking at the table. How do you check the number of pieces?
2. Somebody shows you a row with 500 L and 309 S and says that it is a piece of our endless row. What do you look at to find out? Is the count enough?
3. A powder gives sharp points in rings of six. Does this show that it has a lattice?
4. Which sentence is wrong: "A lattice allows no turn of order 5"; "Each ordered solid has a lattice"; "The floor of Penrose has no step"?
:::
