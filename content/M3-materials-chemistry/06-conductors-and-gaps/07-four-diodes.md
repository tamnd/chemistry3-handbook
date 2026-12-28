---
title: Four diodes and a ruler
---

**A lab on paper.** You need a pencil, a sheet with squares, a ruler and a pocket calculator. No lamp is needed. If your class has measured lamps of its own as in @lab:box-three-leds, add them to the table.

## The question {#sec:jnc-diodes-question}

A colour gives one number for a gap, and a voltage gives another. Do the two agree within 0.3 eV, for each of the four lamps? And what do four voltages know about Planck's constant? I expect ______.

::: lab lab:jnc-four-diodes (Four diodes) {kind=data data=M3/diode-colours}

**Where the numbers come from.** Maria Rute André and Paulo André wrote a teaching unit in 2014 in which school classes measure lamps with a clear, colourless cap [@andre2014]. Their page gives typical values. A class raises the voltage in steps of 0.05 V and writes down the current. Then it draws the straight part of the curve and follows it back to zero current. The voltage at that place is the one in the table.

| Colour | Wavelength / nm | Voltage of the first glow / V |
| --- | ---: | ---: |
| red | 623 | 1.78 |
| orange | 586 | 1.90 |
| green | 567 | 2.00 |
| blue | 467 | 2.45 |

**Your work.**

1. **Photon.** For each lamp compute the photon energy, $E_\mathrm{ph} = 1239.84/\lambda$.
2. **Compare.** Subtract the photon energy from the number of volts. Do the two ways to the gap agree within 0.3 eV?
3. *Draw* the voltage (upward) against the photon energy (to the right). Begin the axes at 1.6, or your four points will sit in a corner.
4. **The line.** Lay a ruler through the points by eye. Take two places on the *line*, far apart, and compute the slope.
5. **The shift.** How far does your line lie below the line "volts equal electronvolts"?
6. **Planck's constant, twice.** First from each lamp by itself: $h = eU\lambda/c$. Then from the slope: multiply it by $6.626 \times 10^{-34}$ J s.
7. **Doubt.** Lift the blue voltage by 0.05 V, one step of the instrument. Draw the line again. How far does the slope move?
:::

## Compare {#sec:jnc-diodes-compare}

*Steps 1 and 2.*

| Colour | Photon energy / eV | Volts minus electronvolts |
| --- | ---: | ---: |
| red | 1.990 | −0.21 |
| orange | 2.116 | −0.22 |
| green | 2.187 | −0.19 |
| blue | 2.655 | −0.21 |

All four agree within 0.3 eV. All four are too low, and that is no accident. If the errors were chance, some would be too high.

*Steps 4 and 5.* The best straight line has the slope 1.007 and lies 0.20 to 0.21 V below. With a ruler, a slope from 0.95 to 1.07 is good work.

*Step 6.* From one lamp by itself you get 5.93, 5.95, 6.06 and $6.11 \times 10^{-34}$ J s. These are 8 to 11 percent too low, because the shift sits in each voltage. The slope gives $6.67 \times 10^{-34}$ J s, and that is only 0.7 percent too high. The slope looks at *differences*, and there the shift goes away.

*Step 7.* The slope goes from 1.007 to 1.089, by 8 percent. One small step at one lamp does that.

## What these numbers cannot do {#sec:jnc-diodes-limits}

So 0.7 percent is luck. The page gives typical values and no spread, and with steps of 0.05 V an honest result is "right within about a tenth". The blue lamp has no neighbour at the right end, and it holds the whole line. A lamp between green and blue would help a lot more than a fourth lamp near red.

The wavelength is the middle of a hump that is some 25 nm wide, not a sharp line. And the shift of 0.2 V belongs to *this* rule for the first glow. If your class writes down the voltage at which the eye sees the first light in a dark room, its shift is another one. The slope should still be near 1.

A word for those who measure. The home lab in the other volume has the rules. Nobody looks into a bright lamp or an ultraviolet one from near, and no lamp is opened.
