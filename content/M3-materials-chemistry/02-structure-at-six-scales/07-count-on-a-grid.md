---
title: Paper lab, count on a grid
---

**Not yet tested by a person.** An AI agent made the pattern and the three counts in "Compare" with a program. If you do the lab, tell us your counts and how long it took. We think of half an hour.

A program made a pattern with two phases, and it knows the dark share to four digits. You do not. How near do you get with a hundred points?

::: lab lab:spo-count-on-a-grid (Count on a grid) {kind=activity materials="paper 1 piece" kit=kitchen}
**Guess first.** Look at @fig:spo-lab-pattern for five seconds and close the book. The dark share is ______ percent.

You need a sheet of tracing paper or thin white paper, a pencil and a ruler.

::: figure fig:spo-lab-pattern {fig=m3-02-lab-pattern-to-count width=1}
On the left the pattern, on the right a net of 100 points in the same size. Invented by a program.
:::

1. Copy the frame and the 100 points of the net on your thin paper.
2. Lay the paper on the pattern, frame on frame. Go through the ten rows, one after the other. In each row count the points that lie on dark, and write the number down.
3. When a point lies on a border, count it for the grain on its right.
4. Move the paper a few millimetres to the side and down, so that all points stay on the pattern. Count again. Then do it a third time in another place.

| Row | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Sum |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| first count | | | | | | | | | | | |
| second count | | | | | | | | | | | |
| third count | | | | | | | | | | | |

5. Compute the mean of the three sums. How far is the largest from the smallest?
6. Write your result as a share with an error, *before* you read on: ______ $\pm$ ______ percent.

*No thin paper?* Lay a ruler over the pattern ten times, in even steps, and make ten dots along it each time with a soft pencil.
:::

## Compare {#sec:spo-lab-compare}

The program laid the net in three places and counted 33, 34 and 28. The mean is 31.7. The true dark share is 31.0 percent.

So the three counts together missed the truth by less than one percent, though the third one by itself was three percent too low. How far does a count stray as a rule? For 100 points thrown at random @eq:spo-count-error says 4.6 percent. We let the program lay the net in 400 places. The counts lay between 26 and 36, and their spread was only 2.3 percent. The regular net is better than chance.

Was your first look near? Most of us take the dark for more than it is, or for less, and we do not know which. That is the use of the net. It has no opinion.

*What the net does not tell.* The pattern has only 60 grains, and 18 of them are dark. If it were a cut through a real solid, the next cut would have another share, perhaps 25 or 37 percent. Your three counts on one picture say nothing about this. In a real test one counts a hundred points on each of ten pictures, and not a thousand on one.
