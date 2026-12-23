---
title: Two Magnets, One Number
---

## The same substance in another town {#sec:shi-another-magnet}

A student measures benzene in Hanoi, in a magnet where protons answer at 60 MHz. The ring gives one signal, and it is 442 Hz away from the reference. She writes to a friend in another town. The friend's laboratory has benzene of its own and a new instrument for 500 MHz, and the friend writes back: "3680 Hz."

Is one of them wrong? Is the friend's benzene not the same substance? Think about it before you read on.

Nothing is wrong. The friend's magnet is $500/60 = 8.33$ times as strong. The proton of the reference answers 8.33 times as fast, and the ring proton does, too. So the *distance* between the two also grows by 8.33, and $442 \times 8.33 = 3680$. Hertz counts turns in a second, and in a stronger field there are more of them.

## Divide by the magnet {#sec:shi-same-number}

A number that changes from town to town is a bad clue. So you divide by the frequency of the instrument:
$$ \delta = \frac{\nu - \nu_\mathrm{ref}}{\nu_0} , $$ {#eq:shi-ppm}
where $\nu$ is the frequency of the signal, $\nu_\mathrm{ref}$ that of the reference and $\nu_0$ that of the instrument. In Hanoi this is $442/60\,000\,000 = 7.36 \times 10^{-6}$, and at the friend's place $3680/500\,000\,000 = 7.36 \times 10^{-6}$. A millionth is one ppm, so both sheets say 7.36 ppm.

Why does this work? @def:shi-nuclear-shielding has the reason. The cloud answers in proportion to the field. The part that it takes away is a fixed *share*, and a share does not care about the size of the whole. If the cloud took away a fixed number of teslas, no division could help.

::: law law:shi-hertz-to-ppm (Hertz and ppm) {lean="none: a rule of units"}
At an instrument of $x$ MHz, one ppm is $x$ Hz. A distance in ppm is the same on every magnet. A distance in hertz grows with the magnet.
:::

The rule is short because "mega" and "millionth" cancel. At 60 MHz one ppm is 60 Hz, and at 500 MHz it is 500 Hz.

::: example ex:shi-two-magnets (From ppm to hertz and back)
1,4-Dimethylbenzene has signals at 7.065 and 2.308 ppm. How far from the reference are they on instruments of 60 MHz and of 500 MHz?

At 60 MHz: $7.065 \times 60 = 423.9$ Hz and $2.308 \times 60 = 138.5$ Hz.

At 500 MHz: $7.065 \times 500 = 3532.5$ Hz and $2.308 \times 500 = 1154$ Hz.

Now go the other way. Somebody reads a signal at 1428 Hz on an instrument of 400 MHz. Then $\delta = 1428/400 = 3.57$ ppm. Test your result with the size of the sheet: nearly all protons lie between 0 and 12 ppm, so on this instrument an answer above about 5000 Hz would be suspicious.
:::

::: figure fig:shi-sixty-and-five-hundred {fig=a2-07-sixty-and-five-hundred width=1}
1,4-Dimethylbenzene on two magnets. On the axis in hertz the signals run away from zero when the magnet gets stronger. On the axis in ppm nothing has moved. Drawn from the shifts of record 834 of the BMRB, by Francisca Jofre, Mark Anderson and John Markley [@bmrb2026]; the width of the lines is invented.
:::

## Then why buy a bigger magnet? {#sec:shi-bigger-magnet}

If ppm is the same everywhere, a magnet for 60 MHz should do. It costs far less, and it fits on a bench. What do you get for the money?

Look at a real molecule. Linoleic acid is a fatty acid from plant oils. Between 3.0 and 1.7 ppm it has three signals: at 2.77, at 2.35 and at 2.05 ppm. Each is a little comb of lines. Why a signal has several lines is the case of Chapter 8. Here you need only one fact about combs: the gaps in a comb have a fixed size in *hertz*. They come from the neighbours in the molecule, and no magnet stretches them.

So compare. The signals at 2.35 and at 2.05 ppm are 0.30 ppm apart. At 500 MHz this is 149 Hz, and at 60 MHz it is 18 Hz. The combs are about 15 Hz and 21 Hz wide on *both* instruments. At 500 MHz there is an empty road between them. At 60 MHz one comb begins where the other one ends.

::: figure fig:shi-why-a-big-magnet {fig=a2-07-why-a-big-magnet width=1}
Three signals of linoleic acid on two magnets. The combs are equally wide in hertz, so on the axis in ppm they are broad at 60 MHz and narrow at 500 MHz. Computed from the shifts of record 604 of the BMRB, by Francisca Jofre, Mark Anderson and John Markley [@bmrb2026], with gaps of 7.0 and 7.5 Hz.
:::

::: law law:shi-magnet-separates (What a stronger magnet does) {lean="none: a comparison of two units"}
A stronger magnet does not change the shift. It moves two *signals* apart in hertz and leaves the inside of each comb as it is, so signals that lay on each other can come apart.
:::

There is a second gain. In a stronger field the instrument also gets a stronger voltage from the same sample, so it needs less substance or less time. How the magnet and the coil do their work is told in A3.

A list of signals without the frequency of the instrument is still worth something, because the shifts are in ppm. A list of *hertz* without it is worth nothing. When you write a record, write both the solvent and the frequency. The solvent has its reason in @sec:shi-other-room.

::: check chk:shi-two-towns
1. A signal stands 1810 Hz from the reference at 500 MHz. Where does it stand in ppm? How many hertz is it away at 60 MHz?
2. Two signals are 0.05 ppm apart. Each is 9 Hz wide. Do they touch at 60 MHz? And at 500 MHz?
3. A friend says: "In my new magnet all my protons are less shielded, because the numbers in hertz are larger." What do you answer?
:::
