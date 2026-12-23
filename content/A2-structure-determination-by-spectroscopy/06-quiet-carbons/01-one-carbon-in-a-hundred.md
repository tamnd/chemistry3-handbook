---
title: One Carbon in a Hundred
---

A nucleus sits in the middle of its atom, and in most of chemistry nobody asks it anything. It is heavy, it is tiny, and the electrons do all the work. In this chapter it is the witness.

## A small magnet in the middle {#sec:cnm-small-magnet}

You know that an electron has a spin, and that the spin makes it a small magnet. Some nuclei have a spin too. The proton has one, and it is of the same kind as that of the electron: in a field there are two ways to stand. The nucleus $\ce{^{13}C}$ has the same spin. The nucleus $\ce{^{12}C}$ has none, so a magnet finds nothing in it to hold on to [@wikipediacarbonnmr2026]. This is the first kind of silence. Ninety-nine carbon atoms out of a hundred can never answer, and it is nobody's fault.

What happens to the one that can? Put it into a strong field, in thought. It can stand *with* the field or *against* it, as @fig:cnm-needle shows. Against costs a little more energy. The difference is the gap $\Delta E$, and light with the right frequency can lift the nucleus over it:
$$ \Delta E = h\nu, \qquad \nu = \gamma' B. $$ {#eq:cnm-gap}
Here $B$ is the field in tesla, and $\gamma'$ is a number that belongs to the nucleus. For the proton it is 42.6 MHz for each tesla, and for $\ce{^{13}C}$ it is a quarter of that, 10.7 MHz for each tesla [@wikipediagyromagnetic2026; @wikipediacarbonnmr2026]. In books you often meet $\gamma = 2\pi\gamma'$ in its place.

::: figure fig:cnm-needle {fig=a2-06-needle-in-a-field width=1}
Two ways to stand, and the gap between them. The stronger the field, the wider the gap. The arrows are a picture for a spin of one half. Nobody has seen a nucleus as an arrow.
:::

In a common instrument the field is 9.40 T. There the protons answer at 400.2 MHz, and the carbon nuclei at 100.6 MHz. Both are radio waves. A radio station for music sends at about 100 MHz, and this is why the coil and the cables of such an instrument are shielded.

::: figure fig:cnm-gap-grows {fig=a2-06-gap-grows width=1}
The frequency of the gap against the field, for the proton and for carbon. Both lines are straight and go through zero. At each field the carbon has a quarter of the frequency of the proton. Computed from @eq:cnm-gap.
:::

The gap is small. How small? Compare it with the energy that heat gives and takes all the time at room temperature. That energy is about 15,000 times larger for the proton, and 60,000 times larger for carbon. So nearly as many nuclei stand against the field as with it.

::: example ex:cnm-few-spins (Thirty-two in a million)
*Question.* A million protons stand in a field of 9.40 T at 298 K. How many more of them stand with the field than against it?

*Way.* The two numbers follow the rule of Boltzmann (P1 names it, and P5 will explain it): their ratio is $\mathrm{e}^{-\Delta E/k_\mathrm{B}T}$. For the proton $\Delta E = h\nu = \qty{6.626e-34}{J.s} \times \qty{4.002e8}{s^{-1}} = \qty{2.65e-25}{J}$, and $k_\mathrm{B}T = \qty{4.11e-21}{J}$. The quotient is $6.45 \times 10^{-5}$. For a number so small, the surplus is half of it: $3.2 \times 10^{-5}$.

*Answer.* 32 in a million. For $\ce{^{13}C}$ the gap is a quarter, so the surplus is 8 in a million.

*What it means.* Only this surplus gives a signal. The others cancel in pairs. That is why the method needs a strong magnet and patience, and why one asks for milligrams where a mass spectrometer needs only a trace.
:::

## Push, and listen {#sec:cnm-push}

How do you ask a nucleus? The first instruments turned slowly through the frequencies and noted where something was swallowed. Today's instruments do it in another way (@fig:cnm-push). They give a short push of radio waves that has all frequencies of the range in it at once. The push tips the small magnets out of their rest. Then the sender is silent, and the coil listens. The nuclei turn round the direction of the field, each kind with its own frequency, and together they give a weak voltage in the coil that dies away [@wikipedianmr2026].

