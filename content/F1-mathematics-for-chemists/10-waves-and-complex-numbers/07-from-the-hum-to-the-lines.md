---
title: From the hum to the lines
---

**A lab on paper.** The signal of this lab is computed, not measured. A program made it from two shifts and one splitting of ethanol, and the numbers are in the folder `data/F1/ethanol-hum`. You need this page, a pencil, a calculator and about an hour. You will do what the instrument does: turn arrows back, add them, and see which tone answers. One of the lines will then turn out to be in the wrong place, and you will find out which one.

## Guess first {#sec:wav-lab-guess}

The whole record has 16,384 readings. You get eight. Write down what you expect from them. Will you see that there are two groups? Will you see how many hydrogen atoms belong to each? Will the places of the lines be right?

::: lab lab:wav-ethanol (Eight readings by hand) {kind=data data=ethanol-hum}

**The numbers.** Between two readings there are 885 µs. Each reading is an arrow, given by its length and its angle. Positive angles are counted against the clock.

| $n$ | $t$ (µs) | length | angle |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 5.00 | 0° |
| 1 | 885 | 4.62 | −107° |
| 2 | 1770 | 3.58 | 148° |
| 3 | 2655 | 2.10 | 50° |
| 4 | 3540 | 0.99 | 3° |
| 5 | 4425 | 2.10 | −45° |
| 6 | 5310 | 3.53 | −143° |
| 7 | 6195 | 4.49 | 112° |

**Your work.**

1. **The window.** Calculate $1/\Delta t$ for $\Delta t = \qty{885}{µs}$. Between which two frequencies must a line appear? The record has eight readings, so it lasts $8\,\Delta t$. How far apart are the frequencies that the sieve can separate?
2. **One runner.** The runner at $-424$ Hz goes $3/8$ of a turn *with* the clock from one reading to the next. For him you turn the arrow number $n$ back, by $+135^\circ \times n$. Write the eight new angles. Take away full turns until each angle lies between $-180^\circ$ and $180^\circ$.
3. **The mean.** Find the two shadows of each turned arrow, length times cosine and length times sine. You can read both from @fig:wav-paper-circle or use the calculator. Add the eight first shadows and the eight second shadows, and divide each sum by 8. How long is the mean arrow?
4. **Another runner.** Do steps 2 and 3 for the runner at $+141$ Hz. He goes $1/8$ of a turn against the clock, so you turn the arrow $n$ by $-45^\circ \times n$.
5. **A third one.** Do it for the runner at $-282$ Hz, with $+90^\circ \times n$.
6. **Hydrogen atoms.** Divide the mean of step 5 by the mean of step 3. Which group is which?
7. **The places.** In @sec:wav-which-way the two groups were at $-422$ and at $-1410$ Hz. Compare. What has gone wrong with one of them?

:::

::: figure fig:wav-paper-circle {fig=f1-10-paper-circle width=0.8}
A circle with the radius 1 on squared paper. The marks are 5° apart, and the lines 0.1. The arrow is an example: at 28° the shadows are 0.88 and 0.47.
:::

Stop here until you have three means on your page.

## Compare {#sec:wav-lab-compare}

**The window.** One round is 1,130 Hz, so the window goes from $-565$ to $+565$ Hz. The record lasts 7.08 ms, and the frequencies of the sieve are 141 Hz apart.

**The three runners.** The turned arrows, with their first and second shadow:

| $n$ | at −424 Hz | shadows | at +141 Hz | shadows | at −282 Hz | shadows |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0° | 5.00, 0.00 | 0° | 5.00, 0.00 | 0° | 5.00, 0.00 |
| 1 | 28° | 4.08, 2.17 | −152° | −4.08, −2.17 | −17° | 4.42, −1.35 |
| 2 | 58° | 1.90, 3.04 | 58° | 1.90, 3.04 | −32° | 3.04, −1.90 |
| 3 | 95° | −0.18, 2.09 | −85° | 0.18, −2.09 | −40° | 1.61, −1.35 |
| 4 | −177° | −0.99, −0.05 | −177° | −0.99, −0.05 | 3° | 0.99, 0.05 |
| 5 | −90° | 0.00, −2.10 | 90° | 0.00, 2.10 | 45° | 1.48, 1.48 |
| 6 | −53° | 2.12, −2.82 | −53° | 2.12, −2.82 | 37° | 2.82, 2.12 |
| 7 | −23° | 4.13, −1.75 | 157° | −4.13, 1.75 | 22° | 4.16, 1.68 |
| mean | | 2.01, 0.07 | | 0.00, −0.03 | | 2.94, 0.09 |

