---
title: Waves and Complex Numbers
---

::: figure fig:wav-hum {fig=f1-10-hum width=1}
The signal of ethanol in a strong magnet, computed for this chapter. (a) The whole record of 3.4 s. (b) Its first 20 ms. Only the shape matters here, so the voltage has no unit.
:::

A thin glass tube with a little ethanol in heavy water stands in the middle of a strong magnet. The nucleus of each hydrogen atom is a small magnet too. A short pulse of radio waves tips the small magnets over. After the pulse they turn around the direction of the strong magnet, 400 million times in a second, and a coil around the tube picks up a voltage from them [@ernst1992; @wikipediafid2026]. The instrument takes a fixed frequency away, and what is left is so slow that you could send it to a loudspeaker. You would hear two tones at once, one of 422 swings in a second and one of 1,410, and they would fade away in two or three seconds.

@fig:wav-hum shows this fading hum. It is not a measurement. We computed it, with 16,384 readings in 3.4 s, from the numbers that a database lists for ethanol [@bmse000297]. How fast it fades is our choice.

Does anything in this curve look like a molecule? Yet a chemist puts it through one calculation, and out comes @fig:wav-hum-to-lines: a group of four sharp lines and a group of three, and between them long stretches of nothing. The group of three belongs to the three hydrogen atoms at one carbon of ethanol, the group of four to the two hydrogen atoms at the other. Ethanol has a sixth hydrogen atom, at its oxygen. Heavy water contains deuterium, the heavy kind of hydrogen, and the sixth atom changes places with it. So it gives no line of its own [@wikipediahnmr2026].

::: figure fig:wav-hum-to-lines {fig=f1-10-hum-to-lines width=1}
The same numbers twice. Left: the hum, against the time. Right: what the calculation of this chapter makes of it, against the frequency. The gap in the axis is empty.
:::

There is one coil and one voltage. How do seven lines come out of it? Take a vote:

1. The instrument has listened seven times, each time for another tone.
2. All seven tones are in the voltage at the same time, and the calculation takes them apart.
3. The calculation puts the lines there. Another calculation would give other lines.

@sec:a-sum-of-tones can tell the three apart.

The calculation uses a number that people have called *imaginary* for nearly four hundred years. The name was meant to put it down [@wikipediaimaginary2026], and it still frightens readers. In this chapter it is a quarter turn. You can do it with a sheet of paper on the table, and nothing about it is less real than a turn of the paper.

## Goals

After this chapter you can:

- read the amplitude, the frequency and the phase of a tone from a graph, and find a small difference between two frequencies from a slow beat;
- calculate with arrows that turn, and add two waves by adding two arrows;
- take a sum of tones apart, one tone at a time;
- say what the line of a fading tone looks like, and how wide it is;
- say what the length of a record and the time between two readings allow, and where a tone appears that is too fast.

## Are you ready?

1. For which angles between 0° and 360° is the cosine zero, and for which is it $-1$?
2. A full turn is 360°. How much is it in radians? Volume math3:S19, Chapter 6, has the radian.
3. What is the slope of $\mathrm{e}^{kt}$ against $t$? @sec:the-rules has it.
4. The curve $2\,\mathrm{e}^{-t/\tau}$ starts at 2 and falls towards zero. What is the whole area under it? @sec:endless-ranges-and-means has the area without an end.
5. An arrow goes 3 to the right and 2 up. How long is it?

The answers are 90° and 270° for zero, 180° for $-1$; $2\pi$, about 6.283; $k\,\mathrm{e}^{kt}$; $2\tau$; $\sqrt{13}$, about 3.61.

## Predict

The same hum is recorded twice. One record is 1 s long, and the other stops after 0.1 s. Both go through the same calculation. In which spectrum are the lines narrower, or are they equal? Write down your answer with a reason. @sec:points-in-time has both spectra.
