---
title: Conductors and Gaps
---

Two small lamps stand side by side on a table. Each one is a bead of clear plastic with two wires, and neither bead has any colour. A small current flows through both. One shines red and the other one shines blue (@fig:jnc-opening). *What is different, when it is not the plastic?*

::: figure fig:jnc-opening {fig=m3-06-opening-two-clear-lamps width=1}
Two diodes with clear caps. The voltages are typical ones at which such lamps begin to glow [@andre2014].
:::

Turn the voltage up slowly from zero. The red lamp begins to glow near 1.8 volts, and the blue one is still dark. It needs about 2.5. So the colour and the voltage grow together. That is a strange thing for a lamp. A hot wire that glows red gets yellow and then white when you give it more, and it does not mind which voltage you began with.

There is also a riddle of history. In shops, red diodes were there in the 1960s. A good blue one came about thirty years later, and the people who made it got a Nobel Prize [@nobelphysics2014background]. Why was blue so hard?

This lamp is a part with a job. Its job is to turn electrons into photons of one colour, and to waste as little as it can. In this chapter you follow an electron through the part. It comes out of a wire, it crosses a border inside a crystal, it falls, and sometimes a photon leaves. You will see that almost everything happens in a layer much thinner than a hair. The rest of the crystal is there to lead the electrons to it.

::: figure fig:jnc-three-views {fig=m3-06-three-views-blue-diode width=1}
A blue diode in three views. For the eye, a bead with a bright point. The atoms, gallium and nitrogen, each with four neighbours. On paper, two bands and an electron that falls over the gap.
:::

And here is the idea that this chapter takes away from you: *a diode is a wire that glows.* A wire glows along its whole length, because it is hot. A diode glows in one thin place, and it does not have to be hot at all.

## Goals

After this chapter you can:

- say what one foreign atom adds to a crystal, count the carriers, and compute the conductivity;
- draw the bands at a border in a crystal, without a voltage and with one, and say in which direction the current goes;
- get a gap from a colour and from a voltage, and explain why the second number is a little lower;
- estimate the gap of a mixed crystal, and say how sure the estimate is;
- count electrons and photons, and compute which share of the energy becomes light.

## Are you ready?

1. A solid has a gap of 1.12 eV. What does a photon of 1.0 eV do in it, and what does a photon of 1.5 eV do?
2. What is an electron hole, and which way does it walk when the electrons go to the left?
3. A photon has a wavelength of 496 nm. What is its energy in eV?
4. How much is $\mathrm{e}^{0.10/0.0259}$?

The answers are these. In question 1 the photon of 1.0 eV passes. The one of 1.5 eV is taken, and it lifts an electron over the gap (@sec:mse-edge). In question 2 it is an empty seat in a band that is nearly full. It walks to the right, because each electron that moves over leaves its seat empty (@def:mse-electron-hole). In question 3 it is $1240/496 = 2.50$ eV. In question 4 the exponent is 3.86, and the result is about 47.

::: informal (What you need from the solids before)
The electrons of a crystal have seats in bands. In a semiconductor one band is full, the next one is empty, and between them lies the gap $E_\mathrm{g}$. An electron in the upper band and an electron hole in the lower one are the two *carriers*. Warmth shakes with about $k_\mathrm{B}T$, which is 0.0259 eV at 300 K. A foreign atom can bring a carrier without any large shake (@sec:mse-one-more).
:::

## Predict

A blue diode gives photons of 2.65 eV. You turn the voltage up slowly and watch in the dark. One electron that crosses a voltage of 1 V takes up 1 eV. When does the first glow come: exactly at 2.65 V, a little below, or far below?

Choose one and write it down, with your reason. The answer comes in @sec:jnc-missing.
