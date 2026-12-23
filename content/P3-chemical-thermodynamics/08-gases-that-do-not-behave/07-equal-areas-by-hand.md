---
title: Equal Areas by Hand
---

**A lab on paper.** You need a pencil and a ruler. A pocket calculator helps. We counted the squares with a program. No person has done the lab yet.

## The question

A loop of van der Waals is drawn on small squares. At which level does the liquid boil?

Before you start, look at @fig:fug-squares and put your finger on the level that you would choose. Write it down: ______

::: lab lab:fug-equal-areas (The pressure of boiling, with a ruler) {kind=activity materials=none}

::: figure fig:fug-squares {fig=p3-08-lab-squares-under-a-loop width=1}
The line of van der Waals at 0.9 of the critical temperature, in critical units. One small square is 0.1 wide and 0.02 high, so its area is 0.002.
:::

**Your work.**

1. Lay the ruler level at 0.62. Mark the three places where it cuts the curve.
2. Count the squares between the ruler and the part of the curve *below* it. Join pieces of squares to whole ones by eye.
3. Count the squares between the ruler and the part of the curve *above* it.
4. Do the same at 0.67.
5. For each level compute "below minus above". Plot the two results against the level, and join them with a straight line.
6. Where the line goes through zero, there is the pressure of boiling. Test it: lay the ruler there and count once more.

:::

## Compare

| Level | Below | Above | Below minus above |
| --- | --- | --- | --- |
| 0.62 | 25 | 50 | −25 |
| 0.67 | 37 | 18 | +19 |
| 0.647 | 31 | 31 | 0 |

- **Step 1.** At 0.62 the places are 0.61, 1.04 and 2.56.
- **Step 5.** The straight line goes through zero at $0.62 + 0.05 \times 25/44 = 0.648$.
- **Step 6.** A computer finds 0.6470. If you are within 0.01, you counted well. An error of two squares moves the level by about 0.002.

The number "below minus above" has a meaning. Times 0.002 it is $\mu_\mathrm{g} - \mu_\mathrm{l}$ at this pressure, in units of $p_\mathrm{c}V_\mathrm{c}$. At 0.62 it is −0.050: the gas is lower, and the liquid goes over into gas. For carbon dioxide, with $p_\mathrm{c}V_\mathrm{c}$ of the equation $= 74.0 \times 0.128 = 9.5$ L bar/mol, this is −0.05 kJ/mol. A small difference, and still it decides.

## Change one thing

- Take the left end of the loop for the liquid. The equation has 0.603 there, and that is $0.603 \times 3b$. Compare it with the size $b$ of the molecules. How much free room does the liquid have?
- Compute the curve at 0.8 of the critical temperature, at seven volumes that you choose, with @eq:fug-reduced. Does the loop reach below zero? What would a negative pressure mean for a liquid?

The answers: $V_\mathrm{l} = 1.81\,b$, so nearly half of the room is free; and yes, at $v = 0.6$ the curve is at −0.33. A liquid under a negative pressure is stretched: the walls pull it. It can exist for a while, like the other pieces of the loop beside the flat line.
