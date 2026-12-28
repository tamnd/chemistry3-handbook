---
title: When Is It Closed?
---

## Atoms that wander {#sec:wcl-wander}

So far we said "closed" as if somebody locked a door. In truth a crystal is never fully shut. Its atoms shake in their places, and now and then one of them jumps into a gap. A foreign atom that nothing binds jumps more easily than the others. Argon is such an atom. It was born from potassium in the middle of the crystal, and it makes no bonds.

::: figure fig:wcl-wander {fig=e4-07-atoms-that-wander width=1}
Argon atoms in two pieces of the same crystal. In the hot one an atom jumps from gap to gap until it reaches the edge and is gone. In the cold one it stays where it was born.
:::

How often does it jump? The rate climbs steeply with the temperature, like the rate of a reaction (@eq:fas-arrhenius). So there is no sharp border between open and closed. But the change goes fast. A crystal that loses all its argon at one temperature keeps nearly all of it when it is 100 or 200 degrees colder. For a rock that cools over millions of years, this narrow stretch is almost a moment.

::: definition def:wcl-closure-temperature (Closure temperature) {lean="none: a definition, with nothing to prove"}
The **closure temperature** of a mineral for a daughter is the temperature that the mineral had at the time which its clock shows, if it cooled down once and stayed cool.
:::

Above it the daughter leaves as fast as it is made. Below it the daughter stays. *So the age of such a mineral is the time since it cooled through its closure temperature.* It is not the time since it grew.

| Mineral and daughter | Closure in °C |
|:--|--:|
| zircon, lead | above 900 |
| titanite, lead | 600 to 650 |
| hornblende, argon | 480 to 580 |
| apatite, lead | 450 to 500 |
| biotite, argon | 280 to 340 |
| muscovite, argon | 270 to 325 |
| feldspar with potassium, argon | below 150 to above 300 |

Table: Closure temperatures. Lead from [@wikipediauraniumlead2026] and [@wikipediaclosuretemperature2026], argon from [@snee2002].

Do not take these numbers for melting points. They depend on the size of the grain, for in a large grain the way out is longer. And they depend on how fast the rock cools. When it cools fast, the atoms have little time to leave, and the door shuts at a higher temperature. The two ends of each range for argon stand for fast and slow cooling. Different laboratories also use different values. For muscovite the next section has 350 °C, from people who studied one group of granites. And not everybody agrees that heat decides. In 1997 Igor Villa argued that the old findings can be explained by what a crystal inherits when it grows. The report that we use for argon thinks that the truth lies somewhere in between, and it sees a clear link with cooling [@snee2002].

## One rock, three ages {#sec:wcl-one-rock}

What does a geologist do when three minerals of one granite give three ages? One could throw two of them away. It is better to thank the granite, for it has told its whole story.

::: example ex:wcl-cooling (A granite of Calabria cools)
In the south of Italy lies a granite, sample BD-363. Its three minerals with potassium gave three ages by argon [@sutter1994]. The authors take 350, 280 and 150 to 200 °C for the three doors.

| Mineral | Age in Ma | Door in °C |
|:--|--:|--:|
| muscovite | 289.4 ± 0.9 | 350 |
| biotite | 278 ± 1 | 280 |
| feldspar (microcline) | about 250 | 150 to 200 |

How fast did the rock cool?

*Between the two micas.* $(350 - 280)/(289.4 - 278) = 70/11.4 = 6$ degrees in a million years.

*Between biotite and feldspar.* With 175 °C in the middle, $(280 - 175)/(278 - 250) = 105/28 = 4$ degrees in a million years.

*Look back.* A hot body of rock, kilometres down in the crust, took 40 million years to cool by about 175 degrees. The three ages do not contradict each other. They belong to three events. But the doors are known only to some ten degrees, and so the first digit of these rates is all that we may keep. The report also says of itself that it is preliminary, and it trusts the biotite less than the others.
:::

::: figure fig:wcl-cooling {fig=e4-07-a-rock-that-cools width=1}
The granite BD-363 on its way down. Each mineral marks the time at which its door shut. The line between the marks is ours. Data from [@sutter1994].
:::

## What opens a clock {#sec:wcl-opens}

A closed door can be opened again. Three things do it.

- *Heat.* A new melt comes up nearby, or the rock sinks to a depth where it is hot. If it gets hot enough for long enough, the daughter leaves and the clock starts from the beginning. Argon in feldspar goes first, and lead in zircon goes last.
- *Hot water.* It runs through cracks and carries rubidium and strontium with it, for both make ions that dissolve well [@wikipediarubidiumstrontium2026].
- *The clock itself.* Each uranium nucleus that decays throws out alpha particles, and they damage the crystal around it. After a long time a zircon with much uranium is full of paths on which lead can leave, and then even mild heat is enough [@wikipediauraniumlead2026].

An opened clock is no broken clock. Often it dates the thing that opened it. If zircon says 2700 Ma and biotite says 1800 Ma, then the stone is not "somewhere in between". It grew at one time and was hot at another.

*Which clock is easiest to reset?* From easy to hard: argon in feldspar, argon in mica, argon in hornblende, lead in zircon.

::: figure fig:wcl-check-reset {fig=e4-07-check-which-clock-was-reset width=1}
For the check below. One rock and the ages of three of its minerals.
:::

::: check chk:wcl-which-was-reset
1. Look at @fig:wcl-check-reset. What happened at 2700 Ma, and what at about 1800 Ma?
2. Between which two temperatures did the rock get at 1800 Ma? Use the table of this section.
3. Somebody measures only the biotite and writes "the rock is 1800 million years old". Repair the sentence.
:::
