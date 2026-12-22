---
title: From the hum to the spectrum
---

@fig:wav-tube-in-magnet goes back to the tube in the magnet. After the pulse the small magnets of a sample turn together, and the coil feels their sum. But they do not stay together. Each one feels a slightly different field at each moment, some gain a little and some lose a little, and after a second or two they point in all directions [@wikipediarelaxation2026]. The sum of the arrows is then zero, though each arrow still turns.

::: figure fig:wav-tube-in-magnet {fig=f1-10-tube-in-magnet width=1}
Three views of the signal. What you see: a tube in a coil, inside a magnet. What the nuclei do: they turn together at first, and later they point in all directions. What the symbols say: a tone with an amplitude that falls.
:::

## A tone that fades {#sec:wav-fading}

For a sample in a liquid the amplitude falls as an exponential, and for hydrogen this takes seconds [@wikipediafid2026]. We know this curve from the rate of a first-order reaction. With the time constant $\tau$, a single tone of the frequency $\nu_0$ gives the curve of @fig:wav-fading-tone:

$$ s(t) = s_0\,\mathrm{e}^{-t/\tau}\,\mathrm{e}^{\mathrm{i}2\pi\nu_0 t}. $$ {#eq:wav-fading}

::: figure fig:wav-fading-tone {fig=f1-10-fading-tone width=0.85}
A tone of 10 Hz that fades with $\tau = \qty{0.5}{s}$ (the first shadow). The dashed curve is $s_0\,\mathrm{e}^{-t/\tau}$. After one $\tau$ the height is 37 percent, after three it is 5 percent.
:::

In books on magnetic resonance this time constant is written $T_2^*$. We keep $\tau$, as in Chapter 7.

Now use the sieve. The mean over a long time is no help any more: the tone is gone after a while, and the longer you wait, the closer the mean gets to zero. So leave out the division by the time, and take the whole area under the product. Nothing gets lost, because after the hum has died the area does not grow.

::: definition def:wav-fourier (The spectrum of a hum) {lean="none: a definition, with nothing to prove"}
A signal $s(t)$ starts at $t = 0$ and dies away. Its **Fourier transform** at the frequency $\nu$ is
$$ S(\nu) = \int_0^\infty s(t)\,\mathrm{e}^{-\mathrm{i}2\pi\nu t}\,\mathrm{d}t. $$ {#eq:wav-fourier}
:::

Read it from the inside out. The signal is given. The second factor runs along at the frequency $\nu$. The integral adds up what is left. For each $\nu$ the result is one complex number, an arrow. A voltage times a time is $\mathrm{V\,s}$, or volt per hertz: $S$ says how much signal there is for each hertz of the axis. (In other chapters the letter $S$ is the entropy. The two have nothing to do with each other.)

## The line of a fading tone {#sec:wav-line}

What do we expect for one tone? If you run at exactly $\nu_0$, the arrow stands still and shrinks. The area is $s_0\tau$, the number from the fourth question of the opening. If you run at a slightly wrong pace, the arrow has time to turn a little before it has faded, and the pieces cancel in part. If your pace is far off, the arrow turns many times and nearly everything cancels. So the spectrum of one tone is a hill around $\nu_0$, and it is wide if the tone fades fast.

::: derivation der:wav-lorentz (The line of a tone that fades) {lean="none: an improper integral of a complex exponential; the library Mathlib has it"}
Put @eq:wav-fading into @eq:wav-fourier. All the powers of $\mathrm{e}$ join into one:
$$ S(\nu) = s_0\int_0^\infty \mathrm{e}^{-(1/\tau + \mathrm{i}2\pi(\nu-\nu_0))\,t}\,\mathrm{d}t. $$
The area under $\mathrm{e}^{-kt}$ from zero without an end is $1/k$. Its reason, that the slope of $\mathrm{e}^{-kt}$ is $-k$ times itself, holds for a complex $k$ too, as long as the arrow shrinks. Therefore
$$ S(\nu) = \frac{s_0}{1/\tau + \mathrm{i}2\pi(\nu-\nu_0)} = \frac{s_0\tau}{1 + \mathrm{i}x}, \qquad x = 2\pi(\nu-\nu_0)\tau. $$ {#eq:wav-line}
The number $x$ is pure. It is the angle that your pace is wrong by, in one $\tau$. To see the two parts, multiply above and below by $1 - \mathrm{i}x$:
$$ S(\nu) = s_0\tau\,\frac{1}{1+x^2} - \mathrm{i}\,s_0\tau\,\frac{x}{1+x^2}. $$ {#eq:wav-two-parts}
The real part, drawn in @fig:wav-line-shape, has its top at $x = 0$, with the height $s_0\tau$. It is at half of this height for $x = \pm 1$, which means $\nu - \nu_0 = \pm 1/(2\pi\tau)$. The full width at half height is twice this:
$$ \Delta\nu_{1/2} = \frac{1}{\pi\tau}. $$ {#eq:wav-width}
:::

::: figure fig:wav-line-shape {fig=f1-10-line-shape width=0.85}
The real part of the line for $\tau = \qty{0.5}{s}$. Its height is $s_0\tau$, and its width at half height is $1/(\pi\tau) = \qty{0.64}{Hz}$. The feet are wide: ten half widths away the line still has 1 percent of its height.
:::

The curve of @fig:wav-line-shape has the name [Lorentzian line]{.idx}. You find it wherever a swing dies away as an exponential, from a nucleus in a magnet to a molecule that sends out light.

::: example ex:wav-width (From seconds to hertz)
A hum fades with $\tau = \qty{0.5}{s}$. How wide are its lines? What changes if it fades five times faster?
$$ \frac{1}{\pi \times \qty{0.5}{s}} = \qty{0.64}{Hz}, \qquad \frac{1}{\pi \times \qty{0.1}{s}} = \qty{3.2}{Hz}. $$
In a spectrometer of 400 MHz the second width is 0.008 ppm. The lines of ethanol are 7.1 Hz apart, so in both cases you still see four of them and three. With $\tau = \qty{0.02}{s}$ the width is 16 Hz, and each group melts into one hump.
:::

Remember this as a sentence without a formula: what lasts long is sharp, and what is short is broad. It comes back in each kind of spectroscopy.

## Two parts and a phase {#sec:wav-phasing}

The spectrum is a complex number for each frequency. What are the two parts good for? @fig:wav-real-and-imaginary shows them. The real part is a clean peak. The imaginary part goes up on one side and down on the other. It is no peak, and it has long arms.

::: figure fig:wav-real-and-imaginary {fig=f1-10-real-and-imaginary width=1}
(a) The real part (solid) and the imaginary part (dashed) of one line. (b) The real part, if the tone starts with the phase 60°. It is a mixture of both curves of (a), and it leans.
:::

We assumed that the tone starts at the angle zero. If it starts with a phase $\varphi$, each reading is multiplied by $\mathrm{e}^{\mathrm{i}\varphi}$, and so is the whole spectrum. The two parts get mixed. The real part is then no longer a clean peak, as in @fig:wav-real-and-imaginary (b), and for 180° it even hangs upside down.

This happens in each real measurement, for a simple reason. The instrument cannot listen while it sends the pulse. Suppose that it starts to listen 10 µs late. In this time an arrow with 1,410 Hz has turned by $360^\circ \times 1410 \times 0.000010 = 5.1^\circ$, and one with 422 Hz by 1.5°. Each line starts with its own phase. Nothing is lost, though. The whole number is there, so the chemist, or the program, multiplies the spectrum by $\mathrm{e}^{-\mathrm{i}\varphi}$ and turns the lines upright again. With a late start the phase grows evenly along the axis, by 0.0036° for each hertz, so each frequency gets its own $\varphi$. If all tones start with the same phase, one factor does for the whole spectrum. With only the real part in the file you could not do this multiplication. The imaginary part is not a leftover. It is the reason why the peak can be repaired.

## Count the atoms {#sec:wav-area}

You might think that the height of a line tells how many nuclei are in it. But the height is $s_0\tau$, and it depends on how fast the tone fades. The area does better.

::: derivation der:wav-area (The area under a line) {lean="none: the area under 1/(1+x^2), which the library Mathlib has"}
We want the area under $s_0\tau/(1+x^2)$. With $x = 2\pi(\nu-\nu_0)\tau$, a step $\mathrm{d}\nu$ on the axis is $\mathrm{d}x/(2\pi\tau)$. So
$$ \int S_\mathrm{real}\,\mathrm{d}\nu = \frac{s_0\tau}{2\pi\tau}\int_{-\infty}^{\infty}\frac{\mathrm{d}x}{1+x^2}. $$
The time constant cancels already. For the last area look at the arrow $1 + \mathrm{i}x$. Its tip runs up the line at the distance 1 from zero. When $x$ grows by $\mathrm{d}x$, the arrow turns by $\mathrm{d}x/(1+x^2)$: only a part of the step points sideways, and the arrow is longer than 1, and both give a factor $1/\sqrt{1+x^2}$. So the area is the whole angle through which the arrow turns, from straight down to straight up. That is half a turn, $\pi$. Therefore
$$ \int S_\mathrm{real}\,\mathrm{d}\nu = \frac{s_0\tau}{2\pi\tau}\cdot\pi = \frac{s_0}{2}. $$ {#eq:wav-area}
:::

The area does not know $\tau$. In @fig:wav-area-is-start three tones start at the same height and fade at different rates. Their lines are low and wide or high and narrow, and the areas are equal. The area belongs to the *start* of the hum, when all arrows were still together. Each nucleus gave the same push then, so the areas count the nuclei.

::: figure fig:wav-area-is-start {fig=f1-10-area-is-start width=1}
Left: three tones that start at the same height and fade with 0.2, 0.4 and 0.8 s (only the amplitudes). Right: their lines. The heights are as 1 to 2 to 4, and the three areas are equal.
:::

## Read the spectrum of ethanol {#sec:wav-read}

@fig:wav-ethanol-spectrum is the whole spectrum of our hum. Two axes stand under it. The lower one has the frequency in hertz, as the calculation gives it. The other one has the shift in ppm, and it is the one that chemists print. It runs the wrong way: by convention 0 is on the right, and the numbers grow to the left. Its unit has a good reason. In ppm a line has the same place in a magnet of any strength.

::: figure fig:wav-ethanol-spectrum {fig=f1-10-ethanol-spectrum width=1}
The computed spectrum of ethanol. Upper scale: the shift in ppm, which grows to the left. Lower scale: the frequency after the fixed frequency is taken away.
:::

Most of the picture is empty. @fig:wav-ethanol-groups enlarges the two places where something is, and you can read three things from it.

*Where the groups stand* tells what is around the hydrogen atoms. The two at the carbon that holds the oxygen are at 3.645 ppm, and the three at the other carbon are at 1.175 ppm.

*The areas* count the atoms. They are as 2 to 3.

*The pattern* tells about the neighbours. A hydrogen nucleus is a small magnet with two positions, and it shifts the frequency of the nuclei on the next carbon a bit up or a bit down. The three nuclei of one group can be all up in one way, two up in three ways, one up in three ways, and all down in one way. So the group next to them is split into four lines with the areas 1 to 3 to 3 to 1. In the other direction, two neighbours make three lines, 1 to 2 to 1 [@wikipediahnmr2026]. Chapter 11 counts such ways for any number.

::: figure fig:wav-ethanol-groups {fig=f1-10-ethanol-groups width=1}
The two groups, with the same scales in both pictures. Neighbouring lines are 7.1 Hz apart, or 0.018 ppm.
:::

What is not in the picture? The sixth hydrogen atom, the one at the oxygen, has changed places with the heavy hydrogen of the water, as the opening said. We left out more. A measured spectrum has a line of the water, which still holds a little ordinary hydrogen, it has noise, and its lines are not perfectly even.

In the measured record of the database the line heights of the two groups, each added up, have the ratio 1.45, where the areas should give 1.50 [@bmse000297]. That is no contradiction. A height depends on the fading too, and the lines of the two groups need not fade equally fast.

::: check chk:from-hum-to-spectrum
1. A line has the width 1.6 Hz at half height. With which $\tau$ does its tone fade?
2. A tone fades twice as fast as before and starts at the same height. What happens to the height, the width and the area of its line?
3. A friend prints a spectrum, and all its lines point down. She plans to measure again. What do you propose?
4. The spectrum of a mixture has two lines. One has the area 6.0 and comes from three hydrogen atoms of the first compound. The other has the area 1.0 and comes from a single hydrogen atom of the second. In which ratio are the two compounds in the tube?
5. The same tube is measured in a spectrometer of 800 MHz. How far apart are the two groups of ethanol in ppm, and how far in Hz?
:::

All the areas in this section were exact, from formulas. A computer has no curve. It has a table: 16,384 readings, 208 µs apart, and then the table ends. What does it lose?
