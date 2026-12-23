---
title: Exercises
---

You can do all 15 problems with a pencil, a ruler and a pocket calculator, and no problem needs a computer. The numbers, the firms, the papers and the friends are invented for these problems, except for the oxygen in @exr:plt-oxygen-two-ways.

## First steps

::: exercise exr:plt-three-points {level=1 kind=computation}
The axis of time goes from 0 to 50 min, between the pixels 60 and 460. The axis of the concentration goes from 0 to 0.40 mol/L, between the pixels 320 and 20.

(a) Where do these three readings stand: 0.30 mol/L at 10 min, 0.20 mol/L at 25 min, 0.05 mol/L at 45 min?

(b) How many minutes is one pixel, and how much concentration is one pixel?

(c) A point stands 300 pixels from the left and 245 from the top. Which reading was it?
:::

::: exercise exr:plt-two-ranges {level=1 kind=computation}
Choose the ticks with @alg:plt-ticks, at most 8 of them.

(a) Volumes from 3.2 mL to 47 mL.

(b) Concentrations from 0.0012 mol/L to 0.0068 mol/L. Which unit would you write at the axis, so that the ticks are short?

(c) The pressure of the air during a quiet day, from 1013.2 hPa to 1013.9 hPa.

(d) A friend takes a step of 3 for (a): 6, 9, 12 and so on. Nothing is wrong with it. Why do you still advise against it?
:::

::: exercise exr:plt-name-the-bar {level=1 kind=computation views=true}
Twelve cups were filled from the same bottle of blue dye. The absorbance of each was measured once. The mean is 0.150 and the standard deviation is 0.010.

(a) Compute the uncertainty of the mean and the interval for 95 percent. For twelve readings the factor is 2.20.

(b) Draw two of the cups, as you see them on the table. One gave 0.140 and the other 0.160. Could you tell them apart with your eye?

(c) Draw a small box of the same size from each of the two cups, with one dot for each molecule of the dye. Let the paler one have 14 dots.

(d) Draw the mean as a point, with the line that tells how much the *cups* differ. Write the caption.

(e) Next week there will be 48 cups. Which of the three lines will be about half as long?
:::

::: exercise exr:plt-axis-label {level=1 kind=context}
These four labels stand at the axes of four plots. For each of them say what somebody could misunderstand, and write a better one.

(a) "Temp"

(b) "$c \times 10^{-3}$ (mol/L)", with ticks at 1, 2 and 3

(c) "signal", with ticks at 0.1, 0.2 and 0.3; the instrument gives the absorbance

(d) "log c", with ticks at −3, −2 and −1
:::

## One more idea

::: exercise exr:plt-inverse {level=2 kind=derivation}
A paper from 1985 has a plot, but the table is lost. You scan the page and click on the ends of the axes. 0 s is at pixel 60 and 60 s at pixel 460. The absorbance 0 is at pixel 320 and 0.25 at pixel 20.

(a) Solve @eq:plt-scale for $v$, step by step. Show that the result is again a scale, and say which are its four ends.

(b) You click on a point at pixel 333 from the left and 155 from the top. Which reading was it?

(c) Your click may be wrong by one pixel in each direction. How many digits of (b) can you write down?

(d) The axis of another plot goes from 0.001 to 1 mol/L, and the ticks 0.001, 0.01, 0.1 and 1 are equally far apart. What happens if you use your formula there, for a point in the middle of the axis?

(e) Which test would see it? Somebody has written `(hi-lo)/(v-lo)` for the share. Name one point of the axis for which the wrong rule gives the right place, and one for which it does not.
:::

::: exercise exr:plt-log-scale {level=2 kind=derivation}
Look at the axis in @fig:plt-log. It goes from 0.001 to 1 mol/L between the pixels 60 and 460.

(a) Write down the rule from a concentration $c$ to a pixel $p$. Begin with the share of the way, for the logarithms.

(b) Where does 0.02 mol/L stand, and where does 0.04 mol/L stand?

(c) Show that a factor of two has the same length everywhere on this axis. How long is it?

(d) Which concentration belongs to pixel 400?

(e) One pixel to the right is a factor. Which one? Compare it with an axis from 0 to 1 mol/L with the same 400 pixels, at 0.002 mol/L.
:::

::: exercise exr:plt-newspaper {level=2 kind=estimation}
The plot in @fig:plt-newspaper stood in an invented newspaper. The river has 24.1, 24.2, 24.5, 24.6, 24.8 and 24.9 mg of nitrate in a litre.

(a) Estimate from the picture, without the numbers, how many times higher the last bar is than the first one. Then compute it from the numbers.

(b) By how many percent did the nitrate grow from 1995 to 2023?

(c) Find three more faults of this plot.

(d) Draw the plot as it should be, in your notebook.

(e) Two bars stand for the numbers $h$ and $l$, and $h$ is the larger one. Show that the higher bar is twice as long as the other when the axis begins at $f = 2l - h$. Compute this floor for 102 and 100.
:::

::: figure fig:plt-newspaper {fig=f5-04-problem-newspaper width=0.95}
For @exr:plt-newspaper. An invented plot from an invented newspaper.
:::

::: exercise exr:plt-points-or-bars {level=2 kind=context}
Bars, points, points with a line, or no plot at all? Decide for each case, and give the reason in one sentence.

(a) The mass of nitrogen fertilizer that five countries used last year.

(b) Four yields of one reaction with an old solvent and four with a new one.

(c) The temperature of a reaction, read by a machine each second for an hour.

(d) The purity of eight samples, each before and after it was crystallized once more.

(e) The molar mass of water, 18.015 g/mol.

