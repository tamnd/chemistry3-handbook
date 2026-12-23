---
title: Spectra
---

::: figure fig:fou-opening {fig=f5-07-opening-wavy-line width=1}
The record of a detector (above) and the spectrum that a program made from it (below). Both are computed for this chapter: a lamp with a broad glow and carbon dioxide in the way of the light. The places of the two gaps are measured ones [@nistco2vib2026], and their widths are invented.
:::

Think of an infrared spectrometer, and take its lid off in your mind only. You look for the part that sorts the light: a prism, or a plate with fine grooves. There is none. You find a lamp, a few mirrors and a detector. One of the mirrors slides a few millimetres back and forth, and that is all that ever moves.

The detector writes one wavy line. In the middle stands a high burst, and to both sides ripples run out and get smaller. That is the upper curve of @fig:fou-opening. The lower one has two gaps, at 667 and at 2349 waves per centimetre, and a chemist reads them at once: carbon dioxide. Both curves come from the same 1024 numbers. The detector never saw the lower one.

So where was the spectrum? It was in the ripples, and a program took it out. On the way this program made choices: how long the record is, how often it is read, how its ends are treated, and what is done about the noise. The person at the screen seldom hears of them. After this chapter you can make each of these choices yourself, and you know what each one costs.

::: figure fig:fou-three-views {fig=f5-07-three-views-infrared width=1}
Three views of one measurement. The closed instrument. Molecules of carbon dioxide that bend and stretch, and take light out of the beam while they do it; the numbers are waves per centimetre. The record, which is all that the program gets.
:::

We begin with eight numbers and a pencil. Then come the mirror, the length and the step of a record, a soft end, and at last the noise. The programs are short, and the longest is the size of a postcard. As always in this volume, each output is printed on the page, so you can follow it all without a computer.

## Goals

After this chapter you can:

- do a transform with eight numbers by hand, and say which waves are in them;
- say what the length of a record decides, and what the step between two readings decides;
- choose a window, and name its price;
- say what a mean over many scans and a mean over neighbours do to a peak and to its noise.

## Are you ready?

1. An arrow of length 1 makes three full turns while you take eight readings, evenly spread. By which part of a turn does it move from one reading to the next?
2. What is the mean of all places of the tip, if an arrow turns once and you look at many moments spread evenly over the turn?
3. Two tones differ by 2 turns per second. How long must you listen, about, until you can tell that they are two?
4. A peak has the height $h$ and the shape of a bell of Gauss. What is its width at half height, if $\sigma$ is 4 points?

Here are the answers. In question 1 it moves by $\tfrac{3}{8}$ of a turn, or 135° (@sec:wav-turns-add). In question 2 the mean is zero, because each place has another one exactly opposite (@sec:wav-mean). In question 3 it is about half a second, one part in two (@sec:wav-length). In question 4 it is $2.355 \times 4 = 9.4$ points. The numbers of the bell are in Chapter 6.

## Predict

A wave makes 90 turns in a second. You read it 100 times in this second, evenly, and draw a smooth line through your 100 points. How many turns per second does the line on your paper have? Write down a number before you go on. The answer is in @sec:fou-looks-slow.
