---
title: The Tremble of Things
---

The rain is only the first cause, and the only one that no money can remove. A real record has more in its fur. If you know which box a trembling comes from, you know what to do about it (@fig:noi-boxes).

::: figure fig:noi-boxes {fig=a3-02-noise-in-each-box width=1}
Each of the five boxes adds its own trembling. The words under a box say what trembles there, and the last line says what helps.
:::

## A current is rain too {#sec:noi-current}

Most detectors do not count. They give a current. But a current is a rain of electrons, and a small one is a light rain. One nanoampere is $6.2\times 10^{9}$ electrons in a second.

How much a current trembles depends on how long you look at it. The electronics behind a detector lets slow changes pass and holds fast ones back. The width $\Delta f$ of the band that it lets pass is given in hertz. A narrow band is a long look: with a band of 1 Hz, the instrument takes the mean of about half a second. The root law for the electrons of this half second can be written as

$$ s_I = \sqrt{2\,q\,I\,\Delta f}, $$ {#eq:noi-shot}

where $q$ is the charge of one electron, $1.602\times 10^{-19}$ C [@wikipediashotnoise2026].

::: example ex:noi-nanoampere (One nanoampere)
How much does a current of 1 nA tremble, if it is read in a band of 1 Hz?

By the formula it is $\sqrt{2 \times 1.602\times 10^{-19} \times 10^{-9} \times 1} = 1.8\times 10^{-14}$ A, or 0.018 pA.

The second way is counting. In half a second $3.1\times 10^{9}$ electrons arrive. The root is 56,000. That is a share of $1.8\times 10^{-5}$, and this share of 1 nA is again 0.018 pA.

*What this means:* the current is steady to 18 parts in a million. With one hundredth of the light it would be 10 pA, and the share would be ten times as large.
:::

## Rain without a cloud {#sec:noi-dark}

Shut the lamp off and close the lid. The detector still gives a small current. Heat shakes the crystal, and now and then it throws an electron loose, as a photon would do. This is the **dark current** [@wikipediadarkcurrent2026].

You can read it once with the lamp off and subtract it. *Is it gone then?* Only its mean is gone. The dark electrons are a rain as well. If 900 of them come in each reading, they come as 870 and as 930, and this trembling of $\sqrt{900} = 30$ stays in the result after the subtraction.

What helps is cold. Fewer electrons are shaken loose, so there is less to subtract, and less trembles (@fig:noi-dark-cold). This is why the camera of a telescope is cooled.

::: figure fig:noi-dark-cold {fig=a3-02-dark-current-with-heat width=1}
A model of the dark current of a detector at 20 °C and at −20 °C. One dot is one reading in the dark. The cooled detector has a lower mean and a smaller scatter. The numbers are invented for 20 °C and computed from there for the gap of silicon.
:::

## The wire is warm {#sec:noi-warm-wire}

A detector is connected with a resistor, and the voltage on this resistor is what the instrument reads. Take the detector away. Now no current flows, and the voltage should be zero. It is zero only in the mean. The electrons in the wire have the heat of the room, and they run about in it like gas molecules in a box. For a moment a few more are at the left end than at the right end, and then it is the other way round (@fig:noi-warm-wire).

::: figure fig:noi-warm-wire {fig=a3-02-electrons-in-a-warm-wire width=1}
Two moments in a warm resistor. The count of the electrons in each half trembles, so the voltage between the ends jumps about zero. A drawing, with far too few electrons.
:::

John B. Johnson measured this trembling at Bell Labs, and Harry Nyquist found the formula for it [@johnson1928; @nyquist1928; @wikipediajohnsonnoise2026]:

$$ s_V = \sqrt{4\,k_\mathrm{B}\,T\,R\,\Delta f}. $$ {#eq:noi-warm}

Here $k_\mathrm{B}$ is the constant of Boltzmann, $T$ is the temperature in kelvin and $R$ is the resistance. No property of the material stands in it. A resistor of coal and one of metal make the same noise.

::: example ex:noi-warm-resistor (A warm resistor)
A resistor of 1 MΩ stands in a room at 25 °C. What does it give in a band of 1 Hz?

$$ s_V = \sqrt{4 \times \qty{1.381}{}\times 10^{-23} \times 298 \times 10^{6} \times 1} = \qty{1.3}{}\times 10^{-7}\ \mathrm{V} = \qty{0.13}{}\ \text{µV}. $$

By Ohm's law this looks like a current of 0.13 µV divided by 1 MΩ, which is 0.13 pA.

*What this means:* compare it with the nanoampere of @ex:noi-nanoampere. The rain of its electrons makes 0.018 pA, and the warm resistor makes seven times as much. With little light the wire is louder than the rain. The two are equal when the current makes a voltage of 51 mV on the resistor, and that is 51 nA here.
:::

The formula also shows the ways out. Cold helps, but slowly: at 77 K, the temperature of liquid nitrogen, half of the noise is still there. A narrow band helps, which means a longer look. And in a photomultiplier, the detector of Chapter 1 that turns one electron into a million, the signal gets large *before* it meets the resistor.

## Three records {#sec:noi-three-records}

Shot noise and the noise of a warm wire have one thing in common. Each moment knows nothing of the moment before. The next reading is as likely to be higher as to be lower. Such noise is called *white*, because all frequencies are in it equally, like all colours in white light.

Not all noise is like this. Look at the three lines of @fig:noi-three-records. They tremble by the same amount from top to bottom of the page.

::: figure fig:noi-three-records {fig=a3-02-three-records width=1}
Three records of one empty cup. Top: white noise. Middle: slow noise. Bottom: a drift with a little white noise on it. The standard deviation of all three is the same. Simulated.
:::

- **White noise.** It has no memory. The mean of the left half and the mean of the right half are nearly equal.
- **Slow noise.** It has a memory. A reading that is high has high neighbours. Its other name is **flicker noise**. Nearly all electronics has it, and it gets larger the slower you look [@wikipediaflickernoise2026]. A lamp does the same: its light swells and sinks a little, for minutes.
- **Drift.** The whole line walks in one direction. A lamp warms up, a room cools down, a liquid evaporates. We come back to it in @sec:noi-drift.

*Could you tell the three apart from the standard deviation?* No. It is the same number for all three. You have to look at the record, in the order in which the readings came.

## The hum of the wall {#sec:noi-mains}

There is a fourth kind, and it is no chance at all. The current from the wall socket swings 50 times in a second, and in some countries 60 times. Each cable in the room sends a little of this swing into the wires of the instrument (@fig:noi-mains).

::: figure fig:noi-mains {fig=a3-02-mains-in-the-signal width=1}
A wave of 50 Hz on a level line. In 20 milliseconds the wave goes up and down once, and its mean over this time is zero. A model.
:::

It has a weakness: it is regular. Take the mean over one full wave, 20 ms, and it cancels to nothing. Over 10 ms, when only the upper half of the wave is in it, up to 64 percent of its height stays. So more is not always better. Over 30 ms up to 21 percent comes back. Many instruments take 100 ms. This is five waves of 50 Hz and also six waves of 60 Hz, so one instrument suits all countries.

If you sort the trembling by its frequency, you see all kinds in one picture (@fig:noi-by-frequency). At the left, where it is slow, the flicker noise climbs. Far to the right only the level floor of the white noise is left. The hum of the wall stands as a thin needle at 50 Hz. How one takes a record apart into frequencies is told in volume N8 of Mathematics 3.0.

::: figure fig:noi-by-frequency {fig=a3-02-noise-by-frequency width=1}
The noise by its frequency, on axes in powers of ten. Slow noise climbs to the left, white noise is a level floor, and the mains is a needle. A quiet place to measure is on the floor, to the right of the slope and away from the needle. A model.
:::

::: check chk:noi-which-noise
@fig:noi-check-which shows four records, A to D. The sources were: a drop of the room temperature after sunset, few photons, a cable that lies beside the detector, and a lamp that flickers slowly.

1. Which record belongs to which source?
2. For which of the four does a closed door help, and for which one a brighter lamp?
3. One of the four can be removed fully by the right choice of the time of a reading. Which one?
:::

::: figure fig:noi-check-which {fig=a3-02-check-which-noise width=1}
For @chk:noi-which-noise. Simulated.
:::
