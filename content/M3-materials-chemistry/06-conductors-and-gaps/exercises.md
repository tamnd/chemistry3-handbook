---
title: Problems
---

Take $E = 1239.84/\lambda$ with electronvolts and nanometres, and $k_\mathrm{B}T/e = 0.02585$ V at 300 K. Silicon has $4.99 \times 10^{22}$ atoms in a cubic centimetre and $n_\mathrm{i} = 10^{10}\ \mathrm{cm}^{-3}$. Lamps and measurements without a source are invented for this page. All problems are for paper. Nobody looks into a bright lamp from near, and no lamp is opened.

## First steps

::: exercise exr:jnc-green-photon {level=1 kind=computation}
A green lamp on a crossing has a wavelength of 525 nm.

1. What is the energy of one photon, in eV and in joules?
2. How much is that for a mole of photons, in kJ?
3. How many photons are in one joule of this light?
4. Would you need more or fewer photons of 623 nm for one joule?
:::

::: exercise exr:jnc-boron-in-a-chip {level=1 kind=estimation}
A chip of silicon is 1 cm by 1 cm and 0.5 mm thick. It has $10^{15}$ boron atoms in each cubic centimetre.

1. Guess first: is the boron in the chip a microgram, a nanogram or less?
2. How many boron atoms are in it, and what do they weigh?
3. What share of the atoms is that?
4. Which carriers does the chip have, and how many of them?
:::

::: exercise exr:jnc-four-in-order {level=1 kind=context views=true}
Four lamps have clear caps. Their light is green, infrared, violet and orange.

1. Put them in the order of the voltage of the first glow, the lowest first.
2. Draw the gap of each one as two lines at the right distance, on one scale.
3. Mark the four colours on a copy of @fig:jnc-colour-energy. Which one is not on the strip?
4. For the violet one the light is 405 nm. At which voltage do you expect the first glow?
:::

::: exercise exr:jnc-a-little-less {level=1 kind=computation}
An ideal junction carries 10 mA at 300 K. Now the voltage falls by 120 mV.

1. How large is the current now?
2. How many steps of 59.5 mV are that?
3. A real lamp has a number of 2 below the voltage, $\mathrm{e}^{eU/2k_\mathrm{B}T}$. How large is its current after the same fall?
4. A friend turns the voltage of a lamp down by 4 percent, from 3.00 to 2.88 V, and expects 4 percent less light. What do you say?
:::

## Two ideas at once

::: exercise exr:jnc-unknown-lamp {level=2 kind=data views=true}
A lamp with a clear cap has its strongest light at 590 nm. This is its table.

| Voltage / V | Current / mA |
| ---: | ---: |
| 1.80 | 0.1 |
| 1.90 | 0.8 |
| 2.00 | 3.0 |
| 2.05 | 4.5 |
| 2.10 | 6.0 |
| 2.15 | 7.5 |

1. Draw the current against the voltage. Which part of the curve is straight?
2. Follow the straight part back to zero current. Which voltage do you read?
3. Compute the gap from the colour.
4. Does this lamp fit into @fig:jnc-line? How large is its shift?
5. A second reader says: "The first glow is at 1.80 V, for there the current is not zero." Is that wrong?
:::

::: exercise exr:jnc-remote-control {level=2 kind=context}
A part has a job. The lamp of a remote control sends short flashes to a television. Nobody should see them, a battery with 3 V must be enough, and the eye of the television is a piece of silicon.

You may choose among crystals with these gaps, all direct: 0.70, 1.42, 1.99 and 3.42 eV.

1. Write down the function, the limits and the aim.
2. Which gaps give light that no eye sees? Take 400 to 750 nm as visible.
3. Which of them can silicon with 1.12 eV take?
4. Choose, and give the number that decides.
5. Why does the battery rule out one of the others as well?
:::

::: exercise exr:jnc-unequal-sides {level=2 kind=derivation}
A junction in silicon has $10^{18}$ donors in each cubic centimetre on the left and $10^{16}$ acceptors on the right.

1. How high is the step at 300 K? Compare it with @ex:jnc-empty-zone.
2. The two charges in the empty zone have the same size. Show from this that $N_\mathrm{D}\,w_\mathrm{D} = N_\mathrm{A}\,w_\mathrm{A}$, where $w_\mathrm{D}$ and $w_\mathrm{A}$ are the widths of the two parts.
3. The whole zone is 330 nm wide. How wide is each part?
4. Say in one sentence on which side of the border the zone mostly lies.
:::

::: exercise exr:jnc-string-of-lamps {level=2 kind=computation}
Three blue lamps, each with 3.0 V at 20 mA, stand in a row on a source of 12 V (@fig:jnc-problem-string). A resistor takes the rest.

::: figure fig:jnc-problem-string {fig=m3-06-problem-string-of-lamps width=1}
Three lamps and one resistor in a row. The same current flows through all of them.
:::

1. How many volts are left for the resistor, and how many ohms must it have?
2. Which share of the energy goes into the lamps?
3. How many photons can one electron make on its way through the row, at best?
4. Somebody turns the middle lamp round. What happens to the other two?
5. A fourth lamp would use the 12 V fully, with no resistor. Why is this a bad idea?
:::

