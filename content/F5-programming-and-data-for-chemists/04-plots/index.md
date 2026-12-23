---
title: Plots
---

::: figure fig:plt-opening {fig=f5-04-opening-two-bars width=1}
One small table, drawn twice. The numbers in the middle are the same for both plots.
:::

Two bars stand side by side, and one is twice as high as the other. The numbers under them are 102 and 100. Is somebody lying?

Look at @fig:plt-opening before you answer. A firm sells a new catalyst, and the plot on the left is on its first page. The speed with the old catalyst is called 100, and the new one reaches 102. No number is wrong, and each bar ends where it should. And yet your eye says "twice as fast", and it says so before you have read one number.

The plot on the right has the same table. Now the two bars look alike, which is what the numbers say. What did somebody change? One thing only: the number at which the axis begins.

::: figure fig:plt-three-views {fig=f5-04-three-views-plot width=1}
From the cup to the paper. The lamp turns the blue dye into something without colour. The twelve readings are invented.
:::

In this chapter you will see more of a cup with a blue dye that fades under a lamp (@fig:plt-three-views). You can watch the blue get paler, but you cannot send this to a colleague. So you write down numbers, and from the numbers you make a plot. At each step something is chosen, by you or by a program that did not ask you. The plot is no photograph of the cup. It is a rule that turns numbers into lengths, places and colours, and each of the three can be read wrongly.

We shall write this rule ourselves. It has one line. Around it we build a small program that draws, and then we ask of each choice in it: who made it, and what will the eye make of it?

## Goals

After this chapter you can:

- write the rule that takes a number to a place on the page, and the rule that goes back;
- choose the ticks for any range;
- decide between bars, points and a line, and show each reading when there are few;
- say what the little line at a mean stands for, and refuse one that has no words;
- choose colours that still differ for other eyes and in grey.

## Are you ready?

1. A straight line goes through the points (0, 60) and (60, 460). Where is it at 24?
2. Five readings are 9, 9, 10, 11 and 11. What are their mean and their standard deviation?
3. You take 16 readings instead of 4. What happens to the standard uncertainty of the mean?
4. What does this line do: `for i := range list { fmt.Println(i, list[i]) }`?

The answers: in question 1 the line climbs 400 in 60 steps, and at 24 it has reached $60 + 24 \times 400/60 = 220$. In question 2 the mean is 10 and the standard deviation is 1.0 (@def:sca-standard-deviation). In question 3 it becomes half as large, since it falls with the square root of the number of readings (@law:sca-mean-of-many). In question 4 the round goes through the list and prints each place with what stands there (@sec:hlo-round).

## Predict

Two groups have eight readings each. Both have the mean 10 mg, and both have the standard deviation 2.0 mg. Somebody draws the readings as rings above the two names. Will the two heaps of rings look the same? Sketch what you expect, and write down how sure you are. We come back to it in @sec:plt-few.
