---
title: Inside a battery without opening it
---

**Not yet tested by a person.** We planned this lab on paper. No person has done it yet, and every reading that we print here is invented with the argument of this chapter.

## The question

A battery is a closed box, and it stays closed. How large is the resistance inside, and does it grow when the battery gets old? You find out from outside, with a voltmeter and five small resistors.

You write down three guesses first. The battery has about 1.6 V at rest. You join a resistor for five seconds.

| Resistor | Current, about | The voltage falls by, my guess |
| --- | --- | --- |
| 500 ohm | 3 mA | ______ |
| 100 ohm | 16 mA | ______ |
| 20 ohm | 80 mA | ______ |

One more guess: will an old battery show the difference already at rest, or only under the load? ______

::: lab lab:pwr-inside-a-battery (Inside a battery without opening it) {kind=home kit=electric,pharmacy adult=true materials="battery-1-5-v 2 pieces, resistor 5 pieces, safety-glasses 2 pieces, multimeter 1 piece"}

You need half an hour. Read the safety box to its end first. The adult reads it, too.

::: safety {ghs=none}

- **Only alkaline batteries of 1.5 V, size AA or AAA.** One new battery and one that is nearly used up. Never a lithium battery, a button cell, a battery for charging, a 9 V block, or the pack of a tool, a car or a telephone. Nothing here is ever joined to a socket, a charger or a USB plug.
- **One battery at a time.** The other one stays in its bag, and two batteries are never joined.
- **Wear:** everybody at the table, the adult too, wears safety glasses the whole time.
- **Never pole to pole.** No wire, no clip and no coin joins the two poles. A resistor is always between them. A short circuit makes the wire and the battery hot and can make it leak.
- **Never less than 20 ohm, never longer than five seconds,** and a minute of rest after it. These are the limits of this lab, also when you change something.
- **The meter stays on volts of direct current,** in the range of 2 V. Set it before you touch the battery with it. Never turn it to amperes: then the meter is a wire, and you have a short circuit. The lid of its own battery stays closed.
- **If something gets warm,** take the clip off, and stop for the day.
- **Look at each battery first.** If it leaks, has a crust or is swollen, nobody uses it and nobody touches the crust. An adult with gloves puts it into a plastic bag for the collection.
- **Nobody opens, pricks, warms or charges a battery.** What is inside makes burns.
- **No body is a part of the loop.** Hold the clips by their plastic. No metal of the lab touches a tongue or a wound.
- **No child under six and no animal in the room.** Count the batteries, the resistors and the clips before the lab and after it. An AAA battery and a resistor are small enough to swallow.
- **A battery is swallowed, or stuck in the nose or the ear:** call the emergency number at once. Do not wait for a sign, and do not make the person vomit [@poisoncontrolbattery2026].
- **Liquid of a battery on the skin:** wash it off with much water. **In an eye:** rinse at once with running water, for at least 15 to 20 minutes, and take out contact lenses. Somebody else calls the poison centre during this time [@poisoncontrol2026].
- **Throw away:** put tape on both ends of an old battery and bring it to the collection, not into the bin [@epabattery2026].
- **If something goes wrong, call the poison centre or the emergency number of your country.** Write the number here before you start: ______

:::

**On the table.** @fig:pwr-lab-inside-a-battery shows it.

- One new alkaline battery, size AA or AAA, and one of the same size from a clock or a remote control that has become slow.
- Five resistors of 100 ohm, a multimeter with its two wires, and four wires with clips.
- A holder for one battery. If you have none, an adult holds the ends of the wires on the poles with two strips of tape.
- A clock with seconds, a pen and paper.

::: figure fig:pwr-lab-inside-a-battery {fig=p7-13-lab-inside-a-battery width=1}
One battery, one meter, one resistor. The meter stays on the battery all the time. The resistor is joined with one clip, for five seconds.
:::

**Before the current.**

1. Set the meter to volts of direct current, in the range of 2 V. Join its wires to the new battery, red to plus.
2. Read the voltage at rest, with all digits. Write it down as $U_0$.
3. Join the five resistors in one row. This is 500 ohm. Clip one end of the row to the minus pole. The other end stays free.

**Three loads.**