(f) 2000 tablets, each weighed once.
:::

::: exercise exr:plt-text-plot {level=2 kind=computation}
Read the program `text` in @sec:plt-text.

(a) What does the line with `math.Round` do, and why is it needed?

(b) What does the program print for a reading of 0.30? And for one of 0? Is there anything in the output that would warn you?

(c) A cup of tea cools. Each 5 minutes from 0 to 45 min you read 80, 70, 62, 56, 50, 46, 42, 40, 38 and 36 °C. The scale goes from 20 °C at column 0 to 80 °C at column 30. Draw the plot in text by hand, on paper with squares.

(d) By how many degrees may a star be wrong, because there are no half columns?

(e) Why did we let the axis begin at 20 °C and not at 0 °C? Is this allowed here?
:::

::: exercise exr:plt-rainbow-map {level=2 kind=context views=true}
A drop of blue dye falls into a tray with still water. After a minute somebody takes a picture from above. A program turns it into a map of the concentration in rainbow colours, as in @fig:plt-rainbow. The highest concentration is in the middle.

(a) Draw what your eye sees in the tray.

(b) Draw five small boxes along a line from the middle to the edge, with 10, 8, 5, 2 and 0 dots for the molecules of the dye. Is there a place where the number jumps?

(c) A friend looks at the map and says: "There is a ring around the drop where something special happens." Where does the ring come from? At which part of the hill in @fig:plt-rainbow is it?

(d) Give each of the five boxes a lightness between 90 and 30, in even steps with the number of the dots. Which one is the lightest?
:::

## An evening's work

::: exercise exr:plt-make-two-groups {level=3 kind=derivation}
You will make groups of readings that all have the mean 10 and the standard deviation 2.

(a) Four readings: two of them are $10 - d$, the other two are $10 + d$. Which $d$ do you need?

(b) Let $x_1, x_2, \dots, x_N$ be any list of numbers with the mean $\bar{x}$ and the standard deviation $s$, not all equal. Form the new numbers $y_i = 10 + 2\,(x_i - \bar{x})/s$. Show that they have the mean 10 and the standard deviation 2.

(c) Do this with the list 1, 2, 3, 10. Round to two decimals.

(d) Draw both groups as rings above each other, and beside them the bar that both have.

(e) What do you know about a group, then, if a paper gives only the mean and the standard deviation? Name two things that you do not know.
:::

::: exercise exr:plt-how-many-points {level=3 kind=estimation}
What was lost? A detector gives ten readings a second for 20 minutes. The plot of them is 100 mm wide and 70 mm high. A dot has a diameter of 1 mm.

(a) How many readings are there?

(b) Estimate how many dots fit into the frame side by side. Let us say that a plot can still be read if the dots cover a tenth of the frame. How many are these?

(c) How many readings fall on 1 mm of the axis of time?

(d) A friend draws only each hundredth reading, "to make it clear". A peak in the readings lasts 2 seconds. How likely is it that one of his dots falls on the peak?

(e) How wide is this peak on the paper? Propose a way to draw all readings so that a narrow peak is still seen.
:::

::: exercise exr:plt-oxygen-two-ways {level=3 kind=data}
At Mauna Loa the oxygen changed by −108.5 per meg in 1991, by −252.7 in 2000 and by −845.7 in 2025, always compared with the same old tank [@scripps2026].

(a) By how many per meg did it fall in all? How much is this in percent of the oxygen?

(b) Draw it in a window from −900 to 0 that is 300 pixels high. How many pixels does the line fall between 1991 and 2025?

(c) Somebody draws the same data on an axis for *all* the oxygen, from −1 000 000 (nothing left) to 0. How many pixels does the line fall now?

(d) Two people ask you something. One is afraid that we shall soon have nothing to breathe. The other wants to know if the loss gets faster. Which plot do you show to whom? Is one of the two a lie?

(e) Compute the fall per year before and after the year 2000, and answer the second person with numbers.
:::

::: exercise exr:plt-lightness {level=3 kind=computation}
An orange has the numbers 230, 159, 0, and a blue has the numbers 0, 114, 178.

(a) Compute the share of the light for 230 and for 159 with the rule in the listing of @sec:plt-lightness. Then compute the lightness of the orange.

(b) The shares for 114 and 178 are 0.168 and 0.445. Compute the lightness of the blue.

(c) Can you use the two for two curves in one plot, if somebody prints it in grey? Which of the two is easier to see on white paper?

(d) A friend finds grey in another way. He takes the mean of the three numbers. What does he get for full red, full green and full blue? Compare this with the lightness, 53, 88 and 32. What would his printer do to a plot with these three?

(e) Find a grey, with three equal numbers, that has nearly the lightness of dark red, 40. It is enough to say between which two numbers it lies: 80, 94, 110 or 128.
:::

::: exercise exr:plt-polite-letter {level=3 kind=context}
You are asked to judge a paper before it is printed. It has one figure with two bars, "old method" and "new method". The axis has no words, and it begins at 80. The bars end at 84 and 92, and there is a little line on each. One bar is red and one is green, and a key at the side says which is which. The caption reads: "The new method is much better ($p < 0.05$)." In the text you find that each method was used three times.

(a) List what is missing or wrong. Which of these points could change the conclusion, and which are only a matter of reading?

(b) Say how the figure should look. How many marks will be on the page?

(c) Write a letter to the authors, in eight sentences at most. Say what you ask for and why. Nobody should be hurt by it, and nobody should be able to misunderstand it.

(d) Read your letter again as if you had made the figure yourself on a late evening. Change one sentence.
:::
