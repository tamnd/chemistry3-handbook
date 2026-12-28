---
title: First glow
---

You have a crystal, a border and a voltage. Where in it is the light? And why does the blue lamp need 0.7 V more than the red one?

## Nothing glows in the middle of the crystal {#sec:jnc-where}

Follow one electron. It comes out of the wire and into the n-type part. Here there are many electrons and hardly any electron holes, so it meets nobody. It drifts on, and nothing glows. Then it comes over the lowered step, to the side where electron holes are many. Now it finds one within a short way. It falls over the gap, and a photon leaves. On the other side electron holes come from the second wire and do the same the other way round. All the meetings happen at the border (@fig:jnc-nothing-glows).

::: figure fig:jnc-nothing-glows {fig=m3-06-nothing-glows-in-the-middle width=1}
A diode cut open on paper. The wires and the two thick parts lead the current and stay dark. Light comes only from the thin layer where the two kinds of carriers meet. The layer is drawn much thicker than it is.
:::

::: definition def:jnc-diode (Light-emitting diode) {concept=light-emitting-diode lean="none: a definition of a thing, with nothing to prove"}
A **light-emitting diode** is a p-n junction in a crystal in which an electron that meets an electron hole gives its energy away as a photon. A current in the forward direction brings the two together.
:::

This is not the way of a hot wire. In a wire the electrons bump into the atoms, the atoms shake, and the shaking sends out light of all colours. The voltage only pays for the warmth. In a diode one electron, one fall and one photon belong together. So the voltage must first bring the two carriers to the same place, and below a certain voltage it cannot do that. The wire has no such threshold.

In a good lamp the engineers help the meeting. They put a layer with a smaller gap at the border, only a few nanometres thick. It is a trap: carriers fall into it from both sides and wait there for each other. Section 6.5 tells what it is made of.

## Four lamps and a line {#sec:jnc-line}

Now the table from the first section. How high is the voltage of the first glow, when you compare it with the energy of the photon?

::: example ex:jnc-first-glow (The voltages lie too low)
*The four diodes have photons of 1.99, 2.12, 2.19 and 2.65 eV, and they begin to glow at 1.78, 1.90, 2.00 and 2.45 V [@andre2014]. Does an electron get as much energy from the source as it gives to the photon?*

*Compare.* An electron that crosses 1.78 V gets 1.78 eV. The red photon has 1.99 eV. The difference is $1.78 - 1.99 = -0.21$ eV. For the others it is $-0.22$, $-0.19$ and $-0.20$ eV.

*The slope.* Draw the voltage against the photon energy. The best straight line has the slope 1.007 V for each electronvolt, and it lies about 0.2 V too low.

*Back.* The slope says that one electron pays for one photon. For two photons it would be 2. And the shift? It is the *same* for all four, though the lamps are made of different crystals. That smells of a general reason.
:::

::: figure fig:jnc-line {fig=m3-06-line-of-four-diodes width=1}
Voltage of the first glow against the energy of a photon. The dots are the typical values of [@andre2014]. The upper line is what you would expect if the source paid for everything. The lower line has the same slope and lies 0.20 V lower.
:::

The authors of the table went one step further. The energy of a photon is Planck's constant times its frequency. So the slope of such a line gives Planck's constant, and they found it 0.7 percent too large [@andre2014]. That is a lovely result for four small lamps and a voltmeter. Such a small error is also luck, as you will see in @lab:jnc-four-diodes.

## The missing 0.2 volts {#sec:jnc-missing}

Something is odd here. The electron took 2.45 eV from the source, and a photon of 2.65 eV came out. Who paid the rest?

Look at the step again. The voltage has not taken it away completely. A small step is still there, about 0.2 eV high. The carriers are warm, and a few of them have the energy to come over it. *They bring the missing energy with them, and they have it from the shaking of the crystal* (@fig:jnc-warm). So the warmth of the lamp pays a small part of each photon. No energy comes from nothing, and the books are in order.

::: figure fig:jnc-warm {fig=m3-06-warm-carriers-help width=1}
The bands of the blue diode at the first glow. The source has lowered the step but not removed it. The few carriers with enough warmth climb the rest and then fall over the whole gap.
:::

