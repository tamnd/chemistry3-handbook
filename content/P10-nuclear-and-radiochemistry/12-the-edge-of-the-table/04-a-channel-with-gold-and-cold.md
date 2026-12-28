---
title: A Channel with Gold and Cold
---

We have a claim: element 114 is a lead that behaves like a noble gas. We have atoms, a few, each with two seconds to live. How do you put the question so that one atom can answer it?

## Warm at the start, cold at the end {#sec:edg-channel}

You let the atom choose its own place. The channel is a flat slit, about 1 cm wide and less than 1 mm deep, and it is coated with gold. Each half is about 32 cm long [@yakushev2026]. The first half has the temperature of a room. In the second half it gets colder and colder, down to far below −100 °C. A slow stream of gas pushes everything from the warm end to the cold one.

An atom that holds on to gold strongly stops at once, at the entrance. One that holds on weakly touches the gold and leaves it, again and again, and travels on with the gas. But the further it comes, the colder the wall. On a cold wall even a weak hold is enough. So each kind of atom has its own place to stop, and the place says how strong the hold is.

::: figure fig:edg-channel {fig=p10-12-channel-warm-to-cold width=1}
The channel, seen from the side. Gold at the temperature of a room in the first half, colder and colder gold in the second. Below about −80 °C a thin layer of ice covers the gold. The walls are made of small counters that feel a decay, one behind the other.
:::

Three old friends were sent through the same kind of channel to give the scale. *Lead* stops at the entrance. It does so even when the entrance is quartz glass. *Mercury* runs over quartz without stopping and sits down on gold, at the temperature of a room. *Radon*, the noble gas, takes no notice of warm gold. It comes to the cold end, and only there some of it stays [@yakushev2022].

So before the first atom of flerovium arrives we know how to read the answer. At the entrance and also on quartz: like lead. At the entrance on gold only: like mercury. At the cold end: like radon.

## How long does it sit? {#sec:edg-on-the-wall}

How strong must a hold be, to keep an atom at one place until it decays? P8 has the law for it (@eq:sts-stay). An atom on a wall swings to and fro. At each swing it has a small chance to get away, and this chance depends on the hold and on the temperature. In the signs of this chapter, with the time on the wall $\tau_\mathrm{w}$ and the time of one swing $\tau_0$:

