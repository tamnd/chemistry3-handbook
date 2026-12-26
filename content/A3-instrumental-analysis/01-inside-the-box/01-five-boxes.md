---
title: Five boxes
---

A colour meter costs as much as a bicycle, and a kitchen thermometer costs as much as a lunch. A balance on the counter of a shop has never seen a laboratory. What could these three have in common? Take the lid off each of them, on paper, and the same row of parts comes out.

## Cut it in five {#sec:ins-cut}

Begin with the colour meter. There is a *lamp*. The light goes through a *cup* with the coloured water. Then it meets a coloured *filter*, which lets one kind of light through and stops the rest. Behind the filter sits a small dark plate, a *diode*, that gives a current when light falls on it. Last, a chip and a *screen* turn this current into a number.

Each instrument in this volume has these five parts. We give them names that fit all of them, and one colour each, the same on every page (@fig:ins-five-boxes).

::: figure fig:ins-five-boxes {fig=a3-01-five-boxes width=1}
The five boxes of an instrument, with the colour meter below them. The arrow is the way of the signal.
:::

- The *source* sends something out: light, a flame, a small current, a stream of gas.
- The *sample* changes it. Here, and only here, the substance has a chance to say something.
- The *selector* chooses what may go on: one colour, one mass, one moment in time.
- The *detector* turns what arrives into electricity.
- The *number* is made at the end, by a converter and a program.

What runs from box to box needs a name too, because it changes its nature on the way.

::: definition def:ins-signal (Signal) {lean="none: a definition"}
A **signal** is whatever carries the answer from one box of an instrument to the next: light, a current, a voltage, a whole number. What the screen shows at the end is the *reading*, and its sign is $y$.
:::

::: definition def:ins-detector (Detector and transducer) {lean="none: a definition"}
A **detector** is the part of an instrument that answers to what the selector lets through, and its answer is an electrical signal. A part that turns one kind of signal into another kind is a **transducer**. So a detector is a transducer that stands at one special place.
:::

A loudspeaker is a transducer too, from a voltage to sound, and nobody calls it a detector. A diode in a colour meter is both.

Now you can say with some care what we said loosely in the opening. The *substance* works in one box. The other four never meet it. They pass on what they get, and each of them does so in its own way.

## A thermometer and a balance {#sec:ins-kitchen}

Take the kitchen thermometer with a metal needle. In the tip of the needle sits a bead whose electrical resistance falls when it gets warm [@wikipediathermistor2026]. A battery sends a small current through the bead, and a chip reads the voltage.

*Where are the five boxes?* The battery is the source, the bead is the detector, and the screen is at the end. The sample is the soup. But who selects? Nothing in the needle can tell the heat of the soup from the heat of your hand. If you hold the tip in your fingers, it shows your fingers. **The selector is missing**, and so this work falls to you: you decide what the tip touches, and how long you wait.

The balance is stranger still. Under its plate a piece of metal bends a little, and a thin conductor on it changes its resistance as it bends [@wikipedialoadcell2026]. The balances of a laboratory hold the plate up with an electric current and read how much current this takes [@wikipediaanalyticalbalance2026]. Both kinds answer to a force. The source of this force is the Earth, which pulls at the apple. The makers did not have to build a source, and you cannot switch this one off. And again nobody selects. The plate weighs the apple, the bowl under the apple, the dust, and the finger that leans on the edge.

::: figure fig:ins-kitchen {fig=a3-01-five-boxes-of-a-kitchen width=1}
The five boxes of a kitchen thermometer and of a balance. The box of the selector is empty in both, and a person has to do its work.
:::

This is the first use of the five boxes. When a box is missing, its work is still there, and somebody must do it. On a balance you press the button "zero" with the empty bowl on the plate. This is a selector made of a habit.

The pull of the Earth differs a little from place to place. So a good balance that has moved to another city has to be set again with a known mass [@wikipediaanalyticalbalance2026]. Nothing in the balance broke on the way. Its *source* has changed.

