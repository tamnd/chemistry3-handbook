---
title: Twelve scales and your own eye
---

**A lab on paper.** You need this page, a pencil and twenty minutes. No person has tested it yet.

## The question

You have read that the eye can cut a division into ten parts. Can *your* eye do it? At the glass you will never find out, because nobody tells you the true height of the water. Here a program put the water into twelve scales, and it knows each height. So for once you can measure the person who measures.

Write down your guess before you start: my readings will typically be wrong by ______ tenths of a division.

::: lab lab:wei-twelve-scales (Twelve scales) {kind=activity materials=none}

@fig:wei-lab-scales-one and @fig:wei-lab-scales-two show the twelve scales. Nine are cylinders. D, H and L are burettes, so their numbers grow downward. The words beside a scale give its step, from one line to the next.

::: figure fig:wei-lab-scales-one {fig=f2-04-lab-scales-one width=1}
The first six scales. The heights were drawn by lot, with a fixed seed.
:::

::: figure fig:wei-lab-scales-two {fig=f2-04-lab-scales-two width=1}
The other six. H and L are burettes, as D was.
:::

1. Make a table with four columns: the letter, your reading, the true value, your error.
2. Read all twelve. Cut the division into ten steps in your mind, and write down the last digit. In a scale with a step of 0.2 mL one tenth is 0.02 mL, so you write 6.32 or 6.34.
3. Take five seconds for each and do not come back to one. At the bench nobody stares at a line for a minute.
4. Do not look at the next heading until you have twelve numbers.

:::

## Compare

These are the true values in millilitres, to a hundredth of a division.

| A | B | C | D | E | F |
| --- | --- | --- | --- | --- | --- |
| 83.02 | 17.41 | 6.858 | 3.957 | 90.99 | 15.64 |

| G | H | I | J | K | L |
| --- | --- | --- | --- | --- | --- |
| 8.076 | 35.280 | 86.82 | 16.52 | 7.294 | 6.174 |

A tenth of a division is worth something else in each scale, so you cannot compare the errors in millilitres. Turn them into tenths of a division first:

$$ e = 10 \times \frac{\text{your reading} - \text{true value}}{\text{step}}. $$ {#eq:wei-error-in-tenths}

If you wrote 17.5 for scale B, your error is $10 \times (17.5 - 17.41)/0.5 = 1.8$ tenths.

Now look for two things.

**The spread.** Compute the standard deviation of your twelve errors. Somebody who always picks the right tenth still has errors between $-0.5$ and $+0.5$, because the water does not stop at a tenth, and this gives a spread of 0.3 by itself. We expect about 1 for a person who does this for the first time. That is a guess, and your number counts more.

**The lean.** Compute the mean of the nine cylinders, and by itself the mean of the three burettes. Is one of them far from zero? @fig:wei-lab-readers shows two readers that a program has made up.

::: figure fig:wei-lab-readers {fig=f2-04-lab-two-readers width=1}
The errors of two simulated readers. Dots are the nine cylinders, rings are the three burettes, and the triangles mark the means.
:::

The first reader is fine. All errors lie around zero, and their spread is 0.8 tenths. The second one has the same spread and another fault. The cylinders are too large by 2.3 tenths, and the burettes are too *small* by 1.4. What does this person do? Think before you read on.

The person reads too high on the glass. In a cylinder that gives too large a number. In a burette the scale runs down, and the same slip gives too small a number. The eye does not rest on the lowest point but somewhere on the slope between it and the wall. In these drawings the edge stands five tenths above the lowest point, so an eye that is caught halfway makes this error.

If the two means had the same sign, the cause would be another one: somebody who rounds up, for example.

## What it is worth

What does a tenth of a division cost? In the cylinder of 100 mL it is 0.1 mL, and in a burette 0.01 mL. The list of 1959 allows the makers of the two 0.35 and 0.05 mL [@hughes1959]. So a practised eye is better than the glass, and an eye with a lean of three tenths comes close to it.

You can cure a lean, now that you know it. Go back to @fig:wei-lowest-point, and in a week read the twelve scales again. You will not remember the numbers.

## Change one thing

- Count your last digits. Is there a digit that you wrote more often than the others? Many eyes like the 5.
- Let somebody else read the twelve. Do your errors on the same scale have the same sign?
- Take the mean of your reading and the reading of the other person, for each scale. Does the spread get smaller by the factor $\sqrt{2}$? And what happens to a lean that you both have?
