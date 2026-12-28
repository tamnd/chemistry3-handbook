---
title: Two Photons, One Line
---

A camera has a lens, and the lens knows where each ray of light came from. There is no lens for photons of 511 keV. They go straight through glass. How can a ring of simple counters still find a spot as large as a pea?

## Out, and then a meeting {#sec:pet-out-and-meet}

A nucleus of fluorine-18 has one proton too many for its nine neutrons. In 97 of 100 decays it gets rid of the surplus as a *positron*, and in the other three it catches an electron [@iaealivechart2026]. The positron flies out and loses its energy in many small knocks, as each [[beta-decay|beta]] particle does. In water its way ends after 0.6 mm in the mean, and after 2.4 mm at most [@conti2016].

::: figure fig:pet-out-and-meet {fig=p10-13-out-and-meet width=1}
From the decay to the two photons. The positron goes a crooked way of less than a millimetre. Where it stops, it meets an electron. Only this last place sends the photons. The way is drawn and not measured.
:::

At the end of its way the positron meets an electron, and there are plenty of them in each molecule. The two vanish. Two photons take over what they were.

::: law law:pet-back-to-back (Two photons, back to back) {lean="none: a law of physics from the conservation of energy and momentum"}
A positron and an electron at rest become two photons. Both have the energy
$$ E = m_\mathrm{e}c^2 = \qty{511}{keV}, $$ {#eq:pet-back-to-back}
and they fly apart in opposite directions.
:::

::: derivation der:pet-back-to-back (Why two, why 511, and why opposite) {lean="none: energy and momentum of light are the physics here"}
Before, the pair is at rest. Its momentum is zero, and its energy is $2m_\mathrm{e}c^2$. After, there is only light, and a photon with the energy $E$ has the momentum $E/c$.

*Could it be one photon?* It would have a momentum of $2m_\mathrm{e}c$, and this is not zero. So no.

*Two photons* have the momentum zero if they are equal and opposite: $E_1/c = E_2/c$. So $E_1 = E_2$, and each one gets half of $2m_\mathrm{e}c^2$:
$$ E = \qty{9.109e-31}{}\ \mathrm{kg}\times (\qty{2.998e8}{}\ \mathrm{m/s})^2 = \qty{8.19e-14}{}\ \mathrm{J} = \qty{511}{keV}. $$

*Check, from the table of masses.* The electron has 0.00054858 of an atomic mass unit, and such a unit is worth 931.494 MeV. The product is 0.5110 MeV.
:::

The electron was not fully at rest, for it belonged to a molecule. So the two directions miss a straight line by a little, mostly by less than half a degree. We come back to this at the end of the section.

## A line without a lens {#sec:pet-one-line}

Now put the person into a ring of detectors. Two of them click within a few billionths of a second. Both report 511 keV. Then, most likely, both photons came from one meeting, and this meeting was *somewhere on the line between the two detectors*.

That is all that a pair can say. It does not say where on the line. But the next pair gives another line, and the next one a third. All lines from one spot cross in that spot.

::: figure fig:pet-many-lines {fig=p10-13-many-lines-one-spot width=1 interactive=many-lines-one-spot}
One spot in a ring of forty detectors after 4, 16 and 64 pairs. Four lines leave a guess. With 64 lines everybody sees where the spot is. The small red circle marks the true place. Simulated: a program chose the directions by chance.
:::

::: definition def:pet-tomography (Positron emission tomography) {lean="none: a definition, with nothing to prove"}
**Positron emission tomography**, or PET, is a way to get a picture of where a substance is in a body. The substance carries a nuclide that sends out positrons. Detectors on opposite sides count the pairs of photons, and a computer finds the places from which all the lines came.
:::

A real picture has many spots of many strengths and millions of lines. The computer looks for the map that fits all counts best. A place through which many lines run gets much, and a place that many lines avoid gets nothing. The lab at the end of this chapter lets you do it with a pencil (@lab:pet-lines-that-cross).

## Both must get out {#sec:pet-both-must-get-out}

The photons have to pass the body, and not all of them do. Water lets half of the photons of 511 keV through 7.2 cm (Chapter 5). A pair counts only if *both* get out.

::: example ex:pet-through-twenty (Through twenty centimetres)
A line runs through 20 cm of tissue. We take the tissue as water, with $\mu = 0.096\ \mathrm{cm}^{-1}$ for this energy [@nistwaterattenuation2026]. What share of the pairs gets out on both sides, if the spot is in the middle? And if it is 5 cm below the skin?

*In the middle* each photon has 10 cm to go:
$$ \mathrm{e}^{-\qty{0.096}{}\times 10}\times \mathrm{e}^{-\qty{0.096}{}\times 10} = \qty{0.383}{}\times \qty{0.383}{} = \qty{0.147}{}. $$
*Near the skin* one has 5 cm and the other 15 cm:
$$ \mathrm{e}^{-\qty{0.096}{}\times 5}\times \mathrm{e}^{-\qty{0.096}{}\times 15} = \qty{0.619}{}\times \qty{0.237}{} = \qty{0.147}{}. $$

*What it means.* It is 15 percent both times, and that is no accident. For a spot at the depth $a$ on a line of the length $L$ the two factors are $\mathrm{e}^{-\mu a}$ and $\mathrm{e}^{-\mu(L-a)}$. Their product is $\mathrm{e}^{-\mu L}$, and $a$ has gone.
:::

This is a gift. For each line there is one factor, and it does not matter where the spot was. So one can measure the factor from outside: send photons along the line and count how many come through. The X-ray picture that is taken together with the PET picture gives these numbers. Then each line gets its lost pairs back, and a spot deep in the body is not taken for a weak one.

## Which one came first? {#sec:pet-which-came-first}

If the spot is not in the middle of the line, one photon has a shorter way and arrives first. Can one use that?

::: example ex:pet-one-centimetre (One centimetre in picoseconds)
A spot lies 1 cm to the right of the middle. By how much is the right photon earlier?

Its way is 1 cm shorter, and the way of the other photon is 1 cm longer. So the difference is 2 cm of the way of light:
$$ \Delta t = \frac{2x}{c} = \frac{\qty{0.02}{m}}{\qty{2.998e8}{}\ \mathrm{m/s}} = \qty{6.7e-11}{}\ \mathrm{s} = \qty{67}{ps}. $$ {#eq:pet-which-came-first}

*Check.* Light needs 3.3 ns for one metre, and so 33 ps for one centimetre. Twice that is 67 ps.
:::

A picosecond is a millionth of a millionth of a second. The first machines of this kind in hospitals, in 2006, could tell two times apart to about 585 ps, and later ones to 300 or 500 ps [@vandenberghe2016]. Read @eq:pet-which-came-first backwards: 400 ps are 6 cm. So the clock does not find the spot, but it says on which piece of the line it was. Each line then puts its weight on 6 cm and not on the whole body, and the picture gets clear with fewer pairs.

::: figure fig:pet-which-came-first {fig=p10-13-which-came-first width=1}
The difference of the two times against the place on the line. A clock that is unsure by 400 ps leaves a stripe of 6 cm. Computed from the speed of light.
:::

## Why the picture is soft {#sec:pet-soft}

Three things make the edges soft, and none of them is a bad lens.

::: figure fig:pet-blur {fig=p10-13-three-reasons-for-blur width=1}
Three reasons for a soft picture. The positron walks away from its nucleus before it meets an electron. The two photons are not on one straight line. A detector has a width. The sizes are not drawn to scale.
:::

| Reason | How much | Can one do better? |
| :------------------------ | :---------------------- | :-------------------------------- |
| the walk of the positron | 0.6 mm in the mean for fluorine-18 [@conti2016] | another nuclide, but most of them walk farther |
| the angle of the photons | 1.9 mm for a ring of 80 cm [@shibuya2007] | a smaller ring |
| the width of a detector | about 4 mm in many machines [@vandenberghe2016] | smaller detectors, more of them |

: What makes a spot wider than it is. The second line is 0.0024 times the diameter of the ring.

So a machine for the whole body sees spots of about 4 mm or more [@conti2016]. A lump of a few thousand cells is much smaller, and the picture does not show it. *An empty picture does not say that there is nothing.*

And some lines are false. A photon can bounce off an electron on its way and arrive from a wrong side. Then the line runs beside the spot. Or two photons from two different decays arrive at the same time by chance, and the machine draws a line where nothing was. A bounced photon has less energy than 511 keV, and that gives many of them away. In a usual picture about four of ten pairs have been scattered [@shukla2006]. The program has to count what is left of them, and take it off.

::: figure fig:pet-true-or-chance {fig=p10-13-check-true-or-chance-pair width=1}
Three pairs of clicks for @chk:pet-true-or-chance. The green waves are the real ways of the photons. The dashed line is what the machine draws.
:::

::: check chk:pet-true-or-chance
1. Which of the pairs A, B and C in @fig:pet-true-or-chance is a true one? What went wrong with the other two?
2. One of the three has a photon with too little energy. Which one?
3. Somebody gives twice as much of the marked substance to a doll filled with water. What happens to the number of true pairs, and what to the number of chance pairs?
:::