::: figure fig:cnm-push {fig=a2-06-push-and-listen width=1}
Four pictures: the push, the ringing, the computer, the lines. The ringing has two frequencies in it, and the spectrum has two lines. Computed for two invented frequencies.
:::

What the coil hears is like a bell that was struck, or like a chord on a piano. All notes sound at the same time. A computer takes the chord apart and says which notes were in it. This step is a calculation with a name, the Fourier transform (@eq:wav-fourier). The list of notes, drawn as lines, is what this chapter is about.

::: definition def:cnm-nmr-spectrum (NMR spectrum) {lean="none: a word for the result of a measurement"}
An **NMR spectrum** shows how strongly the nuclei of a sample in a magnetic field answer at each frequency. NMR stands for *nuclear magnetic resonance*.
:::

Here is the machine in five sentences. A strong magnet makes a small gap between two ways in which a nucleus can stand. A push of radio waves disturbs all nuclei of one sort at once. A coil hears them ring. A computer takes the sound apart into frequencies. Each kind of nucleus gives a line at its own place.

One push is not enough for carbon. At the same number of molecules, natural carbon answers several thousand times more weakly than protons do [@wikipediacarbonnmr2026]. So the instrument pushes and listens again and again and adds up what it hears. The signal grows with the number of times, $n$. The noise is up at one time and down at the next, and it grows only like $\sqrt n$. So the ratio of signal to noise grows like $\sqrt n$, at best [@wikipediasignalaveraging2026]. A hundred pushes make it ten times better. This is why a carbon spectrum can take a whole night.

What does the instrument look like, and why is there a line on the floor round it? The page @lab:cnm-magnet takes you into the room.

## Why it helps to be rare {#sec:cnm-rare}

One in a hundred is a nuisance for the signal. For the reading it is a gift. Neighbours that are both magnets disturb each other: each line then splits into a comb of several lines. This comb is the case of Chapter 8. But two $\ce{^{13}C}$ are hardly ever neighbours (@fig:cnm-rare). Take two carbon atoms that hold hands. The chance that the first is $\ce{^{13}C}$ is 0.0107, and for the second it is the same. For both it is $0.0107^2 = 1.1 \times 10^{-4}$, about one pair in nine thousand. So nearly every $\ce{^{13}C}$ has only silent carbon around it, and it gives one clean line.

::: figure fig:cnm-rare {fig=a2-06-two-neighbours-rare width=1}
A hundred molecules with two carbon atoms each, with chance as the painter. A dark dot is $\ce{^{13}C}$. You find it in two molecules here, and in none of them twice. Simulated, with 1.07 % for each atom.
:::

The hydrogen atoms at a carbon would split its line too, because nearly all protons are magnets. For this the instrument has a second sender. While it listens to the carbon, it keeps all protons busy with radio waves of *their* frequency, and the combs fall together into single lines [@wikipediacarbonnmr2026]. All carbon spectra in this chapter were measured like this. So a line in them has one tooth, and you can count. One warning belongs to it: the second sender is for protons only. A carbon beside fluorine keeps its comb, and then the count goes wrong.

Does this mean that a molecule with ten carbon atoms gives only one line, that of the single $\ce{^{13}C}$ in it? No, because the tube has not one molecule in it. It has something like $10^{19}$ of them. In one molecule the $\ce{^{13}C}$ sits at the first place, in another at the fifth. Together they speak for all ten places.

::: check chk:cnm-who-answers
@fig:cnm-check-who has six nuclei with their spin.

1. Which of them can answer in a magnet, and which are silent?
2. A substance has only $\ce{^{12}C}$, $\ce{^{16}O}$ and $\ce{^{1}H}$ in it. What does its carbon spectrum look like?
3. Somebody says: "The carbon spectrum shows only one percent of the molecules, so the other 99 % could be something else." What do you answer?
:::

::: figure fig:cnm-check-who {fig=a2-06-check-who-answers width=1}
For the check. Six nuclei with the spin in units of $h/2\pi$. Zero means that there is no magnet.
:::
