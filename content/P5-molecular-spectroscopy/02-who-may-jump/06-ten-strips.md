---
title: Ten Strips
---

**Not yet tested by a person.** We planned this lab on paper. A program did the sums, and no reader has done them for us yet.

## The question

An integral sounds like a thing for experts. It is a sum with many small parts, and ten parts are enough to see whether it is zero. So add up a transition dipole by hand, and see with your own pencil that a door is closed.

Before you start, write down two forecasts for a box of length 1. The sum for 1 to 2 will be ______. The sum for 1 to 3 will be ______.

::: lab lab:jmp-ten-squares (Ten strips and two doors) {kind=activity materials=none}

You need a pencil, squared paper and a simple calculator. The work takes about 40 minutes. @fig:jmp-lab-table is the sheet. The box is cut into ten strips, each 0.1 wide. For the middle of each strip the sheet gives the place $x$ and the heights of the three lowest states.

::: figure fig:jmp-lab-table {fig=p5-02-lab-tables-of-steps width=1}
The sheet of the lab. The first two rows of the products are filled in, and eight wait for you.
:::

1. **Signs first.** Draw a line with ten strips for the jump from 1 to 2, and mark its middle. This time count the place from the middle, so it is minus on the left and plus on the right. For each strip write only the sign of the product of the three factors: state 1, place, state 2. @fig:jmp-lab-signs shows the first strips.
2. **The same for 1 to 3.** Can you say now which sum will be zero?

::: figure fig:jmp-lab-signs {fig=p5-02-lab-plus-minus width=0.9}
Step 1 for the first three strips of each jump. The signs of the three factors, and the sign of their product.
:::

3. **Now the sizes.** Copy the sheet. The place is counted from the left wall here, from 0.05 to 0.95. For each strip multiply the height of state 1, the place and the height of state 2. Keep three digits.
4. **The sum.** Add up the ten products, with their signs, and multiply the sum by 0.1, the width of a strip.
5. **Do steps 3 and 4 for 1 to 3.**
6. **Move the zero.** Count the place from the middle, from −0.45 to 0.45, and do the sum for 1 to 2 again. Forecast first: will the result change?

:::

## Compare

Do your own work first. These are our products, with the place from the left wall.

| $x$ | 1 to 2 | 1 to 3 | $x$ | 1 to 2 | 1 to 3 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.05 | 0.005 | 0.007 | 0.55 | −0.339 | −0.970 |
| 0.15 | 0.109 | 0.134 | 0.65 | −0.934 | −0.180 |
| 0.25 | 0.353 | 0.250 | 0.75 | −1.058 | 0.750 |
| 0.35 | 0.503 | −0.097 | 0.85 | −0.620 | 0.762 |
| 0.45 | 0.277 | −0.794 | 0.95 | −0.092 | 0.134 |

*From 1 to 2* the sum is −1.796, and the result is −0.180. The exact integral is $-16/(9\pi^2) = -0.1801$. Ten strips are enough for three digits.

*From 1 to 3* the sum is −0.004, and the result is −0.0004. It would be exactly zero without the rounding of the heights to two digits.

*With the zero in the middle* the products for 1 to 2 are −0.044, −0.255, −0.352, −0.215 and −0.031 on the left, and the same five on the right, in the opposite order. All ten are negative. The sum is again −1.79, and the result −0.180.

**What the numbers say.** With the zero in the middle you see the reason for each result. For 1 to 2 both sides push in the same direction. For 1 to 3 each strip on the left has a partner on the right with the opposite sign. No strip is zero, and the sum is. The door is closed because the two halves cancel, and not because nothing is there.

**If your numbers differ.** If the sum for 1 to 2 comes out near +4.29, you have lost the minus signs of the right half. If it is near +1.25, you have added up the left half only. If the sum for 1 to 3 is not near zero, look at the signs of state 3 between 0.35 and 0.65.

**Change one thing.** Do the sum for 2 to 3 with the zero in the middle. Half of the strips are enough, if you know what the other half does. Compare with @exr:jmp-two-to-three.
