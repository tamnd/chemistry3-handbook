---
title: Stepping down
---

The frame has a curve and two lines, and still no tray. Now walk down the tower. How many floors do you need to get from 95 percent to 5?

## One corner, one stage {#sec:dst-corner}

Begin at the top, at the point $(x_\mathrm{D}, x_\mathrm{D})$. The vapour that leaves the first stage becomes the product, so $y_1 = x_\mathrm{D}$. Which liquid agrees with this vapour? Go *across* to the curve and read $x_1$. Which vapour passes this liquid, between floor 1 and floor 2? Go *down* to the line and read $y_2$. Then across again, and down again.

::: figure fig:dst-one-corner-one-tray {fig=t2-09-one-corner-one-tray width=1}
On the left four floors of the tower, on the right the same four on the diagram. Each corner on the curve is one floor: the liquid and the vapour that leave it. Each corner on the line is one gap between two floors: the liquid and the vapour that pass there.
:::

Put your finger on one corner in @fig:dst-one-corner-one-tray and say what it is. This is the whole art.

- *A corner on the curve* is a stage. It gives you $x_n$ and $y_n$, which leave the same floor and agree.
- *A corner on the line* is a gap. It gives you $x_n$ and $y_{n+1}$, which pass each other and obey the balance.
- *A flat piece* says how much poorer in A the liquid gets on this floor.
- *An upright piece* says how much poorer the next vapour is.

So count the corners on the *curve*. Nothing else is a stage.

## When do you change the line? {#sec:dst-change-line}

At first you step between the curve and the upper line. Below the feed the lower line counts. So you change at the feed stage. But who chooses the feed stage? You do. You look for the floor on which the feed fits best.

*The rule:* take in each step the line that is farther from the curve. As long as you are right of the meeting point, this is the upper line. The first corner on the curve that lies left of it is the feed stage. From there you step down to the lower line.

::: figure fig:dst-steps-frame-by-frame {fig=t2-09-steps-frame-by-frame width=1}
Six pictures of one drawing: the frame, the first step, three steps, the step that passes the feed, the change to the lower line, and the end. Computed for $R = 1.65$.
:::

Here are all twelve corners of our column. A computer has worked them out with the two rules of this page (@fig:dst-steps-frame-by-frame).

| Stage | $y_n$ | $x_n$ | |
| ---: | ---: | ---: | --- |
| 1 | 0.950 | 0.884 | top |
| 2 | 0.909 | 0.799 | |
| 3 | 0.856 | 0.704 | |
| 4 | 0.797 | 0.611 | |
| 5 | 0.739 | 0.531 | |
| 6 | 0.689 | 0.470 | feed |
| 7 | 0.628 | 0.403 | |
| 8 | 0.537 | 0.317 | |
| 9 | 0.417 | 0.223 | |
| 10 | 0.288 | 0.139 | |
| 11 | 0.173 | 0.077 | |
| 12 | 0.087 | 0.037 | boiler |

The twelfth corner has 3.7 percent. That is below the 5 percent that we asked for, so the last step is a bit too long. If you want to compare designs, count it as a part of a step: from 0.077 you need to get to 0.050, and the step goes to 0.037. That is $0.027/0.040 = 0.67$ of a step. So our column needs **11.7 stages**. Nobody builds seven tenths of a stage. The number only says how near you are.

The last stage is the *boiler*. Liquid runs in and vapour and liquid leave, and they agree. So a tower for 11.7 stages has 10.7 stages in its shell.

## Your hand does it {#sec:dst-hand}

::: figure fig:dst-draw-the-steps {fig=t2-09-draw-the-steps width=1 interactive=dst-draw-the-steps}
The whole drawing for our column. In the moving version you change the reflux ratio, the two purities and $\alpha$, and the steps are counted for you. The line below shows the heat for each mole of feed.
:::

Take squared paper with a side of 20 cm, so that one millimetre is half a percent. Use a sharp pencil. With this you should find 12 corners, and your corner number 3 should lie somewhere between 0.70 and 0.71. Near the two ends the steps get so small that the pencil line is as wide as the step. Then draw the corner again on a larger scale.

*What can go wrong with the hand?* You step to the wrong line below the feed. You count the corners on the line as well. Or you stop when the *vapour* has 5 percent, and not the liquid. Each time put your finger on the corner and say its name.

## A feed on the wrong floor {#sec:dst-wrong-feed}

Suppose the pipe of the feed goes to stage 10 and not to stage 6. What happens? You must stay on the upper line until stage 10. But the upper line comes nearer and nearer to the curve on the left of the meeting point. The steps shrink, and floors do nearly nothing (@fig:dst-feed-too-high-too-low).

::: figure fig:dst-feed-too-high-too-low {fig=t2-09-feed-too-high-too-low width=1}
The same two products with the feed at three places. With the feed on stage 6 the column needs 11.7 stages. With the feed on stage 5 it needs 12.2, and with the feed on stage 10 it needs 14.3. Computed for $R = 1.65$.
:::

One floor beside the best place costs little: 12.2 or 12.0 stages in place of 11.7. Four floors beside it cost nearly three stages. And if the feed comes in on stage 4 or higher, this reflux is not enough any more: the lower line lies above the curve there, and no number of floors helps.

That is why many towers have two or three pipes for the feed, one above the other. When the feed changes, one opens another pipe.

## Two engineers and a ruler {#sec:dst-history}

How did people count floors before? One had to compute floor after floor with numbers. In 1925 Warren McCabe and Ernest Thiele published seven pages with the title *Graphical Design of Fractionating Columns* [@mccabethiele1925]. Their idea is the one that you have just used. If the flows are the same on all floors, the operating line is straight. And a straight line needs a ruler and no calculation.

::: figure fig:dst-history-mccabe-thiele {fig=t2-09-history-mccabe-thiele width=1}
A drawing table of the 1920s with a ruler, a pencil and squared paper. The steps on the sheet are computed with our numbers and are no copy of the paper of 1925.
:::

Today a computer solves the balances of heat and matter for many substances on each floor. Still, people who design towers draw this picture first. It shows in one look where the floors do much and where they do nothing.

::: figure fig:dst-check-count {fig=t2-09-check-count width=1}
For the questions. A finished drawing with letters at five places.
:::

::: check chk:stepping-down
1. How many stages does the drawing in @fig:dst-check-count have? On which one does the feed come in?
2. Name the places a to e: a stage, a gap between two floors, the feed, the top product, the bottom product.
3. In the table, which two numbers give you the liquid and the vapour that pass each other between stage 3 and stage 4? Test them with the upper line.
4. A column runs with the feed on stage 8, and the best place is stage 6. Which floors do too little work, and how would you see it on two thermometers?
:::
