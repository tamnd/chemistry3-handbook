---
title: One That Moves, One That Stays
---

Take the meter apart in your head. You find a glass stick, a cable and a box. The box is a voltmeter. It could as well show the voltage of a battery. So whatever the stick does, it ends in a voltage.

## Four stations {#sec:elc-stations}

::: figure fig:elc-stations {fig=a1-12-volt-in-the-middle width=1}
From the ion to the number in four stations, for one sample. The electrode makes the second station. The buffers make the third.
:::

@fig:elc-stations has the way of a reading. First there is an ion in the sample, with some activity. It changes a *voltage*. This is the only thing that the electrode knows about your sample. Then comes a *line*, which says how many millivolts stand for one unit of pH, and where the zero is. The meter keeps this line in its memory. With the line it makes a *number* and shows it in the window.

Look at the third station once more. The line is not made by the electrode. A person made it, with two bottles, perhaps this morning and perhaps last summer. When the person did it badly, the electrode is right and the number is wrong. The lemonade of the first page got 2.9 like this.

## A height needs a shore {#sec:elc-shore}

A voltmeter has two wires. It cannot tell you the potential of one thing. It tells you the difference between two.

This is like two boats on a lake. From the first boat you can say how much higher the flag of the second one is. When the number changes, you do not know which boat has moved (@fig:elc-shore). So you measure against the shore. The shore may be high or low. It must only stay where it is.

::: figure fig:elc-shore {fig=a1-12-why-one-must-stay width=1}
Two heights against each other, and one height against the shore. In both pictures the difference grows by the same amount. Only at the right do you know who moved. The curves are invented.
:::

In a cell the shore is an electrode whose potential does not depend on the sample.

::: definition def:elc-reference-electrode (Reference electrode) {lean="none: a definition, with nothing to prove"}
A **reference electrode** is an electrode whose potential stays the same, at one temperature, whatever solution the pair is dipped into.
:::

The other one of the pair answers to an ion in the sample. Its name is the *indicator electrode*. You do not need to read the potential of the reference. Nobody asks how high the shore is above the sea. You need it to keep still for an hour, and from the buffer to the sample.

## A wire with a coat {#sec:elc-silver-coat}

How do you make a thing that stays the same whatever comes? You give it a small sea of its own.

Take a silver wire. In water its potential goes with the silver ions round it, because of the half $\ce{Ag+ + e- <=> Ag}$. Few silver ions, low potential. Now give the wire a coat of solid silver chloride and put it into a strong solution of potassium chloride. The solid holds the product of silver and chloride fixed, $a_{\ce{Ag}} \, a_{\ce{Cl}} = K_\mathrm{sp}$. There is much chloride, and its amount does not change. So the silver ions cannot change either, and the potential stands still (@fig:elc-silver-chloride).

::: figure fig:elc-silver-chloride {fig=a1-12-silver-with-its-chloride width=1}
A silver wire with a coat of silver chloride in its own potassium chloride. When something takes silver ions away, the coat gives new ones. When some are added, they go onto the coat. A drawing.
:::

Suppose that a little silver ion gets lost. Then the solid gives new ions until the product is back. A small current that takes silver out of the coat does nothing either: there is more coat. The potential will move only if somebody changes the chloride. With \qty{3.5}{mol/L} of potassium chloride this electrode stands 0.205 V above the hydrogen electrode at 25 °C, and with a saturated solution 0.197 V [@harveyacpotentiometry2026]. You find the wire in nearly every pH stick. An older one works in the same way with mercury and its chloride, and is called calomel.

But the small sea must touch the sample somewhere. Without a contact there is no circuit. The contact is a small plug of porous stone or a thin gap, and potassium chloride leaks through it slowly. This is the salt bridge of P2, made as short as possible.

At this plug there is a small voltage that nobody asked for. Where two solutions meet, the fast ions run ahead and the slow ones stay behind, and for a moment the charges are apart. It is called the [junction potential]{.idx}. Between 0.1 mol/L of hydrochloric acid and 0.1 mol/L of table salt it is 33 mV, because hydronium moves much faster than sodium [@harveyacpotentiometry2026]. Potassium and chloride are nearly equally fast. So with a lot of potassium chloride in the plug this voltage becomes small. It does not become zero, and it is a little different in each sample. Yung Chi Wu, William Koch and Richard Durst of the National Bureau of Standards called this plug probably the greatest source of difficulty in a pH cell [@wu1988]. Remember it when the stick stands in distilled water (@exr:elc-distilled).

## The ball of glass {#sec:elc-ball}

Now the other wire, the one that answers.

At the end of the stick sits a ball of thin glass, about 50 µm thick, the thickness of a hair. Inside is a liquid with a fixed amount of acid and chloride, and in it a second silver wire with its coat. So this wire has its own small sea, too, and does not feel the sample. The only thing between the sample and this inner sea is the glass (@fig:elc-inside).

::: figure fig:elc-inside {fig=a1-12-inside-the-probe width=1}
A cut through a stick for pH. In the middle the half that answers, in the ring round it the half that stays. Both are in one glass body, so the stick looks like one electrode. A drawing, and the ball of glass is drawn much too thick.
:::

Ordinary glass is a net of silicon and oxygen with sodium ions in its holes. The glass of the ball is made with much sodium. A common recipe had 22 percent of sodium oxide and 6 percent of calcium oxide [@harveyacpotentiometry2026]. In water its skin swells, only some ten nanometres deep. In this skin sodium ions leave their places, and protons from the water sit down on them. When the liquid outside has many hydronium ions, more places are taken than when it has few. Each proton on a place is one plus charge on the skin (@fig:elc-ball-views).

::: figure fig:elc-ball-views {fig=a1-12-three-views-glass-ball width=1}
The ball of glass, three views. You see a wet ball. At its skin protons sit on places in the glass, more of them outside than inside. The line has a voltage for this difference.
:::

The same happens inside, where the acid never changes. So there are two skins with different numbers of protons, and between them lies a voltage. No proton goes through the glass. No electron does either. Very few ions have to move until the voltage is there, some hundred million (@exr:elc-how-many). In one drop of thin salt water there are ten thousand million times more. Then everything stands still, and the meter can read.

Can it? The glass is thin, but it is glass. Its resistance is tens to hundreds of megohms [@wu1988]. A common voltmeter would draw so much current that the voltage broke down. That is why a pH meter is an electronic box and no needle on a spring.

::: check chk:elc-who-moves
@fig:elc-check-moves has two cells.

1. In each cell, which electrode stays still, and which one answers? What does it answer?
2. In cell A somebody adds table salt to the sample. Does the voltage change?
3. In cell B the reference has lost half of its potassium chloride by leaking, and water has come in. Does its potential go up or down?
4. A student says: "The electrode with the plus sign is the one that answers." Is this right for cell A? And for each solution in cell A?
:::

::: figure fig:elc-check-moves {fig=a1-12-check-who-moves width=1}
For the check. Two cells with their samples. "Ref" is the silver wire with its coat in 3.5 mol/L of potassium chloride. In cell A its plug is filled with potassium nitrate.
:::
