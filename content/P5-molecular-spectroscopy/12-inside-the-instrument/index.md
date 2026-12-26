---
title: Inside the Instrument
---

::: figure fig:ftr-opening {fig=p5-12-opening-raw-signal width=1}
This is what a machine for infrared light writes down when hydrogen chloride stands in its beam. The upper line is the whole signal, and in the lower one the same signal is enlarged a thousand times. Calculated from the measured places of the lines [@plyler1960, Table 9] and from a glowing rod. No machine wrote it.
:::

In Chapter 5 you read the band of hydrogen chloride: two rows of thin lines, a gap in the middle, and a small twin beside each line. You measured a bond with it. (The gas bites the eyes and the lungs. In this chapter it is only numbers.)

Now look at the figure. That is the same gas in the same light. But this time you see what the detector sees, before any computer has touched it. There is one high spike. Beside it the line lies nearly flat, and only when we enlarge it a thousand times do you see small, untidy waves. Where are the lines? Where are the twins? Nothing in it looks like a spectrum.

And yet *everything* is in there. Each line of the band, each twin, their places to a hundredth of a wavenumber: all of it is in these small waves. The machine has not measured a spectrum at all. It has measured this, and a sum did the rest.

The machine itself is almost too simple. It has a glowing rod, a plate that splits the light in two, two mirrors, and one detector. The detector cannot tell one colour from another. It only says how much light there is, of all colours together. One of the mirrors moves by about two centimetres. That is all that happens. How does a spectrum with sixty thousand points come out of that?

You have a part of the answer already. In F1 Chapter 10 you took a hum apart into its tones, with nothing but a multiplication and a sum (@def:wav-fourier). F5 Chapter 7 taught a computer to do it. What is missing is the middle piece: who turns the light, which swings far too fast for any detector, into a hum that one can write down? A mirror does. This chapter is about that mirror. How far it goes decides how fine your spectrum is, and how often it goes decides how much you can trust it.

## Goals

After this chapter you can:

- say what a single colour becomes when the mirror moves;
- take a signal of three colours apart by hand;
- say how far the mirror must go to separate two lines that stand close together;
- say how many scans you need for a given noise;
- judge a spectrum from its settings, and find out what went wrong with it.

## Are you ready?

1. A tone of 5 Hz and a tone of 6 Hz begin in step. After what time are they in step again? (@sec:wav-beats)
2. You multiply a record of 100 full turns with a cosine that makes 101 turns in the same time, and you add up the products. About what comes out? (@sec:wav-mean)
3. One wave in a centimetre is 1 cm⁻¹. How long is one wave of light with 2000 cm⁻¹?
4. Which two reasons can make a line of a gas wider than 0.01 cm⁻¹ at normal pressure? (Chapter 10)

The answers are: after 1 s, one divided by the difference; nearly zero, because the products cancel; 5 µm; the meetings of the molecules, and a machine that is not sharp. If the second answer came as a surprise, read @sec:wav-mean once more. The whole third section of this chapter is that one idea.

## Predict

The lines of a gas stand like the teeth of a comb. In one gas the teeth are 4 cm⁻¹ apart, in another one only 2 cm⁻¹. For the second gas, must the mirror go *twice as far*, *half as far*, or as far as before but *more slowly*?

Write down your answer and one sentence that defends it. @sec:ftr-out-of-step has ours.
