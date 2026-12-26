---
title: Is twice as much twice the number?
---

A diode is an honest worker. Twice the photons, twice the current. The converter is honest too, as long as its steps are fine. So twice the light should be twice the number at the end. Then why does the phone in the opening say 255 for the bright half of the paper and 188 for the dark half?

## A phone bends its numbers {#sec:ins-phone-bends}

Nothing is broken. The number in a picture file is made for an *eye*, and not for a balance of light. The file has only the values from 0 to 255 for each colour. Our eyes see small steps well in the dark and badly in the bright. So the file spends more of its values on the dark part. Each program that writes or reads a common picture file uses the same agreed rule for this, and the rule has the name sRGB [@wikipediasrgb2026].

::: law law:ins-share-of-light (Share of light from a value) {evidence=lab:ins-stripes lean="none: a rule that people agreed on, not a law of nature"}
Let $V$ be the value in the file, from 0 to 255, and $v = V/255$. The share $L$ of the largest amount of light that the file can show is
$$ L = \left(\frac{v + \qty{0.055}{}}{\qty{1.055}{}}\right)^{\qty{2.4}{}} , $$ {#eq:ins-share}
and for the darkest values, $V \le 10$, it is $L = v/\qty{12.92}{}$.
:::

You do not have to compute this each time. A few values are enough for most questions:

| Share of light $L$ | Value $V$ | | Value $V$ | Share of light $L$ |
| ---: | ---: | --- | ---: | ---: |
| 1 % | 25 | | 50 | 0.032 |
| 5 % | 63 | | 100 | 0.127 |
| 1/8 | 99 | | 128 | 0.216 |
| 1/4 | 137 | | 186 | 0.491 |
| 1/2 | 188 | | 200 | 0.578 |
| 3/4 | 225 | | 230 | 0.791 |
| 1 | 255 | | 250 | 0.956 |

Look at the middle of the scale. The value 128 looks like half of 255, and it stands for only 22 percent of the light (@fig:ins-value-light and @fig:ins-half).

::: figure fig:ins-value-light {fig=a3-01-value-against-light width=1}
The value in a picture file against the share of light. The straight line is what an honest worker would do.
:::

::: figure fig:ins-half {fig=a3-01-half-is-not-half width=1}
Two rows of grey cards. In the upper row the light grows in equal steps. In the lower row the value grows in equal steps. Which row looks more even to you?
:::

::: example ex:ins-two-hundred (Two hundred and one hundred)
Two patches in a picture have the values 200 and 100. How many times as much light came from the first?

*Solution.* From the table: 0.578 and 0.127. The ratio is $0.578/0.127 = 4.5$.

*Check.* This is the question of the start of the chapter, and most people say "twice". In the opening the phone gave 255 and 188. The shares are 1 and 0.503, so the ratio is 1.99. There the light was twice as much, and it is so with the values too, once you ask the rule.
:::

*So a value of a picture must never be divided.* First turn it into a share of light, and then divide. This order holds for all chapters of this volume in which a phone is the detector. It is a rule for the file, by the way. A phone does more than the rule asks (@fig:ins-phone-draws), and this is why the lab of this chapter measures the curve of *your* phone.

::: figure fig:ins-phone-draws {fig=a3-01-phone-draws-what-it-likes width=1}
What a phone changes by itself before it writes the file, and what helps against each change.
:::

## Straight, bent, flat {#sec:ins-straight-bent-flat}

Phones bend on purpose. Other instruments bend because they cannot help it. Put solutions with more and more of a dye into any instrument and draw the reading against the concentration. In nearly all cases you get the same three parts (@fig:ins-roof).

::: figure fig:ins-roof {fig=a3-01-straight-part-and-roof width=1}
Reading against concentration for a model detector. First a straight part, then a bend, then a roof.
:::

In the *straight part* each new milligram adds the same. Here a calibration line may be a line. Then comes a *bend*: each new milligram adds less than the last. At the end comes the *roof*. Ever more substance goes in, and the number stays.

::: definition def:ins-sensitivity (Sensitivity) {lean="none: a definition"}
The **sensitivity** of a method is the slope of the reading against the concentration at the place where you work,
$$ b_1 = \frac{\Delta y}{\Delta c} . $$ {#eq:ins-sensitivity}
In the straight part it has one value. On the roof it is zero.
:::

In daily speech "sensitive" means "sees small amounts". Take care, for this is not the same thing. An amplifier makes the slope ten times larger, and it makes the tremble ten times larger too. The smallest amount that you can see stays where it was. What decides it is the slope *divided by the tremble*, and Chapter 3 of this volume is about this.

::: definition def:ins-dynamic-range (Dynamic range and linear range) {lean="none: a definition"}
The **dynamic range** of a detector goes from the smallest signal that it can tell from nothing to the roof. One often gives it in powers of ten. The **linear range** is the part of it in which the reading grows in a straight line.
:::

::: example ex:ins-tens (Powers of ten)
A converter has 65,536 steps. Suppose that one step is the smallest thing that you can see and all steps together are the roof. How many powers of ten is this?

*Solution.* $\log_{10} \qty{65536}{} = 4.8$. So the range has at most 4.8 powers of ten. With 1024 steps it is 3.0, and with the 256 values of a picture it is 2.4.

*Check.* In a lake one metal can be a million times as frequent as another one. This is 6 powers of ten, and none of the three converters can hold both in one reading. One must dilute, or change the gain, or measure twice.
:::

## How a roof looks in a record {#sec:ins-roof-in-record}

A roof does not say its name. The instrument gives a number, and the number is wrong. How do you catch it?

@fig:ins-real-top is a real record. A machine pushed a liquid through a tube with a detector for ultraviolet light at its end, and it wrote down the reading many times a minute [@fischer2023]. Early in the record comes a large signal. Look at its top.

::: figure fig:ins-real-top {fig=a3-01-real-flat-top width=1}
The first four minutes of a measured chromatogram, and its top drawn larger. The signal is in the units of the file.
:::

::: example ex:ins-flat-top (Fifty-one equal numbers)
In this record 51 readings in a row are exactly 3,820,516, from 2.35 to \qty{2.88}{min}. Late in the record, where nothing comes out of the tube, the readings tremble by about 11 units. What do you say about the 51?

*Solution.* A liquid that flows does not hold still to one part in four million for half a minute. When the readings tremble by 11 where nothing happens, they should tremble in a peak too. Equal numbers mean that the detector has reached its roof. The true signal went higher, and nobody knows how high.

*Check.* The same detector made four more records on that occasion. They have flat tops of 48 to 51 equal readings, near 3,820,217 to 3,820,587. The substance that the authors wanted comes at \qty{4.9}{min}, far from the roof, so their result does not suffer.
:::

*Which box has the roof?* If it were the converter, we would expect one round number of steps and the same top each time. The tops here differ a little from record to record, so we think of the detector before it. The file does not say so, and we cannot know it.

Try it yourself in @fig:ins-find-roof. As you turn up the gain, the small peak comes out of the noise and the large one loses its head. With one gain you cannot have both.

::: figure fig:ins-find-roof {fig=a3-01-find-the-roof interactive=find-the-roof width=1}
A large peak and a small one, with a roof. You choose the gain. The readout gives the height of the large peak, first the true one and then the one on the screen. A model.
:::

There is a cheap test for a roof, and it works with every instrument. **Dilute the sample to one half and read again.** In the straight part the reading for the substance falls to one half. If it falls by less, you were in the bend or on the roof.

::: check chk:is-twice-as-much-twice-the-number
1. In @fig:ins-check-straight there are eight points. Which of them may go into a calibration line?
2. One patch has the value 188 and another 137. How many times as much light came from the first one?
3. A sample gives 0.92. The same sample, diluted to one half, gives 0.71. The blank gives zero. What do you do?
4. A seller says: "This model has ten times the sensitivity." What else do you want to know?
:::

::: figure fig:ins-check-straight {fig=a3-01-check-straight-or-not width=1}
Eight solutions and their readings. For the check question.
:::