But why is it 0.2 eV for red and for blue? Warmth has the answer again.

::: derivation der:jnc-shift (One shift for all colours) {lean="none: a model for the size of a current, not a theorem"}
*The current without a voltage.* The small stream $I_0$ is made of carriers that warmth lifted over the whole gap. So it is proportional to $\mathrm{e}^{-E_\mathrm{g}/k_\mathrm{B}T}$. We write $I_0 = A\,\mathrm{e}^{-E_\mathrm{g}/k_\mathrm{B}T}$, and $A$ is about the same for crystals that are alike.

*With a voltage.* Put it into @eq:jnc-ideal and leave out the 1, which is tiny here:
$$ I = A\,\mathrm{e}^{(eU - E_\mathrm{g})/k_\mathrm{B}T} . $$

*Ask for the voltage.* You see the first glow when the current reaches some small value $I_1$. Solve for the voltage:
$$ eU = E_\mathrm{g} - k_\mathrm{B}T\,\ln\frac{A}{I_1} . $$ {#eq:jnc-shift}

*Back.* The gap stands there with the factor 1, and this is the slope. The second term has no gap in it, so it is the same for each colour. A shift of 0.20 eV is $7.7\,k_\mathrm{B}T$, and that means $A/I_1 = \mathrm{e}^{7.7} \approx 2200$.
:::

Now you can answer the question from the start of the chapter. The first glow comes *a little below* 2.65 V. If you had written "exactly", you thought of the energy of one electron and forgot the warm crystal. If you had written "far below", ask yourself who should pay.

There is one more thing in @eq:jnc-shift. The voltage of the first glow depends on $I_1$, on what *you* call the first glow. An eye in the dark sees less light than an eye in a bright room, and a meter sees less again (@fig:jnc-hides). The authors of the table did not trust the eye. They measured the current at many voltages, drew the straight part of the curve, and followed it back to zero [@andre2014]. Another rule would give another voltage. But if you use the *same* rule for all lamps, the shift is the same, and the slope stays.

::: figure fig:jnc-hides {fig=m3-06-where-the-gap-hides width=1}
A model of one diode with a gap of 2.65 eV and a small resistance. The current begins early and grows without any corner. Three ways to say "now it starts" give three voltages, and all lie below the gap.
:::

## Two ways to one gap {#sec:jnc-two-ways}

::: example ex:jnc-two-ways (Which way is better?)
*You have a red and a blue lamp. Find the gap of each crystal from the colour and from the voltage.*

*From the colour.* Divide: 1.99 eV for red and 2.65 eV for blue.

*From the voltage.* Read the number as electronvolts: 1.78 and 2.45 eV.

*Which one do you believe?* The colour. The photon has taken the energy of the fall with it, and in the red lamp only a few hundredths of an electronvolt are uncertain. In the blue lamp the gap can be 0.1 to 0.2 eV larger than the photon, and @sec:jnc-green says why. The voltage lacks a piece that depends on warmth and on your rule.

*Back.* Between the two lamps the voltage is good again: $2.45 - 1.78 = 0.67$ eV, and the colours give 0.66 eV. A *difference* loses the shift.
:::

So a voltmeter does not read a gap. It reads a gap minus a loan from the warmth. If a lamp needs *more* than its photons have, then it is not at its first glow any more. At full light a blue lamp may stand at 3 V, and the extra goes into heat.

::: check chk:jnc-two-ways
::: figure fig:jnc-check-two-ways {fig=m3-06-check-two-ways width=1}
Four invented lamps, A to D, with the photon energy to the right and the voltage of the first glow upward. The line has the slope 1 and lies 0.2 V too low.
:::

1. One of the four lamps in @fig:jnc-check-two-ways cannot be right. Which one, and why?
2. A lamp gives light of 525 nm. At about which voltage do you expect the first glow?
3. You repeat the measurement at a much lower temperature. Does the first glow come at a higher or at a lower voltage?
4. Why does a lamp not glow at all when you connect it backwards?
:::
