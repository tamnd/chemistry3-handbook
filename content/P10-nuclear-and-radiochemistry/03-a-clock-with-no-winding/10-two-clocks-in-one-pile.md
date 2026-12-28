---
title: Two Clocks in One Pile of Counts
---

A sample came without a label. Somebody has counted it for the same few minutes on twelve days. The counts go down, first fast and then slowly. How many nuclides are in there, and which half-lives do they have?

**Not yet tested by a person.** The numbers are invented. A program made them from two nuclides and let each count scatter as a real one would.

::: lab lab:clk-does-the-pile-cool (Two clocks in one pile of counts) {kind=data data=P10/chain-model materials=none}

*The question.* Can you take the two half-lives apart with a ruler?

*Before you start.* From day 0 to day 2 the counts fall from 9096 to 6060. If there were only one nuclide, its half-life would be ______ days, and on day 60 there would be ______ counts.

| Day | Counts |
| ---: | ---: |
| 0 | 9096 |
| 2 | 6060 |
| 4 | 4035 |
| 6 | 2718 |
| 8 | 2054 |
| 10 | 1427 |
| 15 | 822 |
| 20 | 548 |
| 30 | 336 |
| 40 | 232 |
| 50 | 169 |
| 60 | 121 |

*What you do.*

1. Take paper with equal steps for equal factors on the upright axis. If you have none, plot $\log_{10}$ of the counts on ordinary paper.
2. Plot the twelve points. Do they lie on one line?
3. Lay a ruler on the last four points and draw the line back to day 0. Read its half-life, and the counts that it has on day 0.
4. Read this line at days 0, 2, 4, 6, 8 and 10, and subtract it from the counts of these days.
5. Plot what remains. Draw a line, and read the second half-life.
6. Add your two lines again and compare with the twelve counts.

*Questions.*

- *(a)* Which two half-lives do you find, and how many counts does each nuclide have on day 0?
- *(b)* Why must you begin at the end, and not at the start?
- *(c)* Somebody stopped on day 10. What would they have said?
- *(d)* Somebody uses only days 50 and 60. Which half-life do they get, and why is it worth less than yours?
- *(e)* Does the straight end prove that only one nuclide is left?

*What we found with a program.* It fitted straight lines and gave each point the weight of its count.

::: figure fig:clk-pile {fig=p10-03-pile-of-counts width=1}
The twelve counts on an axis with equal factors. The flat line goes through the last four rings. The small squares are what is left when it is subtracted, and they lie on a steep line of their own. Invented numbers.
:::

*(a)* The slow nuclide has 20.3 days with a doubt of 1.9, and 930 counts on day 0. The fast one has 2.98 days and 8,190 counts. The numbers behind the game were 20 days with 1000 and 3.0 days with 8000. *(b)* At the end the fast one is gone, and the counter hears only the slow one. At the start it hears both, and no straight line belongs to a sum. *(c)* On day 10 half of the counts still come from the fast one. A line through the first six points looks nearly straight, and a half-life of a little less than 4 days comes out, which belongs to nobody. *(d)* They get 20.7 days. That it is so near is luck: with 169 and 121 counts the ratio has a doubt of an eighth, and the half-life may be 15 days or 32. *(e)* No. A third nuclide with a half-life near 20 days, or one with only a few counts, would hide in it. The end says that *one line is enough* for these points.

*What it does not show.* A real counter also clicks without any sample. Such a background would bend the end of the curve upward, and it has to be subtracted first. Chapter 4 does this. And half-lives name no nuclide. For that one looks at the energy of the rays.
:::
