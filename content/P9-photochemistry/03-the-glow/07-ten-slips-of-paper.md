---
title: Ten Slips of Paper
---

**Not yet tested by a person.** We planned this lab on paper and did its steps with a program. No class has done it.

::: lab lab:glo-cards-of-rungs (Ten slips of paper) {kind=activity materials=none}

*The question.* Two spectra come from one molecule. How many numbers do you need to know both?

*You need* two sheets of paper, a pencil and a ruler. Fold one sheet and tear it into ten slips along the folds.

*Before you start.* You will build an absorption and a glow from the same three numbers. How many of the lines will the two have in common? My guess: ______.

*The slips.* Write on them:

- U0, U1, U2, U3: the four lowest rungs of the upper valley,
- L0, L1, L2, L3: the four lowest rungs of the lower valley,
- "light goes in" and "light comes out".

*The three numbers.* The distance of the two lowest rungs is 20,000 cm⁻¹. One step is 1,200 cm⁻¹ in both valleys. And the light climbs 1.5 steps on average. From this last number P5 gives the shares (@law:fcp-overlap):

| Steps that the light climbs | 0 | 1 | 2 | 3 | more |
| --- | ---: | ---: | ---: | ---: | ---: |
| Share, percent | 22 | 33 | 25 | 13 | 7 |

: The same shares hold for the way up and for the way down, if the two springs are equal.

*What you do.*

1. Lay the slips L0 to L3 in a column with L0 at the bottom. Leave a gap of two hands. Lay U0 to U3 above, with U0 at the bottom.
2. *Light goes in.* Lay this slip beside the rung where a cold molecule starts. Now go to U0, U1, U2 and U3. Write down the wavenumber and the share of each line.
3. *Light comes out.* Lay this slip beside the rung where the molecule rests before it glows. Go down to L0, L1, L2 and L3. Write down the four lines.
4. On the second sheet draw an axis from 16,000 to 24,000 cm⁻¹, with 2 cm for 1,000. Draw each line as an upright stroke. Its height is its share, with 1 cm for 5 percent.
5. Fold the sheet so that the strokes lie on each other. Where is the fold?

*Questions.*

- *(a)* Which line do both spectra have in common?
- *(b)* How far apart are the two tallest lines? How many steps is this?
- *(c)* Which of your three numbers would you change to get a larger Stokes shift? Which one does not change the shift?
- *(d)* What do you see if you fold where the *tallest* lines meet in the middle?

*What we found with a program.* The way in has 20,000, 21,200, 22,400 and 23,600 cm⁻¹. The way out has 20,000, 18,800, 17,600 and 16,400. *(a)* The line at 20,000, from L0 to U0 and back. It is the only one, and it is the fold. *(b)* 21,200 and 18,800 are 2,400 cm⁻¹ apart, two steps. One step stays behind above and one below. *(c)* A longer step or a larger mean number of steps gives a larger shift. The distance of the lowest rungs moves both spectra together. *(d)* It is the same fold, because the tallest lines are mirror partners.

*What the slips hide.* A dye has many kinds of steps and not one. Its lines are wide and run into each other. And its neighbours move too.
:::

## Change one thing {#sec:glo-slips-change}

*Other springs.* Let the step be 1,000 cm⁻¹ above and 1,400 below, and keep the shares. The way in now has 20,000, 21,000, 22,000 and 23,000. The way out has 20,000, 18,600, 17,200 and 15,800. The strokes no longer fall on each other, and the glow is the wider one. (With other springs the shares would change a little too. The slips leave this out.)

*A warm start.* Lay "light goes in" beside L1 in place of L0 and go to U0. The photon has 18,800 cm⁻¹, less than the distance of the lowest rungs. The molecule borrows one step. How often does this happen? At 298 K the warmth of the room is worth 207 cm⁻¹ (@eq:wlt-heat-of-a-room), and the share of the molecules on L1 is about $\mathrm{e}^{-1200/207} = 0.003$. Three in a thousand. This is the photon of @sec:glo-two-coolings that is smaller than the one that comes out.
