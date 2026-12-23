---
title: Many Reactions
---

::: figure fig:mny-opening {fig=f5-08-opening-storm-and-calm width=1}
One reaction, computed twice. Both programs had the same three rate laws. The substances are invented, and there is never more than a trace of B.
:::

A computer steps through a reaction in steps of a thousandth of a second. For nine seconds nothing seems wrong. Then one amount is negative, the next one is a million, and soon after that the program prints only `NaN`, "not a number". Nothing at all has happened in the glass. What has happened in the program?

@fig:mny-opening shows the trace of B from two programs. The left curve is a dark band, because B jumps with each step, a thousand times in each second. At 9.4 seconds it leaves the picture. The right curve is calm. It goes on to 400,000 seconds, which is more than four days, and it took fewer steps than the left one.

You could think that the left program has a bug. It has none. It does what it was told, without a mistake in one single line. The fault is in the plan, and you can compute with a pencil when it will show.

::: figure fig:mny-three-views {fig=f5-08-three-views-network width=1}
A quiet glass, two molecules that meet, and one line of a list. A program needs only the third.
:::

In this chapter you give the computer a list, such as the third part of @fig:mny-three-views, and it writes the rate laws for itself. Then it follows them through time. With three lines you will see a calm reaction break. With a better step you will repair it. And at the end the list has twenty-four lines, and it is one summer day in the air.

## Goals

After this chapter you can:

- turn a list of steps into rate equations without writing one of them by hand;
- find the longest step that is safe;
- take a step that looks at its own end;
- let the program choose the length of its steps, and say what the tolerance promises;
- test the answer with sums that must stay, and say what no test of this kind can see.

## Are you ready?

1. A substance has the amount 1 and decays with 0.5 per second. Where is it after one step of Euler, 0.4 s long?
2. The same decay, with a step of 5 s. What goes wrong?
3. What is the rate of the step $\ce{B + C -> D}$, if it happens as it is written?
4. What does this line do in Go: `c[1] = c[1] + 0.1`?

The answers: in question 1 the slope is −0.5, and the step lands at $1 - 0.4 \times 0.5 = 0.8$ (@sec:num-one-step). In question 2 it lands at −1.5. The step is longer than the decay can bear (@der:num-stable). In question 3 the rate is $k\,[\ce{B}][\ce{C}]$. That works for a single step in which two molecules meet, and not for a whole reaction (@sec:fas-gate). In question 4 the second amount in the list `c` becomes larger by 0.1, because the places are counted from 0 (@sec:hlo-round).

## Predict

A mechanism has three steps. One of them is a hundred thousand times as fast as the slow one, and the substance B in it is hardly there: never more than four parts in a hundred thousand. A friend says: "Then leave B out of the program. Nobody will miss it." Is she right? Write down yes or no and one reason. We come back to it in @sec:mny-two-speeds.
