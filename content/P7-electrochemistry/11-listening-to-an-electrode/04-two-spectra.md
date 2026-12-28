---
title: Two spectra
---

It is time to go back to the can. We have a table of what a resistor, a layer and a walk look like. Can we now write names beside the curve of the first page?

## A cell, point by point {#sec:imp-the-cell}

The cell is a cylinder with a diameter of 21 mm and a height of 70 mm. It held 30 percent of its charge. An instrument sent it 44 waves, from 10,000 Hz down to 0.05 Hz, and the authors gave the readings to everybody [@moertelmaier2025]. They measured 54 cells of one kind, and we take the first. Everything is in ohm for the whole cell, because nobody told us how large the electrodes inside are.

::: figure fig:imp-measured-cell-named {fig=p7-11-measured-cell-named width=1}
The first cell of the set, with the names that fit. The ring marks the crossing. The points at the far left, below the axis, are from the fastest waves. Data from [@moertelmaier2025].
:::

*At the left* the curve starts *below* the axis. There the current is behind the voltage. No layer does that. A coil of wire does it, and so does any wire a little, because a magnetic field has to be built up and taken down. The part grows with the frequency. At 10,000 Hz it looks like $9\times10^{-8}$ henry, about what ten centimetres of wire have. So these points tell more about the wires than about the chemistry.

*Then* the curve crosses the axis, near 1550 Hz. There the wires and the layers just cancel, and what is left is close to the resistance of the liquid, the metal foils and the contacts.

*In the middle* there is an arc. It is a step, or several steps, beside their layers.

*At the right* a line climbs. Something has to walk: lithium ions in the liquid, and lithium in the grains of the electrodes.

::: example ex:imp-cell (Three numbers from a can)
The table has these points: 13.94 mohm at 1587 Hz with $-Z'' = -0.04$; 14.14 at 1190 Hz with 0.37; the top at 211.6 Hz with 1.39; the lowest place between arc and line at 2.8 Hz, with $Z' = 18.15$ mohm. Read the crossing, the width and the capacitance.

*Solution.* The crossing lies between the first two points, close to the first one: 13.96 mohm, near 1550 Hz. The arc runs from there to 18.15, so it is 4.2 mohm wide. By @eq:imp-top
$$ C = \frac{1}{2\pi \times \qty{211.6}{} \times \qty{4.2}{}\times10^{-3}} = \qty{0.18}{F}. $$

*Is that a layer?* At 20 µF/cm² it would need 9000 cm², or 0.9 m², of border. In a can that holds long rolled foils with grains on them, this is not absurd. It is no proof either.
:::

::: example ex:imp-tail (How steep is the tail?)
At 0.158 Hz the point is at 18.97 and 1.06 mohm, and at 0.05 Hz at 19.83 and 1.96. Is the line at 45°?

*Solution.* Level: $19.83 - 18.97 = 0.86$ mohm. Upward: $1.96 - 1.06 = 0.90$ mohm. The two are nearly equal, and the angle is 46°.

*The others.* For all 54 cells the angle lies between 45° and 51°. This is consistent with a walk.
:::

## Too flat for one circle {#sec:imp-too-flat}

Now look at the height. An arc with the width 4.2 should be 2.1 high. The measured one has 1.39, two thirds of it. So it is *not* a half circle. What does this tell us?

A half circle has one resistance and one layer, so it has *one* time, $R_\mathrm{ct}C_\mathrm{d}$. A real electrode is a crowd of grains. One is large and one is small, one lies near the front and one far back in the wet pores, and there are two electrodes in the can. Each has a time of its own. Add many half circles with different times, and you get an arc that is wide and flat.

::: figure fig:imp-flat-circle {fig=p7-11-flat-circle width=1}
The measured arc, and three attempts to describe it. One half circle misses the points. Three half circles meet them. A smooth crowd of times meets them as well. In all three the wires and the walk are added. Our fits to data from [@moertelmaier2025].
:::

We let a computer look for the best numbers. With one half circle the points lie 0.21 mohm away from the curve, in the mean. With three half circles it is 0.027 mohm, and with a smooth crowd of times it is 0.028.

Stop here, because this is the most important line of the chapter. Three half circles could be three steps, and one could give them three names: a skin, one electrode, the other electrode. A smooth crowd of times has no three things in it at all. *And both fit equally well.* The spectrum cannot tell you which is true.

They do not even agree on the numbers. The liquid and the foils have 13.6 mohm with three half circles and 13.4 mohm with the crowd. If you read the crossing with your eye, you get 14.0. The file has more digits than we can use.

