---
title: One hundred analyses
---

A table with 100 numbers is hard to look at. You read a few, and by the third row you have forgotten the first. So do what you would do with a heap of coins: sort them, and pile up the equal ones. @fig:sca-dots-and-bars (a) has one dot for each result of the rod. Equal results stand on each other.

::: figure fig:sca-dots-and-bars {fig=f3-03-dots-and-bars width=1}
The same 100 results, two times. (a) Each dot is one analysis. (b) Each bar is as high as its pile of dots, and the number over it is the count. Bins of 0.001 percent. Data: [@youden1984, Table 6].
:::

Now there is something to see. The results are not spread evenly from the lowest to the highest. They crowd round 0.068 percent and get rarer on both sides. One stands apart.

The bars of @fig:sca-dots-and-bars (b) say the same with less ink. How wide is a bar? The chemist wrote three decimals. So a result of 0.068 stands for anything from 0.0675 to 0.0685 percent, and the bar covers exactly this range. Such a range is a [bin]{.idx}. The bins stand side by side with no gap, because the amount of magnesium has no gaps either. Only the writing has steps.

::: definition def:sca-histogram (Histogram) {lean="none: a definition, with nothing to prove"}
Cut the range of the readings into bins that touch and do not overlap. Count the readings in each bin. A **histogram** has one bar for each bin. When all bins have the same width, the height of a bar is its count.
:::

The definition speaks of equal widths. With unequal ones a wide bin would catch more readings only because it is wide, and its bar would look too important. In this book all bins of one picture have the same width.

## What the shape tells {#sec:sca-what-the-shape-tells}

You can count with the bars. In @fig:sca-counts-of-magnesium the five dark ones, from 0.066 to 0.070 percent, hold 65 of the 100 results. On their left are 21 and on their right 14. Since all bars are equally wide, the dark area is also 65 percent of the whole area. In a histogram a share of the readings is a share of the area.

::: figure fig:sca-counts-of-magnesium {fig=f3-03-counts-of-magnesium width=0.8}
Two thirds of the results lie in a narrow range. The five dark bars, from 0.066 to 0.070 percent, hold 65 results. Bins of 0.001 percent. Data: [@youden1984, Table 6].
:::

This share is worth more than the most frequent value. Suppose that the chemist does one more analysis of this rod, in the same way. Nobody can tell the result. But you can bet: about two times out of three it will lie from 0.066 to 0.070 percent. That is a statement about the crowd, and the crowd is steady, though no single result is.

How many results do you need before the crowd shows itself? @fig:sca-growing-histogram piles them up one after the other. After ten results there is hardly a shape. Four values lead with two results each. After 30 there is a rough heap, and it has two hills. You might start to look for a reason for the second hill, near 0.071. After 100 it is gone.

::: figure fig:sca-growing-histogram {fig=f3-03-growing-histogram width=1 interactive=growing-histogram}
A shape that comes slowly. The results are added spot after spot, with both results of a spot together, and the red-brown box is the last one that came. The scale at the side changes from picture to picture. Bins of 0.001 percent. Data: [@youden1984, Table 6].
:::

Keep this in mind when you look at a histogram of your own. Bumps and holes come free with small numbers. A hill that rests on five readings can be gone after the next fifty.

## What a bin hides {#sec:sca-what-a-bin-hides}

The bins are your choice, and the picture depends on them. @fig:sca-three-bins has the same 100 results with three widths.

::: figure fig:sca-three-bins {fig=f3-03-three-bins width=1}
One set of results and three stories. (a) The width is the last decimal of the readings. (b) Three times as wide: the two tallest bars have 37 results each. (c) Ten times as wide: 79, 20 and 1. Data: [@youden1984, Table 6].
:::

In (c) the hill is gone. You see that most results are below 0.0695 percent, and little more. All that happens inside a bin is lost, because the bar counts and forgets. The lone 0.082 has also become a harmless little bar at the edge. In (b) the hill is there, but it has a flat top. Does it? Move the edges of the bins down by 0.001 percent and keep the width. Now the counts are 6, 28, 45, 15, 4, 1, 0 and 1, and the top is a peak. The flat top came from the edges and not from the metal (@fig:sca-shifted-edges).

::: figure fig:sca-shifted-edges {fig=f3-03-shifted-edges width=1}
The same results and the same width of the bins, 0.003 percent. In (b) each edge lies 0.001 percent lower than in (a), and the flat top is a peak. Data: [@youden1984, Table 6].
:::

And what about bins that are finer than the readings? With a width of 0.0005 percent, every second bin would be empty, for no result has a fourth decimal. The picture would look like a comb. It would show how the chemist rounds, and nothing about the rod.

So three rules are enough for this book.

- No bin is narrower than the last decimal of the readings.
- Try two or three widths, and shift the edges once. Believe only what stays.
- Say in the caption how wide the bins are.

What stays in our case? One hill, near 0.068 percent. It falls off on both sides within about 0.006 percent. And one result lies far out at 0.082, whatever the bins. The other result at this spot is 0.072, and Youden thinks it more likely that the chemist misread the instrument than that this one spot is rich in magnesium [@youden1984, page 43]. Nobody can check that today. Chapter 10 is about such lone values, and until then we keep this one in every sum.

::: check chk:one-hundred-analyses
1. How many of the 100 results are 0.064 percent or lower? Use the numbers in @fig:sca-dots-and-bars.
2. A scale shows whole grams. You weigh 40 eggs and draw bins of half a gram. What is wrong with the picture?
3. After 30 results @fig:sca-growing-histogram has a second hill at 0.071 percent. Give a reason not to trust it.
4. In one picture two bins are merged into one of double width, and its bar shows the sum of the two counts. Why does this mislead the eye?
:::

You have a picture of the scatter. A picture does not fit on a label, though, and two pictures are hard to compare. Can one number say how wide the hill is?