4. Touch the plus pole with the free clip, and count to five. Read the voltage at five, and take the clip off *at once*. Write it down as $U$.
5. Wait one minute. Read the voltage at rest again.
6. Do steps 4 and 5 twice more with the same row.
7. Take the row apart. Use *one* resistor of 100 ohm, and do steps 4 to 6 again.
8. Join all five resistors side by side, each one from the same clip to the same clip. This is 20 ohm. Do steps 4 to 6 again.
9. Take everything off. Count the resistors.

**The old battery.** Put the new one away. Then do steps 1 to 9 with the old one.

| Resistor $R$ | $U_0$, V | $U$, V | $I = U/R$, mA | $U_0 - U$, mV |
| --- | --- | --- | --- | --- |
| 500 ohm | | | | |
| 100 ohm | | | | |
| 20 ohm | | | | |

:::

## What you see, what the particles do, what the symbols say

**You see:** the number on the meter falls a little when you join the resistor, and it climbs back when you take it off. With less ohm it falls more.

**The particles:** electrons go from the zinc through the resistor to the manganese dioxide, and ions go through the wet wall in the box. Each part of this way takes some volts. After you take the resistor off, the ions need time to spread out again, so the last millivolts come back slowly.

**The symbols:** in the short time of the lab we take all losses together as one resistance:
$$ U = U_0 - I R_\text{in}, \qquad R_\text{in} = \frac{U_0 - U}{I}. $$ {#eq:pwr-inner}

::: example ex:pwr-inside (A forecast for a new battery)
Say that $R_\text{in}$ is 0.3 ohm and $U_0$ is 1.50 V. What do you expect with 500, 100 and 20 ohm?

*The currents* are $1.50/(R + 0.3)$: 3.0, 15.0 and 73.9 mA.

*The drops* are $0.3\,I$: 0.9, 4.5 and 22 mV.

*The meter* shows millivolts in the range of 2 V. So the first drop is one step of the last digit. Only the third one is a good measurement.
:::

## The analysis

1. Take the mean of your three readings for each load. Draw the drop $U_0 - U$ against the current. Three points and the corner.
2. Put a straight line through the corner. Its slope is $R_\text{in}$.
3. How well do you know it? The last digit of the meter is 1 mV. Compute $R_\text{in}$ again with a drop that is 1 mV larger, for each load.
4. Do the same for the old battery in the same picture.
5. Compare the voltages at rest of the two batteries, and then their slopes. Which one tells you more about the age?
6. Multiply $U$ by $I$ for the smallest resistor. That is the power that you took, in watts. Compute from @eq:pwr-power how much it would be at the top. Why does nobody go there?

::: figure fig:pwr-lab-drop-against-current {fig=p7-13-lab-drop-against-current width=1}
The forecast. Open rings: the invented readings of the table below. The slope of each line is the resistance inside. One digit of the meter, 1 mV, is smaller than a ring.
:::

You have reached the goal if you can give the resistance of your new battery with its doubt, and if you can say why the smallest load tells you nothing.

**What the lab cannot say.** One line through three points hides the three losses. With five seconds you see the walk, the step and the beginning of the way, all in one number. A test with a wave or a longer time would take them apart (Chapter 11).

## No such place at home? Readings for you

We invented these numbers. No person has read them on a real meter.

| Resistor | New: $U_0$, V | New: $U$, V | Old: $U_0$, V | Old: $U$, V |
| --- | --- | --- | --- | --- |
| 500 ohm | 1.598 | 1.597 | 1.312 | 1.307 |
| 100 ohm | 1.598 | 1.593 | 1.312 | 1.288 |
| 20 ohm | 1.597 | 1.574 | 1.311 | 1.200 |

Do the analysis with them. The old battery still has 82 percent of the voltage of the new one. What does its slope say?

## It did not work?

These are the causes that we expect, because no reader has sent a result yet.

- **The voltage jumps.** A clip has a bad contact. Rub it with a dry cloth, and press it on again.
- **The drop is far too large, and different each time.** Then you measure the contact and not the battery. The wires of the meter must sit on the poles themselves, not on the clips of the resistor.
- **The drop is zero.** The clip did not touch, or the meter stands in the range of 20 V.
- **The voltage at rest does not come back.** Wait longer. If it falls with each trial, the battery is nearly empty.

## Change one thing

- With 20 ohm read the voltage twice in one trial: at once, and after five seconds. Which of the three losses is already there at once, and which one needs time?
- Take a size AA and a size AAA, both new. Write down before you start which one should have the larger resistance, and why.
- Keep a list for one battery in a clock: its voltage at rest and its slope on the first day of each month.
