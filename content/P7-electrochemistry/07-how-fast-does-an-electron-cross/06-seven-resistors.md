---
title: Seven resistors
---

**Not yet tested by a person.** We planned this lab on paper and with a program. No person has done it yet, and every reading that we print here is simulated.

## The question

A strip of zinc and a strip of copper stand in vinegar. You let the current grow in seven steps, from about 0.1 to about 1.5 mA. How does the voltage fall? In a straight line, as behind a resistance? With the logarithm, as at an electrode far from rest? Or as a mixture of both, and then how much of each?

Write your prediction before you start: from the first step to the last the current grows by a factor of ______. The voltage falls by a factor of ______, because ______.

::: lab lab:btv-seven-resistors (Seven resistors) {kind=home kit=kitchen,measuring,electric,pharmacy adult=true materials="vinegar 200 mL 5 %, zinc-strip 1 piece, copper-strip 1 piece, resistor 5 pieces, measuring-jug 1 piece, gloves 4 pieces, safety-glasses 2 pieces, multimeter 1 piece"}

You read one voltage fourteen times. The whole lab takes about an hour, and the strips are in the vinegar for about half of it. Read the safety box to its end before you touch the strips.

::: safety {ghs=none}

An adult stays at the table from the first step to the last. Food vinegar needs no pictogram.

- **No battery, no charger and no socket near the glass.** The two strips are the only source of current. A current that is pushed through salt water makes chlorine, a poison gas.
- **Zinc in vinegar gives a little hydrogen.** Hydrogen burns. So the glass is open, the window too, and nobody covers the glass or collects or lights the gas. No flame is in the room.
- **Vinegar never meets a cleaner.** The sink and the glass are free of bleach.
- **The edges of the strips are sharp.** An adult cuts them and puts tape on the edges at the upper end.
- **Wear:** everybody at the table, the adult too, wears safety glasses the whole time, and gloves for work with the strips and the vinegar.
- **Only food vinegar of 5 percent or less.** No stronger acid and no salt goes into the glass.
- **The meter stays on volts of direct current.** Never turn it to amperes or to ohms in this lab. The lid of its battery stays closed.
- **The vinegar has metal in it afterwards.** Nobody tastes it. The glass does not go back to the kitchen.
- **No child under six and no animal in the room.** The resistors and the clips are small enough to swallow. Count them before the lab and after it. If somebody swallows one, call a doctor at once, and do not make the person vomit.
- **A spill:** wipe it up with a wet cloth.
- **A cut:** rinse it with clean water and cover it.
- **In an eye:** rinse at once with running water, for at least 15 to 20 minutes, and take out contact lenses. Somebody else calls the poison centre during this time [@poisoncontrol2026].
- **Swallowed:** rinse the mouth and call the poison centre at once.
- **Throw away:** the vinegar goes into the sink with much water on the same day. Never pour it onto a plant or into a pond. Rinse and dry the strips and keep them for the next lab. Wash your hands.
- **If something goes wrong, call the poison centre or the emergency number of your country.** Write the number here before you start: ______

:::

**On the table.** @fig:btv-lab-seven-resistors shows all of it.

- A wide glass that you will not need for food again, and 200 mL of food vinegar.
- One zinc strip and one copper strip, about 1 cm wide and 8 cm long.
- Five resistors of 1000 ohm, a multimeter with its two wires, and four wires with clips.
- Two wooden pegs, a clock with seconds, a pen and paper.
- Safety glasses and gloves for each person, and a wet sponge with a rough side.

::: figure fig:btv-lab-seven-resistors {fig=p7-07-lab-seven-resistors width=1}
The strips stand 3 cm apart and do not touch. The group of resistors joins them. The meter lies across the group and shows its voltage. The pegs are left out.
:::

**Before the current.**

1. Put on the glasses and the gloves. Open the window. Rub the strips with the wet rough side of the sponge and rinse them.
2. Pour the vinegar into the glass. Hang the strips in it at opposite sides, 3 cm apart, about 5 cm deep, and hold each with a peg.
3. Set the meter to volts of direct current, in the range of 2 V. Join its wires to the strips. Read the voltage without a resistor after two minutes, and write it down as $U_0$.

