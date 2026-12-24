---
title: Summary
---

A loop has no beginning, so you make one. You cut, you guess, you go round, and then you ask whether you may believe it. @fig:wfs-summary-whole-sheet has the way on one page.

::: figure fig:wfs-summary-whole-sheet {fig=t1-11-summary-whole-sheet width=1}
The way through a whole flow sheet in six steps: order, cut, guess, round, stop, test.
:::

- *Order.* A box can be solved when all its inlets are known. Strike it out and look again. What is left hangs together in loops (@sec:wfs-strike-out).
- *Cut* each loop once, at a stream that several loops share, or at one with few numbers in it (@def:wfs-tear-stream).
- *Guess* what flows at the cut. The end does not depend on it, only the number of rounds does (@sec:wfs-any-start).
- *Go round.* What comes back is the next guess (@def:wfs-iteration). In the ammonia loop 0.78 of an error comes back for the reactants, and 0.975 for the argon (@ex:wfs-slow-one).
- *Stop* when what is *left* is small, and not when the change is small. What is left is $s/(1 - s)$ times the last change (@thm:wfs-rest).
- *Test* the end with the line round the whole, which the rounds have not used. It finds mistakes that no round can find (@rem:wfs-check).
- *Jump.* Two rounds give a line, and the line gives the end. For a straight rule the jump is exact, and for a curve it is a better guess (@thm:wfs-jump).
- *A slope* between $-1$ and 1 brings the rounds to the end. Outside of it they run away, and then you go round the other way or jump (@ex:wfs-two-pans).
- *Turn one screw at a time.* More feed gives more ammonia. A better catalyst gives a smaller loop (@sec:wfs-four-screws).
- *Measure* the streams that cross the large line first, and then the recycle, which tells you how the plant does it (@ex:wfs-who-did-it).

## The signs and the formulas

| Sign or formula | Meaning | Where |
| --------------------------------- | ---------------------------------- | ---------------- |
| $x_k$ | the guess for round $k$ | @def:wfs-iteration |
| $g$ | the rule of one round: from what you guess to what comes back | @def:wfs-iteration |
| $x_{k+1} = g(x_k)$ | go round | @def:wfs-iteration |
| $s$ | what is left of an error after one round | @thm:wfs-rest |
| $d$ | the change in the last round | @thm:wfs-rest |
| $s\,d/(1 - s)$ | the error that is left | @eq:wfs-rest |
| $q$ | the slope of the line through two rounds | @thm:wfs-jump |
| $x_1 + (g_1 - x_1)/(1 - q)$ | where the jump lands | @eq:wfs-jump |

For a straight rule $q$ and $s$ are the same number. We use two letters because $q$ is what you measure from two rounds, and $s$ is what the plant does.

## Five questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. You have a sheet with twelve boxes. How do you find out which of them stand in a loop? (@sec:wfs-strike-out)
2. Why does the argon come to rest so much later than the hydrogen? (@sec:wfs-comes-last)
3. A number has changed by half a mole in the last round. Why do you not know yet how far away the end is? (@sec:wfs-what-is-left)
4. What does the line round the whole find that no number of rounds can find? (@sec:wfs-ask-outside)
5. The reactor gets a better catalyst. What happens to the ammonia, and what happens to the recycle? (@sec:wfs-four-screws)
