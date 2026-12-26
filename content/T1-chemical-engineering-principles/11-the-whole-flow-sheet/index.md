---
title: The Whole Flow Sheet
---

::: figure fig:wfs-opening-snake {fig=t1-11-opening-snake width=1}
A flow sheet with ten boxes and two loops, and a snake that bites its own tail. Where would you begin to calculate?
:::

To know what comes out of the reactor, you must know what goes in. What goes in comes in part from what goes out. Where do you begin?

There is an old picture for a question of this kind: a snake that has its own tail in its mouth. Follow it with a finger, and you never come to a beginning (@fig:wfs-opening-snake). In Chapter 5 you met a loop that opened all the same, because somebody had chosen the known numbers kindly. Most loops are not so kind.

So what do people do who must calculate a whole plant, with fifty boxes and six loops? They do something that you may not expect from an engineer. They guess. They write down a number that is wrong, and they know that it is wrong. Then they go round the loop with it, and the plant tells them a better number.

You do this too. You pull on a shower tap, feel the water, and turn a little. You taste the soup, add salt, and taste again. Nobody calls this cheating. It only becomes a method when you can answer three questions. How do I get from one guess to a better one? How do I know when to stop? And how can I find out whether the end is right?

::: figure fig:wfs-three-views-loop-again {fig=t1-11-three-views-loop-again width=1}
One loop, seen in three ways: as a drawing, as a table that settles from round to round, and as a point where two lines cross.
:::

The three questions are the three middle sections of this chapter, and @fig:wfs-three-views-loop-again shows what waits there. Before them you put the boxes in an order, so that you guess as little as you can. After them you turn one screw of the finished plant and watch what moves. And at the end of the chapter stands a page to which this whole volume leads: one sentence, an empty sheet, and a plant that you calculate from its first box to its heat.

## Goals

After this chapter you can:

- find an order in which the boxes of a plant can be solved, and find its loops;
- cut a loop, guess the stream at the cut, and go round until the table settles;
- say how far away the end still is, and test the end with the line round the whole;
- make a better guess from two rounds, and say when such a jump goes wrong;
- change one number of the plant, and say what follows and what you should measure first.

## Are you ready?

1. A loop gets 100 mol of fresh gas, and 390 mol come back. How much goes into the first box behind the point where they mix?
2. A line starts at the height 6, and it climbs by 0.7 for each step to the right. Where is it after 10 steps?
3. What is left of 100 g when you take away a tenth, and then a tenth of the rest?

These are the answers. In question 1 it is 490 mol. It is the loop of @ex:rec-loop, and you will meet it on nearly every page of this chapter. In question 2 it is $6 + 0.7 \times 10 = 13$. If you have to think about it, read the box. In question 3 it is 90 g and then 81 g. Each time nine tenths are left, so you multiply by 0.9 twice.

> **A straight line.** It has a height at the start, $c$, and a slope, $s$. The slope says how much the height grows for one step to the right. So the height at the place $x$ is $c + s x$. Two points are enough to find both: the slope is the difference of the heights, divided by the difference of the places. A short piece of a smooth curve looks like a line too. Chapter 12 of Volume F1 puts a line in the place of a curve in this way.

If you have worked through Chapter 13 of Volume F1, you know programs that do something again and again. All that follows can be such a program. But each step is small enough for a pencil, and we do it with a pencil here.

## Predict

You guess that *nothing* comes back in the ammonia loop: no hydrogen, no nitrogen, no argon. You go round with this guess, again and again, and each round gives you new numbers for the recycle. Which of the three is the last to come to rest? Write it down with one reason. @ex:wfs-slow-one has the solution.