**Seven groups, down and up.**

4. Join all five resistors in one row, as in the first line of @fig:btv-how-to-join-five. This is 5000 ohm. Clip the row between the strips. Wait *one minute* and read $U$.
5. Take the row off. Build the next group: 3000, 2000, 1000, 500, 333 and 200 ohm. Clip it on, wait one minute, and read $U$ each time. Try to use the same time for each change.
6. Now go back: 333, 500, 1000, 2000, 3000 and 5000 ohm, again with one minute each. The group of 200 ohm gets only one reading.
7. Take the resistors off and take both strips out of the vinegar. Count the resistors.

::: figure fig:btv-how-to-join-five {fig=p7-07-how-to-join-five width=1}
Seven resistances from five resistors of 1000 ohm. In a row they add. Side by side the current has more ways: two together have half the resistance, three a third, five a fifth.
:::

| group, ohm | 5000 | 3000 | 2000 | 1000 | 500 | 333 | 200 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $U$ on the way down, mV | | | | | | | |
| $U$ on the way up, mV | | | | | | | |
| mean $U$, mV | | | | | | | |
| $I = U/R$, mA | | | | | | | |

:::

## What you see, what the particles do, what the symbols say

**You see:** a number that falls when you add a way for the current, and small bubbles on the zinc and perhaps on the copper. One hour with 0.5 mA dissolves 0.6 mg of zinc. That is less than the strip loses to the vinegar without any current, so do not look for a hole.

**The particles:** at the zinc, atoms leave as $\ce{Zn^2+}$, and their electrons take the way through the resistors. At the copper they meet $\ce{H+}$ and the oxygen that is dissolved in the vinegar. In the vinegar, ions walk.

