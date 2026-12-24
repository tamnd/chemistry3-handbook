---
title: Peaks
---

::: figure fig:pks-opening {fig=f5-06-opening-two-floors width=1}
One small peak on two screens. The readings are the same in both pictures. Only the line under the peak is different, and with it the area. The record is computed.
:::

Two people look at the same small peak. One writes down an area of 0.41, the other one 1.0. Both used the program of the instrument. Both moved the marks with the mouse until the picture looked right, and both pressed the same button. Nobody made a slip, and the readings are the same down to the last digit.

If this were a test for a poison in water, one of the two would report less than half of what the other one reports. Who drew the wrong line?

Look at @fig:pks-opening again. The peak does not stand on flat ground. It sits on the back of a much larger one that came before it. Where does the slope of the large one end, and where does the small one begin? No reading carries a label that says "I belong to the small one". Somebody has to decide, and the area comes out of the decision as much as out of the readings.

::: figure fig:pks-three-views {fig=f5-06-three-views-chromatogram width=1}
A chromatogram in three views. In the lab you see bands of colour in a column. In the world of molecules, some hold on to the grains longer than others. On paper it is a trace with an area for each substance.
:::

In this chapter you write a program that finds areas. The part that adds is short, nine lines, and you will know it by heart. The rest of the chapter is about what you must tell it: where to begin, where to end, and what lies under the peak. We take one step at a time, by hand first. In the end you apply it to a chromatogram that was measured in a laboratory in Aachen, and you will see one area grow by more than a half, while the readings stay as they are.

## Goals

After this chapter you can:

- add up an area from readings, by hand and with a program;
- say what the limits cost, in percent;
- choose a floor under a peak and give your reason for it;
- part two peaks that overlap, and know the error of the cut;
- read from a peak with a tail the numbers that are safe;
- say how many readings a peak needs, and which area is too small to mean anything.

## Are you ready?

1. A signal is read every 2 s: 0, 10, 0 mV. What is the area under it, with straight lines between the readings?
2. A peak of Gauss is 100 mV high and has the width $\sigma$ = 2 s. What is its area?
3. Why does one substance leave a column later than another one?
4. Ten readings scatter with a standard deviation of 1. How much does their mean scatter?

Here are the answers. In question 1 there are two strips of 10 mV s, so the area is 20 mV s (@sec:are-slanted-tops). In question 2 the area is $\sqrt{2\pi}\,h\sigma = 2.5066 \times 100 \times 2 = \qty{501}{mV.s}$ (@sec:are-gauss). In question 3 the late one spends more of its time on the grains, where it does not move (@ex:tlc-share-of-time). In question 4 it is $1/\sqrt{10}$, about 0.3 (@law:sca-mean-of-many).

## Predict

Two peaks have the same width, and the second one is much smaller. They overlap a little, with a valley between them. You draw a line straight down from the lowest point of the valley. Everything to the right of it counts for the small peak. Does the small one now get too much, too little, or the right amount? Write down your guess, with a reason. You find out in @sec:pks-cut.
