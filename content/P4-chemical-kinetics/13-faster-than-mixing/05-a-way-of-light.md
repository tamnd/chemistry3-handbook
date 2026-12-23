---
title: A way of light
---

Light needs time for its way. In a room you do not notice it. It goes 30 cm in a nanosecond, about the length of a sheet of paper. In a picosecond, which is a thousandth of it, light goes 0.3 mm. This is slow enough to be useful.

## A longer way is a later look {#sec:jum-longer-way}

Take one flash from a laser and split it in two at a half-transparent mirror. The first part goes straight into the cell and starts the reaction. The second part first makes a detour over a mirror on a rail, and then goes into the same cell. *It comes later by the time that the detour took.* Move the mirror by the width of a hair, and it comes later still.

::: figure fig:jum-mirror-on-a-rail {fig=p4-13-mirror-on-a-rail width=1}
One flash, two ways. The first part starts the reaction. The second part goes to a mirror on a rail and back, and looks later. When the mirror moves by $d$, the way grows by $2d$. A drawing.
:::

So the clock of the fastest chemistry is a ruler again. It is the idea of Hartridge and Roughton with light in place of a liquid. The first part has the name *pump* and the second the name *probe*, and the method is called pump and probe [@nobelchemistry1999].

::: example ex:jum-light-way (Millimetres and picoseconds)
*What does a millimetre mean?* Light goes $\qty{3.0e8}{m/s}$. For 0.30 mm it needs
$$ t = \frac{\qty{0.30e-3}{m}}{\qty{3.0e8}{m/s}} = \qty{1.0e-12}{s} = 1.0\ \text{ps}. $$
For 0.30 µm it needs 1.0 fs, a millionth of a nanosecond.

*And the mirror?* The light goes to the mirror and back, so the mirror moves by half of the way: 0.15 mm for 1.0 ps.

*Is this short enough for a bond?* Two atoms that fly apart have about 1 km/s. In 100 fs they go
$$ \qty{1.0e3}{m/s} \times \qty{100e-15}{s} = \qty{1.0e-10}{m} = 0.10\ \text{nm}, $$
and this is about the length of a bond. So a bond opens in some hundred femtoseconds, and to see it you need flashes that are shorter.
:::

@fig:jum-millimetres-to-picoseconds is the table that belongs to it. Learn the line in the middle, 0.3 mm and 1 ps. The rest is a matter of zeros.

::: figure fig:jum-millimetres-to-picoseconds {fig=p4-13-millimetres-to-picoseconds width=1}
Ways of light and their times. Each step is a factor of a thousand. The mirror moves by half of the way.
:::

## What happens to a bond {#sec:jum-what-happens-to-a-bond}

What do people see down there? Not two atoms with a ruler between them. They see again a colour that comes and goes. The trick is that the colour of a molecule depends on the length of its bond. A bond that is just opening takes another colour than a bond at rest, and another one than free pieces.

Ahmed Zewail made this into a method, and in 1999 he got the Nobel Prize for it. One of his first molecules was iodine cyanide, $\ce{ICN}$. A flash puts it on a state in which the two parts push each other away. The bond between I and C opens, and after 200 fs the pieces are free [@nobelchemistry1999].

::: figure fig:jum-bond-that-opens {fig=p4-13-bond-that-opens width=1}
The distance between two parts after a flash, computed with a simple model: a push that dies away with the distance, and a last speed of 1 km/s. A band for a chosen length lights up only while the bond has this length.
:::

@fig:jum-bond-that-opens shows a model of such a bond, and not the record of $\ce{ICN}$. First the pieces are slow, because they start from rest. Then they fly with a constant speed. If the probe has the colour of a length in between, its band comes, and it goes when the length is passed. *The time of this band is the time at which the bond is half open.*

Is it a transition state that we see? P2 and Chapter 8 speak of the pass at the top of a hill (@sec:cat-two-roads). Molecules cross it in some ten to some hundred femtoseconds. For the first time something from this region can be looked at, and this was the reason for the prize.

## A packet that runs {#sec:jum-a-packet}

One question should trouble you. In a cell are many molecules, and each of them does what it likes. How can one see the bond of *one* open? One cannot. But the flash starts all of them within some femtoseconds, *in step*, as when a whole hall begins to clap at one sign. For a while they stay in step, and what all do together can be seen.

::: figure fig:jum-moving-packet {fig=p4-13-moving-packet width=1}
A packet on a curve of energy, for sodium iodide after a flash. It runs out and turns at a distance of 10 to 15 Å, and it comes back. Each time it passes 6.9 Å a part can leave as free atoms. The form of the curve is a drawing. The distances are from [@nobelchemistry1999].
:::

Sodium iodide is the famous case. After the flash the packet runs on a curve like a marble in a dish, out and back (@fig:jum-moving-packet). At a distance of 6.9 Å there is a hole in the edge of the dish: here a part of the molecules leaves as free atoms, and the rest goes round once more [@nobelchemistry1999]. So the signal of the free atoms goes up in *steps*, one for each round. No rate law of this volume has steps like these. A constant $k$ is what remains when you no longer look so closely, and when each molecule has forgotten when it began.

What the packet is made of, and why it spreads, is the matter of quantum mechanics, and P24 begins there. How a colour belongs to a length is in P5. We needed only the clock.

::: check chk:a-way-of-light
1. The probe should come 2.0 ps after the pump. How far must the mirror in @fig:jum-check-mirror move?
2. The rail can be set to a thousandth of a millimetre. What is the smallest step in time?
3. Why does nobody use a delay of light for a reaction of 1 ms?
4. The band of the half-open bond comes and goes. What would you see if the flash had not started all molecules at the same time?
:::

::: figure fig:jum-check-mirror {fig=p4-13-check-mirror width=0.8}
For check question 1. The mirror stands at zero for the moment at which both parts of the flash come together.
:::