::: figure fig:imp-two-circuits-one-curve {fig=p7-11-two-circuits-one-curve width=1}
Two circuits with different parts and different numbers. Their spectra are the same at *each* frequency, so no measurement at the two ends can tell them apart. Computed.
:::

In the last figure it is even worse. There the two curves are not only close. They are the same, and algebra shows it (@exr:imp-two-equal-circuits). For each circuit of resistors and capacitors there are others that nobody can tell from it at the ends.

## What helps {#sec:imp-what-helps}

So is the method useless? No. But a name needs a second reason, one that does not come from the same curve.

- *One thing is changed.* In a warmer cell a step gets quicker, and a foil hardly changes. With twice the area the size changes, and the frequency does not. In a stirred liquid only the line moves.
- *A known number stands beside it.* A layer has 5 to 50 µF/cm². If your fit says 5000, it is not a smooth layer.
- *A third contact.* Builders of test cells put a reference electrode in, and then they see one electrode of the two (@sec:sit-rulers).
- *Half the wave.* If the curve changes with it, the first wave was too large.
- *The slow points once more.* If they do not fall on the old ones, the cell has changed during the measurement.

All this is work for a laboratory. Nobody warms or opens a cell from a shop.

::: figure fig:imp-what-a-fit-proves {fig=p7-11-what-a-fit-proves width=1}
From the points to a claim about the inside of a cell. A good fit takes you over the first two steps. The third needs something from outside the curve.
:::

There is good news in the crowd of 54 cells, too. The crossing is at 13.3 to 14.3 mohm in all of them, and the arcs are 1.22 to 1.68 mohm high. We do not know what the arcs mean, but we can say that the tallest is 38 percent higher than the lowest. As a *fingerprint* the spectrum is excellent. Somebody who sorts cells could work with it before anybody agrees on the names.

## A capacitor with a slow heart {#sec:imp-the-capacitor}

The second spectrum comes from the large capacitor of @sec:lay-good-for. On its label it has 3400 F, and in it nothing should react. By our table it must be an upright line. Is it?

::: figure fig:imp-capacitor-spectrum {fig=p7-11-capacitor-spectrum width=1}
Left: the spectrum of the capacitor, from 37 Hz down to 0.1 Hz. It starts as a slope and becomes steep only at the end. Right: the capacitance that each point stands for. In the first points the wires have a share. Computed from data in [@danzer2024].
:::

::: example ex:imp-capacitor (Farads that come late)
At 19.3 Hz the capacitor has $-Z'' = 0.0114$ mohm, and at 0.10 Hz it has 0.588 mohm. Which capacitance do you read from each point?

*Solution.* From @eq:imp-three-parts, $C = 1/(\omega\,|Z''|)$. At 19.3 Hz this is $1/(121.3 \times 1.14\times10^{-5}) = 723$ F. At 0.10 Hz it is $1/(0.628 \times 5.88\times10^{-4}) = 2700$ F.

*Compare.* The label says 3400 F. The slowest wave found four fifths of them, and the quicker one found a fifth.
:::

Where are the other farads? They sit deep in the pores. The liquid in a pore is a long, thin wire. A wave that comes in has to fill the layer at the mouth first, and it loses strength on the way. When the voltage turns round, the deep end has heard nothing yet.

::: figure fig:imp-pores-answer-late {fig=p7-11-pores-answer-late width=1}
A pore in the carbon and three waves. The fast one fills only the mouth. The slow one gets to the end. The depth goes with the root of the time of a swing. Drawn from the formula for one long pore, with invented sizes.
:::

A pore is a row of small resistors, and each has a small layer beside it. The rule for its voltage has the same form as Fick's second law. So a long pore also answers an eighth of a turn late, and it also makes a line at 45°. There a voltage pulls the ions. No difference in concentration drives them, and nothing reacts. So take care with the line in the spectrum of the can. "It has 45°, so it is diffusion" is a guess with a good chance and not a reading.

::: check chk:two-spectra
1. The curve of the cell starts below the axis. What does that say about the current, and which part of the setup is likely to do it?
2. An arc is 6.0 mohm wide and 2.1 mohm high. Is it a half circle? Give two reasons that could make it so.
3. A friend fits three half circles to a spectrum and writes: "The cell has three layers." What do you ask?
4. Why does the capacitor show fewer farads at 19 Hz than at 0.1 Hz?
:::
