---
title: A grid on paper
---

**A lab on paper.** You need a pencil, a sheet with squares and a calculator. We computed our answers with a program. No person has done the lab yet.

## The question

@sec:way-one-rule claimed a lot. A rule for children, "take the mean of your two neighbours", is supposed to do the work of an equation with two derivatives. How good is it after eight steps? And where does its error come from?

::: lab lab:way-grid-on-paper (Eight steps with a pencil) {kind=activity materials=none}

Draw a table with eleven columns: the metal and the boxes 1 to 10. The metal has 0 in each row. In the first row all other boxes have 1.

1. **Guess.** After eight steps, which box will be the first one that is still more than half full? Write its number down.
2. **Walk.** Fill eight more rows. Each box becomes the mean of the two boxes that stood beside it *in the row above*. Keep three digits after the point. For box 10 you may take 1 as its right neighbour.
3. **Look for a pattern.** Compare box 1 in the rows 1 and 2, 3 and 4, and so on. What do you see?
4. **The slope.** The exact rise beside the metal after $n$ steps is $\sqrt{2/(\pi n)}$ for each box. Compute it for all eight rows. Divide your box 1 by it.
5. **Draw.** Plot the eight ratios against the number of the step. Then plot your last row against the number of the box.
6. **Make it a real metal.** Choose $D = \qty{7e-10}{m^2/s}$ and boxes of 10 µm. How long is one step? Which time has the last row, and where is the liquid half as full as far away?

:::

::: figure fig:way-paper-grid {fig=p7-09-paper-grid width=1}
The sheet for the lab with its first two rows. The metal at the left stays at 0.
:::

## Compare

Do your own work first.

| step | box 1 | box 2 | box 3 | box 4 | box 5 | box 6 | box 7 | box 8 | exact rise | ratio |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.500 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0.798 | 0.627 |
| 2 | 0.500 | 0.750 | 1 | 1 | 1 | 1 | 1 | 1 | 0.564 | 0.886 |
| 3 | 0.375 | 0.750 | 0.875 | 1 | 1 | 1 | 1 | 1 | 0.461 | 0.814 |
| 4 | 0.375 | 0.625 | 0.875 | 0.938 | 1 | 1 | 1 | 1 | 0.399 | 0.940 |
| 5 | 0.313 | 0.625 | 0.781 | 0.938 | 0.969 | 1 | 1 | 1 | 0.357 | 0.876 |
| 6 | 0.313 | 0.547 | 0.781 | 0.875 | 0.969 | 0.984 | 1 | 1 | 0.326 | 0.959 |
| 7 | 0.273 | 0.547 | 0.711 | 0.875 | 0.930 | 0.984 | 0.992 | 1 | 0.302 | 0.907 |
| 8 | 0.273 | 0.492 | 0.711 | 0.820 | 0.930 | 0.961 | 0.992 | 0.996 | 0.282 | 0.969 |

::: figure fig:way-paper-grid-against-exact {fig=p7-09-paper-grid-against-exact width=1}
Left: the last row of the sheet as open rings, and the exact profile as a line. Right: the rise beside the metal, divided by the exact one, for the eight steps. It swings and comes closer to 1. All computed.
:::

**The profile is good.** In the last row no box differs from the exact curve by more than 0.03. Box 3 is the first one that is more than half full, and box 2 misses it narrowly.

**The slope swings.** Box 1 changes only in each second step. The reason is in the rule. In each step *every* particle jumps. A particle from a box with an even number is in one with an odd number after one step, in an even one after two, and so on. So there are two crowds, like the white and the black squares of a chess board, and they never mix. Box 1 hears from one of them in the odd steps and from the other in the even ones.

**A cure.** Let half of the particles stay where they are, and let a quarter jump to each side. Then the ratio is 0.665, 0.783, 0.839, 0.872, 0.894, 0.909, 0.921 and 0.930. It climbs without a swing. But these steps are only half as long in time, so you walk farther with your pencil.

**The real metal.** One step is $h^2/(2D) = 10^{-10}/(1.4\times10^{-9}) = 0.071$ s. The last row belongs to 0.57 s. The half is reached at about 19 µm.

## How sure can we be?

- The first step is the worst one, because the real profile is steeper there than one box. A grid is bad at things that are smaller than its boxes. This is the same illness as at the start of a real measurement.
- The exact numbers come from @eq:way-slope and from the error function in a program. If you want to check them, use the last two rows of the table: their mean ratio is 0.94, and it gets better with each pair.
- Rounding to three digits does no harm in eight steps.

## Change one thing

- Put a second metal in the place of box 8. After how many steps does box 1 know of it? Compare with a foil that has a back side.
- Let the metal hold its box at 0.5 in place of 0. Which numbers of your table can you use again without a new sum?
- What happens if you are impatient and let more than half of the particles jump to *each* side? Try it with the rule "left plus right minus the old one".

**Our answers.** The news travels one box in a step. Box 7 changes in step 1 as well, and box 1 learns of it in step 7: 0.266 in place of 0.273. For a metal at 0.5 take each number of the table, halve it and add 0.5, since the rule treats all parts of the amount alike. In the third game box 1 goes 0, 1, −1, 3, −6, and a box with less than nothing is a warning. The step was too long for the box. @exr:way-error-of-the-grid finds the border.
