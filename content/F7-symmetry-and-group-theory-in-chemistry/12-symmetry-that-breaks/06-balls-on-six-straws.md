---
title: Balls on six straws
---

**Not yet tested by a person.** We planned this lab on paper and computed all lengths. Nobody has built the model yet. If you do it, tell us what went wrong.

**The question.** You push one small ball of an octahedron nearer to the middle, or two, or three. How many of the twelve distances stay equal? And in how many ways can you do the same thing?

:::: lab lab:brk-soft-octahedron (Balls on six straws) {kind=home kit=models,kitchen adult=true materials="clay 50 g, paper-straw 3 pieces, paper 1 pieces"}

You need modelling clay from a shop, at most 50 g, three paper straws, a sheet of paper for your notes, a ruler, a pen and scissors. If the model of Chapter 11 still stands, take its cards off and use it. The lab takes about 40 minutes.

::: safety

A young reader does this lab with an adult.

- **Scissors.** Cut on a table, away from the fingers, and close the scissors when you put them down. For a young reader the adult cuts.
- **Clay is no food.** Use clay that was bought for modelling, and no dough from the kitchen. It is not baked.
- **Straws.** The model stands on the table, and you look at it from the side. Nobody walks about with it, because a straw at the height of the face can hit an eye.
- **Children and animals.** No child under six years and no animal is in the room. A small ball of clay goes into the mouth quickly.
- **If a person chokes or has swallowed a thing, call the emergency number at once** [@poisoncontrolfirstaid2026]. Write the number here before you start: ______
- **Wear:** nothing special. Nothing here splashes or breaks into splinters, so safety glasses can stay in the box.
- **Throw away and keep:** the clay goes back into its box, the straws into the bin for paper. Wash your hands at the end.

:::

**Build the model.**

1. Roll a ball of clay, about 2.5 cm wide. Cut each straw into two halves of about 8 cm.
2. Make two marks with the pen on each half, at 3.75 cm and at 5.75 cm from the same end. Write a number from 1 to 6 near the other end.
3. Roll six small balls of clay, about 1.5 cm wide. Push one on each half, so that it covers the outer mark.
4. Press the halves into the ball, each about 1 cm deep, with the marked end inside. Put 1 and 6 up and down, 2 and 5 toward you and away from you, 3 and 4 right and left. Any two neighbours stand at a right angle. "Up" and "down" are only names: on the table the model rests on three straws.

The small balls are the ligands. The middle of each one is now about 6 cm from the middle of the ball.

**Measure the regular one.**

5. Two small balls that do not lie opposite each other are neighbours. There are twelve such pairs. Measure from the middle of one small ball to the middle of the other. Write the twelve lengths down, each to half a centimeter.

**Take moves away.**

6. Turn small balls 1 and 6 a little while you push them in, until they cover the inner marks. They are now 4 cm from the middle. Measure the twelve lengths again, and sort them into heaps of equal ones.
7. Which moves are left? In how many ways can you push in two opposite small balls, this way included? Write both numbers down.
8. Push all small balls back to the outer marks. Do the same for one small ball, then for two neighbours, then for three small balls that belong to one face.

| Small balls pushed in | twelve lengths, in heaps | moves left | ways |
| ---------------- | ------------------------ | ---------- | ------ |
| none | | 48 | 1 |
| two opposite ones | | | |
| one | | | |
| two neighbours | | | |
| three of one face | | | |

9. Multiply the last two numbers in each line.

::::

::: figure fig:brk-lab {fig=f7-12-lab-soft-octahedron width=1}
One half straw with its two marks, the model with all small balls outside, and the model with the small balls 1 and 6 pushed in.
:::

**What you should find.** The middle of the ball and two neighbours make a triangle with a right angle. So the length between two neighbours is the root of the sum of two squares. There are three lengths: $\sqrt{6^2 + 6^2} = 8.5$ cm, $\sqrt{6^2 + 4^2} = 7.2$ cm and $\sqrt{4^2 + 4^2} = 5.7$ cm.

| Small balls pushed in | twelve lengths, in heaps | moves left | ways |
| ---------------- | ------------------------ | ---------- | ------ |
| none | 12 of 8.5 cm | 48 | 1 |
| two opposite ones | 8 of 7.2 cm, 4 of 8.5 cm | 16 | 3 |
| one | 4 of 7.2 cm, 8 of 8.5 cm | 8 | 6 |
| two neighbours | 1 of 5.7 cm, 6 of 7.2 cm, 5 of 8.5 cm | 4 | 12 |
| three of one face | 3 of 5.7 cm, 6 of 7.2 cm, 3 of 8.5 cm | 6 | 8 |

The product is 48 in each line. This is @prop:brk-number-of-ways.

*Look at the line with one small ball.* Eight lengths are equal, but no move carries all eight into each other. Four of them lie in the ring round the straw, and four go from the ring to the small ball at the other end. They are equal because you pushed only one small ball. A heap of equal lengths is not always a class of the moves. If you now move the small ball at the other end by a little, the eight fall into four and four, and no move is lost.

**How exact is it?** A small ball that sits 0.3 cm wrong changes a length by about 0.2 cm. The three lengths lie more than 1 cm apart, so you can still tell them from each other.

**It did not work?** If the lengths of the regular model differ by a centimeter, look at the right angles first. If a small ball slides by itself, press it a little. If a straw bends down, make the ball larger.

**Change one thing.** Push in the four small balls of the ring and leave 1 and 6 outside. What has this shape in common with the one of step 6? The moves that are left are the same 16, and the number of ways is again 3. But this one is long and the other one is flat. The number of moves does not tell which of the two you have.

*What the model cannot show.* It never leaves its shape by itself. Your hand takes the moves away. An ion with nine d electrons does it without a hand.