$$ \tau_\mathrm{w} = \tau_0\, \mathrm{e}^{-\Delta_\mathrm{ads}H/RT} $$ {#eq:edg-time-on-a-wall}

The heat of adsorption $\Delta_\mathrm{ads}H$ is negative, for heat comes out when the atom sits down. So the power is positive, and the hold is $-\Delta_\mathrm{ads}H$.

::: example ex:edg-on-the-wall (Three milliseconds or ten seconds)
*The question.* How long does an atom sit on one place at 25 °C, with a hold of 60 and of 80 kJ/mol?

*Our assumption.* One swing takes $10^{-13}$ s.

*Work.* $RT = 0.008314 \times 298 = 2.479$ kJ/mol. With 60 the power is $60/2.479 = 24.2$, and $\tau_\mathrm{w} = 10^{-13} \times \mathrm{e}^{24.2} = 3.2 \times 10^{-3}$ s. With 80 it is $32.3$, and $\tau_\mathrm{w} = 10$ s.

*What it means.* With 80 kJ/mol the atom sits down once, and there it decays. With 60 it leaves after 3 ms and sits down again one step further.

*How sure is it?* If a swing takes $10^{-12}$ s, both times are ten times as long. So trust the size of these times and not their digits.
:::

::: figure fig:edg-time-on-wall {fig=p10-12-time-on-a-wall width=1}
How long an atom sits on one place, against its hold, at 21 °C and at −100 °C (@eq:edg-time-on-a-wall, with $10^{-13}$ s for a swing). The band marks the half-lives of the two isotopes of flerovium that were used. A model.
:::

## The brake {#sec:edg-brake}

One place is not the whole story. An atom that sits for 3 ms at a time can come a long way in two seconds, or it can stay near the entrance. It depends on how much of its time it spends on the wall.

Between two touches it flies in the gas for $\tau_\mathrm{g}$, about 14 millionths of a second in our channel (@ex:edg-how-many-touches). At each touch it sits for $\tau_\mathrm{w}$. Only while it flies does the gas carry it along. So it travels more slowly than the gas, by the factor

$$ 1 + \frac{\tau_\mathrm{w}}{\tau_\mathrm{g}} . $$ {#eq:edg-brake}

We call this factor the *brake*. If $\tau_\mathrm{w}$ is much shorter than $\tau_\mathrm{g}$, the brake is 1, and the atom does not feel the wall. If they are equal, it is 2. With 60 kJ/mol at 21 °C it is about 330. That is as good as standing still.

Put numbers in, and you see how sharp this is. At 21 °C a hold of 40 kJ/mol gives a brake of 1.1, one of 50 gives 6.6, one of 60 gives 330. Between "runs through" and "stops" there are 20 kJ/mol, and that is little beside the 200 or 300 of a real chemical bond.

::: figure fig:edg-where-they-stop {fig=p10-12-where-they-stop width=1 interactive=where-they-stop}
Where atoms with one hold decay along the channel, by @eq:edg-brake. The bars are computed for a half-life of 2.4 s and a gas that would need 0.4 s for each half of the channel, both chosen by us. Above it, the places of lead, mercury and radon as the experiment found them [@yakushev2022]. In the reader you change the hold.
:::

## From a place to an energy {#sec:edg-place-to-energy}

Now go backwards. You find atoms at a place. How strong was the hold?

Take the cold half first. As an atom comes to colder gold, its brake grows fast. Say it stops where the brake is about 10. With @eq:edg-brake and @eq:edg-time-on-a-wall the hold is

$$ -\Delta_\mathrm{ads}H \approx RT \ln\frac{10\,\tau_\mathrm{g}}{\tau_0} . $$ {#eq:edg-place-energy}

The logarithm hardly changes along the channel: it is about 21 everywhere. So there is a rule that fits on a fingernail: *a hold of about 0.18 kJ/mol for each kelvin of the place.* An atom that stops at −50 °C (223 K) has 39 kJ/mol, one that stops at −100 °C has 31.

For the warm half the temperature does not change, and the distance does the talking.

::: example ex:edg-place-to-energy (Five atoms near the entrance)
*The question.* Five atoms of flerovium decayed in the warm half, on average at the 8th of 32 counters. How strong was the hold?

*What we assume.* The gas needs 0.4 s for the 32 counters. That is 80 counters in a second. The mean life of the five atoms is about 2 s. (Three had a half-life of 0.64 s, two had 2.4 s, and the mean life is 1.44 times the half-life.)

*Work.* The atoms came 8 counters far in 2 s, so 4 in a second. The gas is 20 times as fast. The brake is 20, and $\tau_\mathrm{w} = 19\,\tau_\mathrm{g} = 19 \times 1.4 \times 10^{-5} = 2.7 \times 10^{-4}$ s. Then

$$ -\Delta_\mathrm{ads}H = RT \ln\frac{\tau_\mathrm{w}}{\tau_0} = \qty{2.446}{} \times \ln\frac{\qty{2.7}{} \times 10^{-4}}{10^{-13}} = \qty{2.446}{} \times \qty{21.7}{} = 53\ \mathrm{kJ/mol}. $$

*How sure is it?* If our time for the gas is wrong by a factor of 3, the hold moves by $2.446 \times \ln 3 = 2.7$ kJ/mol. This is the kindness of a logarithm. A rough time gives a fair energy.

*And with the real sizes?* A channel of this kind is 32 cm long, 1 cm wide and 0.6 mm deep [@yakushev2026], and 33 cm³ of gas went through in a second [@yakushev2022]. So the real gas needs only about 0.06 s, seven times less than ours. With this time and this gap the same steps give 57 kJ/mol. We keep 0.4 s and 53 for our model, because they are easy to follow by hand.

*Compare.* The first two atoms were reported in 2014, with a hold of more than 48 kJ/mol [@yakushev2014]. Our hand-made number fits.
:::

And the other way round it is a warning. If you know the energy to 3 kJ/mol, you know the time only within a factor of three.

## Who says that it was flerovium? {#sec:edg-decay-tells}

A counter clicks. It could be dust, or a stray ray, or the remains of some other atom. How do you know which atom sat there?

::: figure fig:edg-decay-tells {fig=p10-12-decay-tells-the-place width=1}
Two letters from the channel [@yakushev2022]. Above, event 1: an alpha particle of flerovium, and 0.65 s later at the same counter the daughter breaks in two. Below, event 2: the daughter lived for 11.6 s, and in this time it travelled on to colder gold.
:::

The atom writes a short letter when it dies. First an alpha particle of flerovium, with about 9.5 to 10.3 MeV. The nucleus is now one of copernicium. This one decays too, or it splits, after a time that fits its own half-life. It may do so at the same counter. But the alpha particle gives the daughter a kick that throws it off the wall, and if it lives long enough, the gas carries it on. Three things have to fit: the energy, the time and the place.

One thing the letter does not tell. When did the atom arrive? No bell rang at the entrance. So the time between the clicks is the life of the *daughter*. How long the atom of flerovium itself had been sitting there, nobody knows.

::: check chk:edg-channel
1. Read the hold from the curve in @fig:edg-check-place for an atom that stops at −75 °C. What do you get for one that stops at −125 °C?
2. How long does an atom with 60 kJ/mol sit on one place at 100 °C? Would a hot channel help to tell strong holders apart?
3. Lead stays on quartz glass and mercury does not. You put a piece of quartz channel in front of the gold. Which question does it answer?
4. At 21 °C an atom sits $1.4 \times 10^{-5}$ s at each touch. How large is the brake? How far does it get in a second, if the gas passes 80 counters?
:::

::: figure fig:edg-check-place {fig=p10-12-check-place-to-energy width=1}
For question 1. The place where an atom stops, as a temperature, against its hold, by @eq:edg-place-energy. A model.
:::
