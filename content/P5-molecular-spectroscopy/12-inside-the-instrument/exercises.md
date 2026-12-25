---
title: Problems
---

One star is one idea in a new case. Two stars need two ideas, or an idea and data. For three stars you find the way yourself, and there is a hint in the solutions. Write down a guess before you compute. A number without a source is invented. You may use these all the time: $\delta$ is the difference of the two ways, *twice* the way of the mirror; the red ruler has 15,798 waves in a centimetre; 1 cm has 10,000 µm. The gases of these problems are only numbers.

## First steps

::: exercise exr:ftr-one-millimetre {level=1 kind=computation}
The mirror moves by 1 mm.

- *(a)* How many times does the signal rise and fall for light of 667 cm⁻¹, of 2143 cm⁻¹ and of 2886 cm⁻¹?
- *(b)* The mirror needs 2 s for this millimetre. Give the three tones in hertz.
- *(c)* Which colour makes exactly 500 waves on this way?
:::

::: exercise exr:ftr-three-jobs {level=1 kind=computation}
Three people want to use the same machine.

- Ana wants to recognize a liquid. Her bands are broad, and 4 cm⁻¹ is good enough.
- Binh wants to count the teeth of a gas that stand 20 cm⁻¹ apart.
- Chi wants to separate two lines of a thin gas that are 0.10 cm⁻¹ apart.

*(a)* For each of them, compute $\delta_\text{max}$ and the way of the mirror. *(b)* How many readings does each signal have, with one for each wave of the ruler? *(c)* Whose question is too hard for a machine whose mirror moves by 2 cm at most?
:::

::: exercise exr:ftr-a-third-of-the-noise {level=1 kind=computation}
A scan takes 3 s, and its noise is 0.006.

- *(a)* How many scans bring the noise down to 0.002? How long does that take?
- *(b)* And to 0.0006?
- *(c)* You have planned 64 scans, and after 16 of them somebody needs the machine. How much louder is your spectrum than planned?
:::

::: exercise exr:ftr-every-second-wave {level=1 kind=computation}
A machine can read at *every* wave of the red ruler, at every *second* one, or twice in each wave.

- *(a)* Up to which wavenumber is its spectrum good in the three cases?
- *(b)* Which of the three is enough for the shake of an OH group near 3650 cm⁻¹?
- *(c)* How many readings does each of the three need for $\delta_\text{max}$ = 1 cm?
- *(d)* Why does nobody simply take the case with the most readings?
:::

## Two ideas

::: exercise exr:ftr-where-it-rests {level=2 kind=computation}
Two thin lines of the same brightness stand at 2100 and 2125 cm⁻¹.

- *(a)* At which $\delta$ does their common signal rest for the first time, and where is it at full height again?
- *(b)* The mirror turns around at $\delta$ = 0.10 mm. Can the spectrum show two lines?
- *(c)* Now one line is three times as bright as the other. Sketch how wide the band of @fig:ftr-gain is at its narrowest place, compared with the start.
- *(d)* Show that @fig:ftr-gain itself has this pattern. (The heights of the twins are about 3 to 1.)
:::

::: exercise exr:ftr-one-line-gone {level=2 kind=data views=true}
**A missing colour, in three views.** A gas takes one single line out of the light of a lamp. The line has the full width $\Gamma$ and the shape that meetings make. Its wave in the raw signal gets smaller with the way, like $\mathrm e^{-\pi\Gamma\delta}$.

- *(a)* Draw three pictures side by side: the spectrum with its cut, the raw signal without the gas, and the *difference* of the two raw signals. In which direction does the difference begin, up or down?
- *(b)* For a line of a gas with $\Gamma$ = 0.15 cm⁻¹, at which $\delta$ is the wave half as high as in the beginning?
- *(c)* The same for a band of a liquid with $\Gamma$ = 10 cm⁻¹. Compare it with @fig:ftr-gas-or-not.
- *(d)* How much of the wave of (b) is still there at 4.15 cm? What does the sum make of it, if the signal simply stops there?
:::

::: exercise exr:ftr-time-of-a-scan {level=2 kind=computation}
The mirror moves by 1 mm in a second. You want 0.5 cm⁻¹.

- *(a)* How far does the mirror go, and how long does one scan take?
- *(b)* How many readings must the machine take in one second?
- *(c)* You want 16 scans, and you have half a minute. How fast must the mirror be?
- *(d)* What tone does the light of 4000 cm⁻¹ make then? The detector gets weak above 2000 Hz. Which part of the spectrum suffers?
:::

::: exercise exr:ftr-the-ghost {level=2 kind=computation}
To save space, somebody keeps only every *third* reading of a raw signal, those at every third wave of the red ruler.

- *(a)* Up to which wavenumber is the new spectrum good?
- *(b)* The sample has a strong band at 2950 cm⁻¹. Where does it appear? (A wave that is read $\tilde\nu_\text{s}$ times in a centimetre looks the same at $\tilde\nu$ and at $\tilde\nu_\text{s} - \tilde\nu$.)
- *(c)* A friend sees the ghost and says: "This is carbon dioxide from the room, near 2349." What can you tell him?
- *(d)* What should the machine have in front of its detector, before one leaves out readings?
:::

::: exercise exr:ftr-weaker-lamp {level=2 kind=data}
In the morning somebody recorded the empty beam. In the afternoon the lamp has 90 percent of its brightness, at all colours alike. A band has the true absorbance 0.300, and a second one 0.100.