::: exercise exr:jnc-read-the-bands {level=2 kind=context views=true}
Look at the three pictures in @fig:jnc-bands.

1. In which one is the step highest? Which side of the crystal is at the plus wire there?
2. In the third one, which way do the electrons go, and which way do the electron holes go?
3. Which way does the *current* go in the third one, by the rule of plus to minus? Do the two carriers work against each other?
4. Draw a fourth picture: the junction without a source in bright light. Mark a pair that the light has just made, and show with arrows where the two go.
:::

::: exercise exr:jnc-because-brighter {level=2 kind=context}
In a shop somebody says: "Blue lamps need more voltage than red ones because they are brighter." The sentence is invented, and you can hear ones like it.

1. What in this sentence is right?
2. A red and a blue lamp carry the same current, and each gives half of its electrons back as photons. Which one sends out more photons? Which one sends out more energy, and by which factor?
3. What makes a lamp brighter without a change of its colour?
4. Write a better sentence for the shop, with at most twenty words.
:::

## Find your own way

::: exercise exr:jnc-thinner {level=3 kind=derivation}
Why does the empty zone get thinner with more foreign atoms? Take $N$ foreign atoms in each cubic metre on both sides, and a zone of width $w$ with sharp edges, half of it on each side.

1. How much charge lies under one square metre of the border, on one side?
2. The field at the border is this charge divided by $\varepsilon_\mathrm{r}\varepsilon_0$. It falls on a straight line to zero at both edges. Draw it.
3. The voltage is the area under your drawing. Show that $U_\mathrm{b} = eNw^2/(4\varepsilon_\mathrm{r}\varepsilon_0)$, and solve for $w$.
4. The number $N$ becomes a hundred times larger. The step grows a little too. Compute the new width for $10^{19}$ instead of $10^{17}$ in a cubic centimetre, and compare it with one tenth.
5. Compute the largest field for $10^{17}$.
:::

::: exercise exr:jnc-white-lamp {level=3 kind=computation}
In a white lamp a blue chip of 450 nm runs at 3.0 V. Of 100 electrons 85 give a photon that leaves the chip. Of 100 such photons 20 pass through the powder, 75 are turned into photons of 560 nm, and 5 are lost.

1. Which share of the electrical energy becomes blue light?
2. Which share of the blue energy leaves the powder as light?
3. Which share of the electrical energy is white light in the end?
4. Sort the losses: electrons without a photon, volts that are too many, the step from blue to yellow, and photons lost in the powder. Which of them could a better powder of the *same* colour remove?
5. Could one photon make *two* yellow ones? Which wavelength would the chip need?
:::

::: exercise exr:jnc-slope-from-ten-points {level=3 kind=data views=true}
A lamp was measured far below its full light. Ten points:

| Voltage / V | Current / A | | Voltage / V | Current / A |
| ---: | ---: | --- | ---: | ---: |
| 1.90 | $9.7 \times 10^{-7}$ | | 2.15 | $6.2 \times 10^{-4}$ |
| 1.95 | $3.7 \times 10^{-6}$ | | 2.20 | $2.0 \times 10^{-3}$ |
| 2.00 | $1.3 \times 10^{-5}$ | | 2.25 | $6.0 \times 10^{-3}$ |
| 2.05 | $4.6 \times 10^{-5}$ | | 2.30 | $1.4 \times 10^{-2}$ |
| 2.10 | $1.7 \times 10^{-4}$ | | 2.35 | $2.7 \times 10^{-2}$ |

1. Draw the points so that an exponential becomes a straight line.
2. How many millivolts does a factor of ten cost?
3. Compare it with 59.5 mV. Which number between 1 and 2 must stand below the voltage?
4. The last points leave the line. Which part of the lamp makes them do so? Estimate its resistance from the last point.
:::

::: exercise exr:jnc-more-than-all {level=3 kind=context}
You read: "Our new lamp gives 120 photons for 100 electrons." The sentence is invented.

1. Why can a single border not do this?
2. Think of a crystal with *two* borders, one above the other. How can the sentence be true now? What happens to the voltage?
3. Would such a lamp give more energy as light than the source pays? Compute an example with photons of 2.75 eV and 6.0 V.
4. You read in another place: "120 percent of the electrical energy becomes light, at a very small current." Which other source of energy could there be? How would you test it?
5. Which question would you ask before you believe either of the two?
:::

::: exercise exr:jnc-how-thin {level=3 kind=estimation}
The shining layer of a blue lamp is 3 nm thick, and the chip is 0.3 mm by 0.3 mm. The cell of gallium nitride is a flat prism with an edge of 0.319 nm and a height of 0.519 nm. It holds two atoms of gallium, one above the other.

1. How many layers of gallium lie in 3 nm?
2. How many gallium atoms are in the whole shining layer? The base of the cell has the area $0.866\,a^2$, with the edge $a$.
3. The lamp carries 20 mA. How many electrons fall in each second for each gallium atom?
4. A hair is about 0.07 mm thick. How many such layers would make up a hair?
5. What does the answer to part 3 tell you about a single faulty place in a thousand?
:::
