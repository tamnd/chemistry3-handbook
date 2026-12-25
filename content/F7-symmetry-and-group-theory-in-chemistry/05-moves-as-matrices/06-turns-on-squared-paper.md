---
title: Turns on squared paper
---

**Not yet tested by a person.** We planned this lab on paper and computed all points with a program. Nobody has drawn it yet. If you do it, tell us what went wrong.

**The question.** Can four numbers turn a drawing? And can somebody who sees only the drawing find out which move it was?

:::: lab lab:mtx-graph-paper-turns (Four matrices and a triangle) {kind=home kit=kitchen adult=false materials="paper 5 pieces"}

You need five sheets of squared paper, a pencil, an eraser and a ruler. The lab takes about 40 minutes. A second person helps for a few minutes at the end. If nobody is there, be your own second person tomorrow.

::: safety

- **Pencil.** Put it down when you walk about, and keep the point away from the eyes.
- **Children and animals.** An eraser is small. No child under six years and no animal is in the room while it lies about.
- **If a person chokes or has swallowed a thing, call the emergency number at once** [@poisoncontrolfirstaid2026]. Write the number here before you start: ______
- **Wear:** nothing special. Nothing here splashes or breaks into splinters, so safety glasses can stay in the box.
- **Throw away and keep:** the sheets go into the bin for paper when you are done. Keep the first one until you have read @sec:mtx-trace.

:::

**Get ready.**

1. Draw two axes through the middle of each sheet, $x$ to the right and $y$ up. Let one step be 1 cm. You need seven steps to each side.
2. On the first sheet draw a triangle with the corners (1, 1), (5, 1) and (1, 3). Write P, Q and R beside them. Its two short sides have the lengths 4 and 2, so the triangle is different from its mirror image.

**Compute and draw.**

3. Here are four matrices, by their rows. A: (0, −1) and (1, 0). B: (−1, 0) and (0, 1). C: (0, 1) and (1, 0). D: (0.8, −0.6) and (0.6, 0.8).
4. For each matrix, compute the new places of P, Q and R. Row on column: the first new number is the first row times the old numbers, the second is the second row times the old numbers.
5. Draw the new triangle on a sheet of its own, and write P, Q and R at its new corners. Write the letter of the matrix on the *back* of the sheet and no other word on the front.

**Test before you go on.**

6. Measure the three sides of each new triangle. They must be as long as before: 4.0 cm, 2.0 cm and about 4.5 cm. If one is not, a sum is wrong.

**The second reader.**

7. Give the first sheet and one of the four others to the second person. Do not say which matrix it was. The question is: *which move carries the first triangle to this one? A turn, and by how many degrees? Or a mirror, and where does its line stand?*
8. The second person may use a protractor and may hold two sheets together up to the daylight, but not toward the Sun. Write down the answer, and then turn the sheet over.

**One more.**

9. Do A and then C, with the points that you have. Which single move is it? Now do C and then A.

::::

::: figure fig:mtx-lab-grid {fig=f7-05-lab-grid-sheet width=0.85}
The first sheet: seven steps to each side, and the triangle P, Q, R.
:::

**What you should find.**

| Matrix | P | Q | R | Move |
| ------ | ----------- | ----------- | ----------- | ------------------------------ |
| A | (−1, 1) | (−1, 5) | (−3, 1) | turn by 90° |
| B | (−1, 1) | (−5, 1) | (−1, 3) | mirror at the upright axis |
| C | (1, 1) | (1, 5) | (3, 1) | mirror at the line through the middle at 45° |
| D | (0.2, 1.4) | (3.4, 3.8) | (−1.0, 3.0) | turn by about 37° |

: The corners of the triangle after each matrix.

In step 9, A and then C gives the mirror at the *flat* axis: P goes to (1, −1). C and then A gives the mirror at the *upright* axis, which is B. The order counts.

**How exact is it?** With a ruler you read a point to about half a millimetre. On a side of 4 cm this turns the angle by a little less than one degree. So for D your answer should lie between 36° and 38°.

**It did not work?** If the triangle has turned to the other side, you have read the numbers of a row as a column (@pit:mtx-row-column). If it has become a thin or a large one, look for a lost minus. If the second person says "a turn" for B, ask for the letters: from P you go to Q and to R against the clock on the first sheet. And on this one?

**Change one thing.** Take the rows (2, 0) and (0, 1), and draw the triangle. What stays, and what does not? Why can no molecule have this as a move?