- *(a)* What does the machine show at the tops of the two bands, and what beside them?
- *(b)* Somebody divides the two top numbers and gets the ratio of the bands. What is the ratio, and what should it be?
- *(c)* How do you read the heights such that the lamp does not matter?
- *(d)* A glowing rod that gets *cooler* does not lose the same share at all colours. It loses more at high wavenumbers. What does the ground of the spectrum look like then?
:::

::: exercise exr:ftr-size-of-a-file {level=2 kind=estimation}
Estimate first, then compute. A reading takes 4 bytes on the disk.

- *(a)* How large is the file with the two raw signals of the opening?
- *(b)* A machine watches a gas for a whole day. It makes one scan in 10 s, at a resolution of 0.5 cm⁻¹, and stores one signal for each scan. How much is that?
- *(c)* A colleague proposes to store only the finished spectra, from 600 to 4000 cm⁻¹ with four points for each cm⁻¹. How much space does he save? Name one thing that nobody can do any more afterwards.
:::

::: exercise exr:ftr-there-and-back {level=2 kind=computation}
Light with two colours: 1250 cm⁻¹ with the height 4 and 2500 cm⁻¹ with the height 2. The signal is read at eight places, one for each µm, beginning at $\delta$ = 0.

- *(a)* Compute the eight numbers of the signal, with one decimal.
- *(b)* Go back: find the heights at 1250, 2500 and 3750 cm⁻¹ from your eight numbers.
- *(c)* A real detector also has a steady part. Add 10 to all eight numbers. What changes in (b)?
- *(d)* Now ask for 6250 cm⁻¹, and compare its trial wave with that of 3750. What do you notice?
:::

::: exercise exr:ftr-caption-without-care {level=2 kind=context}
A report says under a spectrum: "Carbon monoxide in a closed tube, 256 scans, noise 0.0002. The mirror moved by 1.25 mm. The file was filled up with zeros to ten points for each cm⁻¹, so the resolution is 0.1 cm⁻¹. The line at 2169 cm⁻¹ is 4 cm⁻¹ wide, which shows how short the time between two meetings is. The empty beam is from last week."

- *(a)* What is the true resolution?
- *(b)* What does the width of 4 cm⁻¹ belong to? How wide is such a line at normal pressure, about? (Chapter 10)
- *(c)* What do the 256 scans help, and what do they not help?
- *(d)* What do you expect near 1600 cm⁻¹, and why?
- *(e)* Write an honest caption.
:::

## Find the way yourself

::: exercise exr:ftr-shape-of-the-cut {level=3 kind=derivation}
A light has one single colour $\tilde\nu_0$. Its signal is recorded from $-\delta_\text{max}$ to $\delta_\text{max}$ and then simply stops.

- *(a)* Show that the spectrum has the shape $\dfrac{\sin z}{z}$ with $z = 2\pi u\,\delta_\text{max}$, where $u$ is the distance from $\tilde\nu_0$. You may leave out the slow wave at $-\tilde\nu_0$.
- *(b)* Where is this shape zero for the first time?
- *(c)* It has fallen to one half at $z$ = 1.896. How wide is the line, in units of $1/\delta_\text{max}$?
- *(d)* The deepest place is at $z$ = 4.493. How deep is it, compared with the top?
:::

::: exercise exr:ftr-price-of-the-soft-end {level=3 kind=derivation}
Now the same signal gets the soft end $\tfrac12 + \tfrac12\cos(\pi\delta/\delta_\text{max})$.

- *(a)* Show that the new spectrum is a mixture of three spectra with a hard end: one half of the old one, and a quarter each of two that are shifted by $1/(2\delta_\text{max})$ to the left and to the right.
- *(b)* Compute its height at $u = 0$ and at $u = 1/(2\delta_\text{max})$.
- *(c)* So how wide is the line at half height? Compare it with the hard end.
- *(d)* Why do the ears get so small? Look at the signs of the three parts.
:::

::: exercise exr:ftr-when-all-at-once-wins {level=3 kind=derivation}
A spectrum has $m$ pieces, all equally bright. In the time $T$ a piece would send $R$ photons into the detector. A slit machine looks at one piece after another, each for the time $T/m$. A mirror machine has all pieces on its detector for the whole time. Leave out all factors that are near one.

- *(a)* The noise comes from the detector and is $e\sqrt t$ after the time $t$. Compute signal divided by noise for one piece, in both machines. What does the mirror win?
- *(b)* Now the detector is perfect, and the noise is the square root of the number of photons that it has counted. Do the same.
- *(c)* How large is the gain in case (a) for a spectrum from 400 to 4000 cm⁻¹ with a resolution of 1 cm⁻¹?
- *(d)* A flame has one bright line and many faint ones. The noise comes from the light. Which machine would you take for the faint lines, and why?
:::

::: exercise exr:ftr-askew-mirror {level=3 kind=derivation}
One mirror stands a little askew. Then the difference of the ways is not the same everywhere in the beam. It goes evenly from $\delta - a$ on one side to $\delta + a$ on the other.

- *(a)* Show that the wave of the colour $\tilde\nu$ gets smaller by the factor $\dfrac{\sin z}{z}$ with $z = 2\pi\tilde\nu a$.
- *(b)* Compute the factor for $a$ = 0.5 µm at 1000, at 2886 and at 7000 cm⁻¹.
- *(c)* At which $a$ does the light of 2886 cm⁻¹ make no wave at all?
- *(d)* Does the error drop out in the ratio with the empty beam? What does it cost all the same?
- *(e)* Why is a machine of this kind much harder to build for green light, near 19,000 cm⁻¹?
:::
