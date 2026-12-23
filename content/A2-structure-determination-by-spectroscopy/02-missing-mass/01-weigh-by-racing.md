---
title: Weigh by Racing
---

## Knock one electron out {#sec:mas-ionise}

Think of three runners in the dark. You cannot see how heavy they are. But you know that somebody gave each of them exactly the same energy, and you hear when each one arrives. The light one comes first. If you have a good watch, you can compute the mass of each runner from the time.

Molecules can be weighed in this way, and there is one difficulty at the start. How do you give a molecule a push? A voltage pushes charges, and a molecule has none.

So the first step is a small act of violence. A little of the substance goes into an almost empty chamber, as a gas. A hot wire sends electrons across it, and a voltage of 70 V has made them fast. When such an electron passes close to a molecule or goes through it, it can knock another electron out:

$$ \ce{M + e^- -> M^{.+} + 2 e^-} . $$ {#eq:mas-ionise}

The M stands for any molecule. The plus is the charge that is now missing its partner. The dot says that one electron has no partner: the molecule had its electrons in pairs, and one was taken from a pair.

::: figure fig:mas-from-gas-to-ion {fig=a2-02-from-gas-to-ion width=1}
In the ion source. Most molecules are never hit. One has lost an electron and is still whole. Another one broke after the hit: one piece has the charge, and the other piece has none.
:::

::: definition def:mas-molecular-ion (Molecular ion) {lean="none: a name for a particle"}
The **molecular ion** is the whole molecule without one electron. Its sign is $\ce{M^{.+}}$.
:::

A hit is rare. Only about one molecule of a thousand becomes an ion [@wikipediaelectronionization2026], and the pumps take away the rest. It is also rough. The electrons bring 70 eV each. To pull one electron out of a molecule of propane takes 10.9 eV [@nistwebbook2026f], and other molecules are not far from it. The ion does not get all of the 70 eV, but often it gets more than it needs. A single bond between two carbon atoms holds with about 350 kJ/mol, which is 3.6 eV for one bond. So many ions fall apart before they have left the chamber. Propane, for example, can do this:

$$ \ce{C3H8^{.+} -> C2H5^+ + CH3^.} . $$ {#eq:mas-propane-breaks}

One piece keeps the charge. The other piece is a radical without a charge, and no voltage will ever push it. Remember this for later: *of each break the instrument sees one half*.

@fig:mas-three-views puts the whole idea on one page: what the screen shows, what the particles do, and what the formula says.

::: figure fig:mas-three-views {fig=a2-02-three-views-weighing width=1}
Weighing by a race in three views. The peak on the screen, the ions on their way, and the energy that each of them got.
:::

## The same push for all {#sec:mas-push}

Behind the chamber waits a voltage $U$ of some thousand volts. An ion with the charge $ze$ gets the energy $zeU$ from it, and it does not matter whether the ion is heavy or light. All of this energy becomes motion:

$$ \tfrac{1}{2}\,m v^2 = z e U . $$ {#eq:mas-energy}

You know this kind of sum from the ray that bends (@sec:nuc-push-from-the-side). Solve it for the speed, and then let the ion fly through an empty tube of the length $L$, where nothing pushes it any more. It needs the time

$$ t = \frac{L}{v} = L\,\sqrt{\frac{m}{2zeU}} . $$ {#eq:mas-time}

Look at the root. The energy is the same for all, so an ion with four times the mass is half as fast and needs twice the time. The length and the voltage belong to the instrument. The only thing that belongs to the ion is $m/z$, the mass divided by the number of charges. In this book the mass in $m/z$ is counted in u, so $m/z$ is a plain number.

::: example ex:mas-the-race (Four ions on one metre)
Four ions with one charge have the masses 43 u, 44 u, 45 u and 58 u. They get a push of 3000 V and fly over 1.000 m. When do they arrive?

One u is $1.6605 \times 10^{-27}$ kg, and the charge is $1.6022 \times 10^{-19}$ C. For 44 u, @eq:mas-energy gives
$$ v = \sqrt{\frac{2 \times 1.6022\times10^{-19} \times 3000}{44 \times 1.6605\times10^{-27}}} = 1.147 \times 10^{5}\ \text{m/s} . $$
This is 115 km in one second. The metre takes 8.72 µs.

For the others you need no new sum. The time goes with the root of the mass, so 45 u needs $8.72 \times \sqrt{45/44} = 8.82$ µs. In the same way 43 u needs 8.62 µs and 58 u needs 10.01 µs.

Between 44 and 45 lies a tenth of a microsecond. That sounds short, and for a fast electronic clock it is a long time.
:::

::: figure fig:mas-the-race {fig=a2-02-the-race width=1 interactive=the-race}
Four ions leave at the same moment with the same energy. Read along a horizontal line: who is where at which time? Computed for 1 m and 3000 V. On the screen you can move the voltage.
:::

Turn @eq:mas-time round, and the clock becomes a balance:

$$ \frac{m}{z} = \frac{2eU}{L^2}\,t^2 . $$ {#eq:mas-clock-to-mass}

Nobody measures $U$ and $L$ to six digits. The instrument weighs some ions with known masses first, and they give it the factor in front of $t^2$.

Not every instrument has a race track. The one in P1 let the ions go round a curve in a magnet, and others let them swing between metal rods. They all find the same thing in the end: how much mass there is for each charge. The spectra in this chapter come from an instrument with a race.

## Why the tube is empty {#sec:mas-vacuum}

In the air of your room a small molecule flies about 70 nm, and then it hits another one [@wikipediameanfreepath2026]. On a track of one metre our ion would meet more than ten million molecules. It would never arrive as a runner. It would be pushed about like somebody in a crowd at a station.

::: figure fig:mas-vacuum {fig=a2-02-why-a-vacuum width=1}
The same ion with air and without. The path to the next hit grows as the number of molecules in the way gets smaller.
:::

The way to the next hit grows when there are fewer molecules. At a hundred-millionth of the normal pressure, which is 1 mPa, it is about 7 m. Then most ions run the whole metre without a hit. This is why pumps belong to every mass spectrometer, and why it takes only a trace of a substance. A grain that you can hardly see would be far too much.

## The parts, one sentence each {#sec:mas-parts}

::: figure fig:mas-parts {fig=a2-02-parts-of-the-instrument width=1}
Five stations. Follow the substance from the left to the right, and ask at each station what is still in the stream.
:::

1. *The inlet* lets in a trace of the substance as a gas. Often a gas chromatograph stands in front of it. That is a long thin tube in which the substances of a mixture travel at different speeds, so they arrive one after the other.
2. *The source* knocks electrons out and makes ions.
3. *The voltage and the track* give each ion the same energy and let it run.
4. *The detector* notes each arrival. One ion becomes a small shower of electrons, and a shower can be counted.
5. *The computer* turns times into $m/z$ and numbers of arrivals into heights.

What does the instrument say now, and what does it leave out? It says how many ions of each $m/z$ arrived. It says nothing about the pieces without a charge. They are pumped away, and they must be found by thinking: if the molecule has 44 u and an ion has 29 u, then 15 u are missing. A detective would say that the missing piece has left a hole in the shape of a $\ce{CH3}$. Chapter 4 lives from such holes.

::: figure fig:mas-who-arrives {fig=a2-02-check-who-arrives width=1}
For the question below. Four arrival times from the track of @ex:mas-the-race, and four ions.
:::

::: check chk:mas-who-arrives
The track is that of @ex:mas-the-race. Four kinds of ions arrive, at A, B, C and D. The ions are $\ce{N2^{.+}}$ (28 u), $\ce{H2O^{.+}}$ (18 u), $\ce{Ar^+}$ (40 u) and $\ce{Ar^{2+}}$.

1. Put the ions to the times. One of them needs a second look.
2. Why does the argon atom that lost two electrons not arrive together with the one that lost one?
3. A molecule of water comes through the source and is not hit. When does it arrive?
:::