## Under the lid of a spectrophotometer {#sec:ins-lid}

@fig:ins-open shows the instrument that stands in nearly every chemical laboratory, with its lid off. Follow the band of light with a pencil. Do this only on paper: nobody takes the lid off a real one. Under it are the voltage of the socket, a hot lamp and, in many instruments, ultraviolet light that harms the eyes.

::: figure fig:ins-open {fig=a3-01-open-spectrophotometer width=1}
A spectrophotometer without its lid, seen from above. White light comes from the lamp through a first slit. A grating spreads its colours, and a second slit cuts out one of them. This one goes through the cup and falls on the detector. The angles between the colours are drawn too wide. A drawing and not a plan to build from.
:::

Here the selector has three parts: a slit, a grating and one more slit. A grating is a mirror with many fine lines, and it sends each wavelength in its own direction (@sec:lin-a-row-of-slits). When the grating turns, another colour falls on the second slit. In Chapter 4 of this volume you build a small one out of a box.

Did you see that the order is not the one of @fig:ins-five-boxes? The light meets the selector *before* the sample. Is this allowed? For a clear, coloured liquid it is. The cup takes the same share of the blue light whether the other colours were removed before it or are removed after it.

::: figure fig:ins-turn {fig=a3-01-turn-the-box interactive=turn-the-box width=1}
The parts of a small spectrometer in space. On the page you turn them. Turn until the detector hides the cup: then you look along the green light, against its direction.
:::

## One colour, or all at once {#sec:ins-order}

Still, the order decides something, and it is time (@fig:ins-order).

*Selector first.* The instrument looks at one colour, turns the grating a little, and looks at the next. For 200 colours at half a second each it needs 100 seconds.

*Selector last.* White light goes through the cup with all its colours. Behind the cup stands a grating that never moves, and it throws the whole rainbow on a row of many small detectors. Each of them reads its own colour at the same moment. The first instrument of this kind that one could buy came in 1979 [@wikipediaspectrophotometry2026].

::: figure fig:ins-order {fig=a3-01-selector-before-or-after width=1}
Two orders of the boxes. Above, one colour at a time goes through the cup. Below, all colours go through at once and part behind it.
:::

So the second one is better? It is faster. If the colour of your sample changes within ten seconds, you need it. But now the full light of the lamp falls on the sample all the time, and some dyes fade in strong light. And if the sample itself glows, its glow falls on the row of detectors together with the light of the lamp. *No order is free.* You choose it for your question, and Chapter 14 of this volume does nothing else.

::: example ex:ins-which-box (Which box is ill?)
A spectrophotometer reads 0.412 for one and the same cup in the morning. After lunch it reads 0.431. In the evening it reads 0.450. Name three boxes that could do this, and for each of them one test that can acquit it.

*Solution.* The *source*: the lamp has become weaker. Test: read a cup of water. If the reading for water rises by the same amount, the light has changed and not the sample. The *sample*: water has gone into the air, or the dye reacts. Test: read a fresh cup from the same bottle. If it says 0.412, the instrument is well. The *detector*: it has become warm, and its answer has drifted. Test: close the way of the light and read the dark. It should be what it was in the morning.

*Check.* None of the tests was "read the same cup once more". That would have told you that the number is different, and you knew this already. A good test changes *one* box and leaves the four others as they are.
:::

::: check chk:five-boxes
1. @fig:ins-check-boxes has five complaints about one colour meter. Give each of them to one box.
2. A microphone is held to a loudspeaker. Which of them is a detector? Which are transducers?
3. A camera in the street reads the number plates of cars at night. Name its five boxes.
4. A balance shows \qty{0.003}{g} with nothing on it and all windows open. Which box is missing, and who does its work today?
:::

::: figure fig:ins-check-boxes {fig=a3-01-check-which-box width=1}
Five complaints about one colour meter. For the check question.
:::