The mean arrows have the lengths 2.01, 0.03 and 2.94. If you read the shadows from the figure, you may be off by a few hundredths. @fig:wav-lab-chains shows why the second runner gets nothing. His arrows have the same lengths as those of the first one, but they lead back to the start.

::: figure fig:wav-lab-chains {fig=f1-10-lab-chains width=1}
The eight turned arrows, tip to tail. (a) For the runner at $-424$ Hz they lead away from the start. (b) For the runner at $+141$ Hz they lead back to it.
:::

@fig:wav-lab-runners has all eight runners. Two of them get an answer, and six get nearly none.

::: figure fig:wav-lab-runners {fig=f1-10-lab-runners width=0.85}
The length of the mean arrow for the eight frequencies that the sieve of the lab can separate.
:::

**The atoms.** The ratio is $2.94/2.01 = 1.46$, close to $3/2$. So eight readings, taken in six thousandths of a second, have told you that the tones belong to three and to two hydrogen atoms. The group of three is the CH₃ and the group of two is the CH₂.

**The places.** The CH₂ is at $-424$ Hz and should be at $-422$. That is as good as steps of 141 Hz can be, and better than they deserve. The CH₃ stands at $-282$ Hz, and its true place is $-1410$. It lies outside the window. One round higher, at $-1410 + 1130 = \qty{-280}{Hz}$, it comes in again.

You knew the true place. Would you have noticed without it? Nothing in your three means looks wrong.

## A second record {#sec:wav-second-record}

Now suppose that you do *not* know the true places. @fig:wav-second-record is the spectrum of another record of the same hum, with a step of 600 µs and 32 readings. One round is now 1,667 Hz.

::: figure fig:wav-second-record {fig=f1-10-second-record width=1}
The length of the mean arrow for a record with the step 600 µs. The small marks are 20 Hz apart.
:::

Read the two high peaks. Then list for each line of the first record the places where it can come from: the reading, plus or minus 1,130 Hz, and so on. Do the same for the second record with 1,667 Hz. Look for places that stand in both lists. A line may be off by some 10 Hz, since your steps were coarse.

The peaks are at about $-423$ and $+257$ Hz. The small waves between them come from the sudden end of the record. The lists:

| line | possible places (Hz) |
| :--- | ---: |
| first record, $-424$ | −1,554, **−424**, 706, 1,836 |
| second record, $-423$ | −2,090, **−423**, 1,244 |
| first record, $-282$ | **−1,412**, −282, 848, 1,978 |
| second record, $+257$ | **−1,410**, 257, 1,924 |

One line has stayed where it was, so this place is the true one. The other line has moved, so at least one of its places was false. The lists agree only at $-1410$ Hz. A tone still further out could lie many rounds away and fit as well, but in these lists there is no other pair.

## The whole record {#sec:wav-whole-record}

Eight readings cannot show what a group looks like inside. @fig:wav-lab-groups is the spectrum of all 16,384 readings around the two places.

1. Read the places of the first and of the last line of the left group. How large is the step from line to line?
2. Read the heights of all seven lines. All lines have the same width, so here you may use heights in place of areas. What are the ratios inside each group, and between the groups?
3. Change the middle of each group into ppm. The fixed frequency lies at 4.700 ppm, and 1 ppm is 400.13 Hz.

::: figure fig:wav-lab-groups {fig=f1-10-lab-groups width=1}
The two groups of the whole record. The fine lines are 2 Hz and 0.05 units apart. As usual in this kind of spectrum, the frequency falls from left to right.
:::

On the left the outer lines are near $-411.5$ and $-432.7$ Hz. Three steps make 21.2 Hz, so one step is about 7.1 Hz, the number that went into the program. The heights are about 0.13, 0.38, 0.38 and 0.13 on the left, which is 1:3:3:1. On the right they are 0.38, 0.75 and 0.38, or 1:2:1. The sums are 1.02 and 1.51, again 2:3. The middles lie at $-422$ and $-1410.5$ Hz, and this gives $4.700 - 1.055 = 3.645$ ppm and $4.700 - 3.525 = 1.175$ ppm.

These are the two shifts of the database [@bmse000297], and it is no wonder, because the program began with them. So you have learned nothing new about ethanol. You have tested a method. It gave back what had been put in, and it also showed how it can mislead you. A chemist does this too, before trusting a new program with an unknown substance.

## If you want more {#sec:wav-lab-more}

Add the squares of the eight means in @fig:wav-lab-runners. Then square the eight lengths of the table and take their mean. (Both give 12.7. A later problem asks why.)
