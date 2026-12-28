---
title: How Much, and How Sure
---

A name is half of the answer. "There is ammonia in it" can mean a full bottle or one molecule in a million. So the second half of a report is a number, and with the number comes a doubt.

## From an area to an amount {#sec:unk-area}

Chapter 5 has shown that the *area* of a line in the absorbance goes in step with the number of molecules in the beam, and that the height does not always do so (@sec:hcl-area). So one takes tubes with known amounts of the gas, measures the area of one line each time, and draws a line through the points. Then one goes with the area of the unknown to this line and reads the amount below it.

::: figure fig:unk-area {fig=p5-14-area-to-amount width=1}
Five known amounts and one unknown. The numbers are invented, as the open rings show.
:::

In the figure the slope is 0.0502 for each unit. The unknown has the area 0.264, so its amount is
$$ n = \frac{\qty{0.264}{}}{\qty{0.0502}{}} = \qty{5.3}{}\ \text{units}. $$

Three things have to be the same for the known tubes and for the unknown: the line, the way of the light, and the pressure and temperature. If the unknown is hot and the known ones are cold, the molecules sit on other levels, and one and the same amount gives another area for this line. This is a trap for warm gases, and one problem of this chapter is about it (@exr:unk-warm-gas).

And the area of the unknown should lie *between* the known ones. Outside of them the line in the figure is a hope. For a strong line it bends, because the middle is full.

## The smallest amount that shows {#sec:unk-smallest}

Now the other end. The amount gets smaller and smaller. When does the line disappear?

It does not disappear at once. It sinks into the noise, and for a while you see it on some days and on others not (@fig:unk-smallest).

::: figure fig:unk-smallest {fig=p5-14-smallest-visible width=1 interactive=smallest-visible}
One line at half the limit, at the limit and at twice the limit. The dashed line stands at three times the noise. Calculated, with invented noise.
:::

On a screen you can change the height of the line and the number of measurements, and watch when the line comes out.

First one needs a number for the noise. Go to a place with no line and measure there many times, exactly as you would measure a line. The values scatter around zero. Their standard deviation is $s_0$. Then one agrees on a border: only what is larger than $3s_0$ counts as seen. Noise with no line in it passes this border only about once in a thousand tries.

::: definition def:unk-smallest-visible-amount (The smallest visible amount) {lean="none: a definition"}
The smallest visible amount is the amount whose signal is three times the scatter of an empty measurement:
$$ n_\text{min} = \frac{3s_0}{b} , $$ {#eq:unk-smallest}
where $s_0$ is the standard deviation of the empty measurement and $b$ the slope of the line through the known amounts.
:::

This is the detection limit that A1 Chapter 11 gives to every kind of measurement. If you have not read it, nothing is lost: the formula above is all of it that we need.

But look at the figure once more, at the middle panel. The amount is exactly at the limit, and still the line is found in only 50 of 100 tries. Why? The signal is three times the noise in the mean. In one half of the tries the noise pushes it up, and in the other half down, below the border. So "the limit" is not the amount that you surely see. *It is the amount that you see every second time.* At twice the limit it was found in all of 100 tries, and at half of it in 7.

So a careful person who says "less than" thinks about which number to take. We take the limit itself, as most reports do, and we say so.

::: example ex:unk-less-than (Not found, and less than)
In bottle B there are the needles of ammonia. Somebody asks: is there also carbon monoxide in it? Strip B ends at 1212, so somebody has to measure again. Then you look at 2103, where a strong tooth of carbon monoxide would stand, and see nothing but noise. The scatter of the area there is $s_0$ = 0.002. The slope for this tooth is 0.0502 for each unit. (The noise and the slope are invented.)

*A guess.* One hundredth of the amounts that we had in the calibration?

*The sum.* With @eq:unk-smallest
$$ n_\text{min} = \frac{3 \times \qty{0.002}{}}{\qty{0.0502}{}} = \qty{0.12}{}\ \text{units}. $$

*What this means:* the report says "carbon monoxide: not found, and less than 0.12 units (line at 2103 cm⁻¹, three times the noise)". It does not say "no carbon monoxide". And it does *not* say that somebody could breathe this gas. A strip from a book is not a detector, and a small number in a sum is not a safe one.
:::

How could one see less? The formula has two handles. The slope $b$ grows with the way of the light: twice the tube gives twice the area. The noise $s_0$ falls when one measures again and again and takes the mean, with the root of the number of tries (@law:ftr-root-of-the-scans). Ten metres instead of one gain a factor of ten. Ten measurements instead of one gain only a factor of 3.2. So a person who hunts small amounts folds the light between mirrors first and waits second.

## The honest sentence {#sec:unk-honest-sentence}

"It is not there" is a sentence about the world. "I did not find it" is a sentence about you. The third sentence is the good one: "I did not find it, and I would have found more than this."

::: figure fig:unk-honest {fig=p5-14-honest-sentence width=1}
Four ways to write that a line was not seen. Drawn.
:::

Only the last way tells the next person what to do. She can go to the same line, measure with less noise, and find 0.05 units. Then both reports are right. With "it is not there" one of the two would have to be wrong.

It is the same with the amount. "5.3" is not enough. How well do the five known points lie on their line? How well can the area of the unknown be read? In the figure the points miss the line by about 0.003, and that is 0.06 units. So one writes 5.3 and not 5.2590. How one makes a proper doubt out of the scatter is told in A1.

## The report on one page {#sec:unk-report}

Now everything comes on one page. The page has seven fields, and they stand in the order of the work.

::: figure fig:unk-report {fig=p5-14-report-on-one-page width=1}
The report for bottle A. Seven fields, and the last one says what we do not know. Drawn.
:::

1. **Measured.** What, with which light, from where to where, by whom and when.
2. **Good?** Floor, noise, bottom.
3. **Seen.** Places, teeth, needles. No name yet.
4. **Suspects.** All of them, also those that you do not like.
5. **Two witnesses.** For the name that is left.
6. **It is not.** Which suspects are out, and which observation threw them out.
7. **Not known.** The amount if you did not measure it, the pieces of the spectrum that you did not see, and the gases to which this light is blind.

Give the page to somebody who has only the strip. If this person can go the same way and can say at each step "yes, I see it too" or "no, here I see something else", then the report is good. It is good even when the name is wrong. For then somebody will find the mistake.

The seventh field looks weak, and people like to leave it out. Leave out anything else first. It protects the reader, and one day it protects you.