**The symbols:** the meter reads what is left of the voltage at rest,
$$ U = U_0 - |\eta_\text{zinc}| - |\eta_\text{copper}| - R_\ell I. $$ {#eq:btv-lab-cell}
$R_\ell$ is the resistance of the vinegar between the strips. We expect that the copper is the slow side, because the ladder puts hydrogen on common metals low (@sec:btv-ladder). Its $|\eta|$ should go with the logarithm of the current. The part of the vinegar goes with the current itself.

**How large is $R_\ell$?** The ions tell you. Vinegar of 5 percent has 0.83 mol/L of acetic acid, but only one molecule in about 220 has given its $\ce{H+}$ away. So there are 3.8 mmol/L of $\ce{H+}$ and as many acetate ions. The bricks of Chapter 1 (@law:mob-independent-ions) give 0.15 S/m, a thirtieth part of what sea water has. Two faces of 5 cm² at a distance of 3 cm would then have 400 ohm between them. The ions also take the way around, past the edges and from the back of the strips. In a glass without walls this would bring the resistance down to about 105 ohm. Your glass lies between the two, and we take 150 ohm.

This is why the five resistors have 1000 ohm and not 100. With 100 ohm in each, the currents would be two to seven times as large. Of the whole fall of 365 mV the vinegar would take about 300 mV. The logarithm would be hidden.

## The analysis

1. Compute the currents. Draw $U$ against $I$, as on the left of @fig:btv-lab-two-axes. Is it a straight line? Where does it point for zero current, and what was $U_0$?
2. Draw $U$ against $\lg I$, as on the right. Is this one straight?
3. If neither is straight, use the trick of @sec:btv-what-spoils. Leave out the group of 333 ohm for now, because it lies close to its neighbours. For each of the five other steps compute the slope $s = -\Delta U/\Delta\lg I$, and the mean of the two currents. Draw $s$ against this mean current (@fig:btv-lab-read-the-slope).
4. Lay a ruler through the five points. At zero current it shows $b$. Its rise for each ampere, divided by 2.303, is $R_\ell$ @eq:btv-local-slope.
5. Now use the group of 333 ohm as a test. Start from the reading at 500 ohm and compute with your two numbers what $U$ should be at 333 ohm. Compare.

::: figure fig:btv-lab-two-axes {fig=p7-07-lab-two-axes width=1}
The forecast for the seven groups. It is computed from invented inputs: 0.90 V at 1 µA, 120 mV for a factor of ten, and 150 ohm in the vinegar. Left: a normal axis. Right: an axis with powers of ten, with the line that the electrodes would give without the vinegar.
:::

We expect currents from 0.13 to 1.5 mA, if the surfaces are like the invented ones. Your strips will have other numbers. What should be the same is the *shape*: on the left a curve that starts steep and gets flatter, on the right a curve that starts flatter and gets steeper. Each of them tells you only half.

You have reached the goal when you can say, with your own numbers, which part of the fall from 5000 to 200 ohm belongs to the surfaces and which to the vinegar.

## No strips? Readings for you

A program made these numbers. They are simulated with the inputs of the forecast and a scatter of 1.5 mV, and no person has read them on a real meter.

| group, ohm | 5000 | 3000 | 2000 | 1000 | 500 | 333 | 200 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $U$ on the way down, mV | 629 | 595 | 563 | 500 | 421 | 368 | 298 |
| $U$ on the way up, mV | 627 | 593 | 561 | 498 | 419 | 363 | |
| mean $U$, mV | 628 | 594 | 562 | 499 | 420 | 365.5 | 298 |
| $I$, mA | 0.126 | 0.198 | 0.281 | 0.499 | 0.840 | 1.10 | 1.49 |

::: figure fig:btv-lab-read-the-slope {fig=p7-07-lab-read-the-slope width=1}
The slope of each step against the mean current, for the simulated readings. The line meets the axis at 131 mV and rises by 313 mV for each milliampere, which gives 136 ohm. The program that made the readings used 120 mV and 150 ohm.
:::

The line gives $b = 131$ mV and $R_\ell = 136$ ohm. The true inputs were 120 and 150. So a scatter of one or two millivolts moves the results by nearly a tenth. The two errors belong together: a line that starts too high rises too slowly.

*The test.* From 420 mV at 500 ohm we go to 1.10 mA. The surfaces cost $131 \times \lg(1.10/0.840) = 15$ mV more, and the vinegar $136 \times 0.26 = 35$ mV. We expect 370 mV and read 365.5.

*Who takes the volts?* From 5000 to 200 ohm the voltage falls by 330 mV. With the true inputs the vinegar takes $150 \times 1.36 = 204$ mV of it, and the surfaces take $120 \times \lg 11.8 = 129$ mV. In this range the vinegar is the larger part. But at the first group the surfaces had already taken their share: $120 \times \lg 126 = 252$ mV since 1 µA. A logarithm takes most of its price at the beginning.

## It did not work?

These are the causes that we expect, because no reader has sent a result yet.

- **$U$ is near zero.** The strips touch each other, or a clip hangs in the vinegar.
- **$U$ falls and falls and never stands still.** The copper uses up the dissolved oxygen near its surface, and hydrogen has to take over. Keep to one minute for each reading, and do not wait for the end.
- **Between two of the first groups $U$ falls by far more than in the forecast.** This too can be the oxygen. It takes electrons more easily than $\ce{H+}$ does, so it goes first. But the vinegar holds little of it. We estimate that it can feed a few tenths of a milliampere (see the notes). Above that, hydrogen has to carry the rest. Our forecast has only one slow reaction, so it does not know this step. If you see one, use only the groups below it for the line, and write down where the step is.
- **The way up is lower than the way down by more than 20 mV.** The surfaces have changed. Give both tables, and do not take the mean.
- **333 ohm gives a lower voltage than 200.** A clip does not hold. Count the ways for the current with your finger.
- **The slopes jump up and down.** A reading of the way down was taken after ten seconds and its neighbour after two minutes. Do both ways again with a clock.

## Change one thing

- Move the strips from 3 to 6 cm. Which of the two numbers should change, and which not?
- Lift the strips until they are only half as deep. What do you expect for $b$, and what for $R_\ell$?
- Exchange the copper strip for a second one that is not polished. Compare $U$ at 5000 ohm. You compare two exchange currents, even if you cannot name them.
