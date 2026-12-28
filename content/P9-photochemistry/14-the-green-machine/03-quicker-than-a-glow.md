---
title: Quicker than a Glow
---

In a tube with a solvent, chlorophyll shines red. Of a hundred photons that it takes in ether, 32 come out again as light [@omlcchlorophylla2026]. You have looked at green leaves on many days. Have you ever seen one shine red?

The molecule is the same. So something in the leaf must be faster than the glow. How fast?

## A time instead of a brightness {#sec:gma-time-of-the-glow}

The brightness of a leaf is a poor witness. It depends on the lamp, on the thickness of the leaf and on the place of the detector. A *lifetime* depends on none of them. It asks each molecule only how long it stays excited (@def:jab-lifetime).

In 2017 Elizabeth Noble and colleagues sent short flashes of light onto the leaves of wheat and timed the red glow. Then they blocked photosystem II with a substance that takes the place of the electron carrier. The centres could not hand on any electrons [@noble2017].

| Leaf of wheat | Lifetime of the glow |
| --- | ---: |
| at work | 0.56 ± 0.03 ns |
| with the traps blocked | 2.00 ± 0.44 ns |

Table: The glow of a leaf, as measured [@noble2017].

The blocked leaf glows more than three times as long. By $\Phi_\mathrm{f} = k_\mathrm{f}\tau$ it also glows more than three times as bright, for nothing was done to $k_\mathrm{f}$. No energy was added. A door was closed, and what cannot go out there goes out elsewhere.

::: example ex:gma-trap-rate (How fast is the trap?)
*The question.* Find the rate constant of the trap from the two lifetimes. What share of the energy does it get?

*The sums.* The reciprocal of a lifetime is the sum of all ways out, see @eq:jab-decay. With the traps blocked the sum is $1/2.00 = 0.50\ \mathrm{ns^{-1}}$. At work it is $1/0.56 = 1.79\ \mathrm{ns^{-1}}$. The difference belongs to the traps: $1.29\ \mathrm{ns^{-1}}$.

*The share.* $1.29/1.79 = 0.72$.

*Look back.* This is less than the 0.83 of the last section. The leaves were not rested in the dark, the doubt of the longer time is large, and a leaf has two kinds of photosystems with different times. A model with one trap and one lifetime cannot do better than "about three quarters". But it sees the main thing with nothing but a clock.
:::

## Energy that wanders {#sec:gma-energy-that-wanders}

::: figure fig:gma-antenna {fig=p9-14-antenna-to-trap interactive=antenna-to-trap width=1}
**Step through it.** The energy of one photon goes from pigment to pigment. When the trap is open, the walk ends there. When the trap is busy, the energy wanders on, and at last it leaves as heat or as a red glow. The path is simulated with random numbers, and we chose a short one: on this small square a mean walk has 65 jumps. The real antenna is no flat square.
:::

Look at @fig:gma-antenna. Two things decide the race.

*The jumps are short.* The pigments stand a few nanometres apart or less. The rate constant of a jump falls with the sixth power of the distance (@sec:rul-share), and this makes near partners so much better than far ones. A jump takes much less time than a glow. So the energy can visit many pigments before a photon has a chance to leave.

*The last step cannot be undone.* All the jumps between equal pigments go both ways. If this were all, the energy would wander until it dies. At the centre an electron moves, within picoseconds, then further away within some hundred picoseconds (@sec:psn-parted). After that the excited state is gone. A trap is a place where the energy stops being energy of excitation.

Is it a miracle, then, that the leaf wins the race? Count. A glow has a rate constant of its own, and it is slow. A chlorophyll that could only shine would live for about 16 ns. (This is an estimate of ours with @eq:glo-strong-is-quick and the measured red band in ether. It gives 15 to 17 ns, depending on where one ends the band.) Against 16 ns a leaf with 0.56 ns is thirty times faster.

## Where a hundred photons go {#sec:gma-where-hundred-go}

::: figure fig:gma-tube-and-leaf {fig=p9-14-glow-in-a-tube-and-in-a-leaf width=1}
One hundred excited chlorophylls in a tube with ether and in a leaf at work. The 32 of the tube are measured [@omlcchlorophylla2026]. The numbers of the leaf are rounded: the traps from Section 2, the glow from our estimate with the lifetimes.
:::

Put the lifetimes and the 16 ns together. The yield of the glow is $\tau/\tau_\mathrm{n}$. In the leaf at work this is $0.56/16$, or between 3 and 4 of a hundred photons. In the leaf with blocked traps it is $2.0/16$, about 12. In the tube it is 32.

So the leaf does shine. You do not see it, because deep red light is hard for the eye, and it is lost in the bright red light that the leaf throws back. An instrument with a filter sees it well. People even follow it from towers and from satellites [@zuo2022].

::: remark
Nobody needs to bring out this glow at home, and this book has no lab for it. The solvents that take chlorophyll out of a leaf burn easily, and the lamps for it hurt the eyes. The numbers of other people are enough here.
:::

## A glow that tells {#sec:gma-glow-that-tells}

A glow of 3 of a hundred is a loss for the leaf and a gift for the observer. It is the light that did *not* do the work, and it changes when the work changes.

::: figure fig:gma-traffic {fig=p9-14-glow-tells-the-traffic width=0.95}
What happens to the glow when a rested leaf comes into the light. This is a sketch: the order of the events is right, and the heights and times are invented.
:::

Follow the sketch in @fig:gma-traffic. A leaf has stood in the dark, and all its traps are open. Now a light goes on.

*First second.* The traps fill faster than they empty. The electrons stand in a queue. The glow rises.

*The next minutes.* The enzymes that make sugar wake up and take electrons away. The queue gets shorter. The glow falls.

*At the same time* a valve for heat opens. This makes the glow fall too, and nobody has made any more sugar by it.

Do you see the trap in this? A small glow can mean "the leaf works well" and also "the leaf throws much away as heat". One number cannot tell two stories apart. So people use a trick. For less than a second they send a flash so strong that all traps are busy. What glows now depends only on the valve. The difference between the two readings belongs to the traps. This is how the 0.832 of the last section was found, and also the numbers of the next one.

::: figure fig:gma-check-dark {fig=p9-14-check-why-so-dark width=0.95}
For @chk:gma-why-dark. Three leaves under the same light. The streams are to scale, and the numbers are invented.
:::

::: check chk:gma-why-dark
1. Put the three leaves of @fig:gma-check-dark in the order of their glow.
2. Two of them glow about the same. What would you measure to tell them apart?
3. The lifetime of a glow falls from 2.0 ns to 0.5 ns, and nothing has happened to $k_\mathrm{f}$. What happens to the brightness?
:::
