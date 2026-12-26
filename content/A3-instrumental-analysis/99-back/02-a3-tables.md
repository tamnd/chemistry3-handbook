---
title: Tables
---

These are the numbers with which the volume calculates. Each table says where they come from. "Computed" means that a program of ours made them from a formula in the book, and "model" means that we chose the input.

A limit in these tables belongs to one laboratory and one day. It is no promise for another one.

## The value in a picture and the light {#sec:a3-table-picture}

A picture file with the usual colour space stores a number from 0 to 255 for each point. Computed from the formula of this colour space, @eq:ins-share [@wikipediasrgb2026].

| Share of the light | 1 % | 5 % | 1/8 | 1/4 | 1/2 | 3/4 | 1 |
| --- | --: | --: | --: | --: | --: | --: | --: |
| Value in the file | 25 | 63 | 99 | 137 | 188 | 225 | 255 |

A phone does more than this formula, because it wants to give you a nice picture. So measure your own curve with @lab:ins-stripes before you use one of these numbers.

## The scale of the box {#sec:a3-table-box}

For the box of Chapter 4 with 500 slits in a millimetre and 300 mm from the film to the scale. Computed from @eq:grt-scale.

| Light | Wavelength in nm | Place $x$ in mm | One millimetre is, nm |
| --- | --: | --: | --: |
| mercury, blue | 435.83 | 67.0 | 6.2 |
| mercury, green | 546.07 | 85.2 | 5.9 |
| mercury, yellow | 576.96 | 90.4 | 5.9 |
| mercury, yellow | 579.07 | 90.8 | 5.8 |
| sodium, yellow | 589.3 | 92.5 | 5.8 |

At 546 nm a slit of 0.5 mm lets a band of 3.0 nm through, and one of 0.2 mm a band of 1.2 nm. The three errors of the scale are 3.0 nm for half a millimetre in the place, 3.4 nm for 2 mm in the length and 5.5 nm for 1 percent in the film. Together they are 7.1 nm (@sec:grt-own-error).

## Lines that nature has fixed {#sec:a3-table-lines}

Wavelengths in air. You need them to test a scale. The lines of mercury are in the table of @lab:grt-four-mercury-lines [@barreto2019], and the lines of sodium are in the database of the American institute for standards [@kramida2024].

| Element | Lines in nm |
| --- | --- |
| mercury | 435.833, 546.074, 576.960, 579.066 |
| sodium | 588.995, 589.592 |

No page of this book asks you to use a lamp with mercury. The lines come from an open file.

## Metals in water with a plasma {#sec:a3-table-plasma}

From Method 200.7 of the Environmental Protection Agency of the United States [@epametals2001]. The limit is what the authors of the method found with their instrument. The guide values are for taste and colour, and not for health [@epasecondary2026].

| Metal | Line in nm | Comes from | Limit in µg/L | Guide value, µg/L |
| --- | --: | --- | --: | --: |
| manganese | 257.610 | ion | 1.4 | 50 |
| zinc | 213.856 | atom | 1.8 | 5,000 |
| copper | 324.754 | atom | 5.4 | 1,000 |
| iron | 259.940 | ion | 6.2 | 300 |
| nickel | 231.604 | ion | 15 | |
| sodium | 588.995 | atom | 29 | |
| calcium | 315.887 | ion | 30 | |
| magnesium | 279.079 | ion | 30 | |

## Hot places {#sec:a3-table-hot}

From the open textbook of David Harvey [@harveyac21atoms; @harveyac21emission].

| Place | Temperature |
| --- | --- |
| flame of natural gas in air | 1,700 to 1,900 °C |
| flame of acetylene in air | 2,100 to 2,400 °C |
| flame of acetylene in dinitrogen oxide | 2,600 to 2,800 °C |
| graphite furnace, the last step | 2,000 to 3,000 °C |
| argon plasma, 15 to 20 mm above the coil | 6,000 to 8,000 K |

## Atoms that are ready to glow {#sec:a3-table-excited}

Atoms in the upper level for one atom in the lower level, computed from the rule of Boltzmann (@law:flm-excited-share). For both lines the upper level has three times as many states.

| Line | 2,000 K | 2,250 K | 2,500 K | 7,000 K |
| --- | --: | --: | --: | --: |
| sodium, 589.3 nm | $1.5 \times 10^{-5}$ | $5.8 \times 10^{-5}$ | $1.7 \times 10^{-4}$ | 0.092 |
| zinc, 213.856 nm | $7 \times 10^{-15}$ | $3 \times 10^{-13}$ | $6 \times 10^{-12}$ | $2 \times 10^{-4}$ |

## Four standards on one column {#sec:a3-table-furan}

Four solutions of one furan, each injected once. (Why nobody takes such a substance lightly stands in @sec:clm-when.) We read the numbers from the open files of a group in Aachen [@fischer2023]. The plates are computed from the time and the width (@sec:clm-ten).

| Concentration in mg/mL | 0.10 | 0.25 | 0.50 | 1.00 |
| --- | --: | --: | --: | --: |
| Time in min | 4.928 | 4.928 | 4.928 | 4.928 |
| Height | 117,340 | 290,731 | 602,133 | 1,314,180 |
| Width at half height in min | 0.0907 | 0.0909 | 0.0893 | 0.0839 |
| Area | 11,700 | 29,176 | 59,524 | 124,375 |
| Plates | 16,350 | 16,280 | 16,870 | 19,110 |

## Quinine in tonic water {#sec:a3-table-quinine}

Five groups of students measured two drinks, A and B, by their glow. The numbers are mg/L [@harcher2025].

| Group | 1 | 2 | 3 | 4 | 5 | Mean |
| --- | --: | --: | --: | --: | --: | --: |
| A | 61.76 | 60.23 | 64.67 | 68.78 | 67.57 | 64.6 |
| B | 60.48 | 65.52 | 63.19 | 66.09 | 67.21 | 64.5 |

One answer of one group scatters by 3.2 mg/L (@sec:vad-how-far). The table says what is in a drink. It gives no advice to a patient.

## Caffeine in a mass spectrometer {#sec:a3-table-caffeine}

Three open records of one laboratory [@eawagcaffeine]. The tallest peak of a record has the height 999.

| Energy of the collision | Tallest peaks, $m/z$ (height) |
| --- | --- |
| 30 % | 195.0879 (999), 138.0662 (41) |
| 60 % | 138.0662 (999), 195.0877 (443), 110.0712 (110) |
| 90 % | 138.0660 (999), 110.0712 (452), 123.0426 (368), 83.0603 (328), 69.0446 (246) |

From 195.0877 to 138.0662 the ion loses 57.0215 u, and this is $\ce{C2H3NO}$. From there to 110.0712 it loses 27.9950 u, and this is CO.

## Empty rooms and flights {#sec:a3-table-flight}

A model, computed. The mean way between two hits is for a target of 0.50 nm² at room temperature, from @eq:msp-mean-way.

| Pressure in Pa | $10^5$, the air | 100 | 0.1 | $10^{-3}$ |
| --- | --: | --: | --: | --: |
| Mean way | 58 nm | 58 µm | 5.8 cm | 5.8 m |

A tube of 1 m, after a push of 20,000 V: an ion with $m/z$ 195.0877 needs 7.110 µs, and one with 196.0910 needs 7.128 µs. Four rods, 4.0 mm from the middle, at 1.5 million swings in a second: the ion with 195.0877 passes at 507 V of swinging voltage. The tip of the stable region is at $a = 0.237$ and $q = 0.706$.

## The volts of an electrode {#sec:a3-table-volts}

The change for a factor of ten in the activity, computed from $RT \ln 10/(zF)$ (@law:sen-slope).

| Temperature in °C | 5 | 10 | 20 | 25 | 37 |
| --- | --: | --: | --: | --: | --: |
| One charge, mV | 55.19 | 56.18 | 58.17 | 59.16 | 61.54 |
| Two charges, mV | 27.60 | 28.09 | 29.08 | 29.58 | 30.77 |

At 25 °C an error of 1 mV is an error of 4.0 percent for an ion with one charge, and of 8.1 percent for one with two.

## Why the blank is not zero {#sec:a3-table-blank}

This is the table for the question of the volume. Without the substance the instrument still prints a number, because something else gives a signal.

| Instrument | What gives a signal without the substance | A test that shows it |
| --- | --- | --- |
| spectrometer | the cup, the water, light on a wrong way | a blank in the same cup, and a cup that lets nothing through |
| glow | the solvent scatters, and other things glow | a blank, and a second colour to excite |
| flame and plasma | a line of another element on the same place, the glow of the flame | a second line of the element |
| infrared | water and carbon dioxide of the air | a record of the empty beam |
| paper and columns | another substance that arrives at the same time | another liquid or another column |
| mass spectrometer | another molecule with the same mass, or the last sample | the pattern of the isotopes, a second fragment, a blank after a strong sample |
| electrode | another ion | a solution with the other ion and without the first |
| the way to the instrument | bottles, water, air and hands | a blank that goes the whole way |

## Cards for the three envelopes {#sec:a3-table-cards}

@fig:a3-instruments-to-print has the fourteen cards of @lab:pik-three-cases. Copy the page, or print it, and cut the cards out. Small children stay away from the scissors, and an adult sits beside an older child.

::: figure fig:a3-instruments-to-print {fig=a3-00-instruments-to-print width=1}
Fourteen instruments on cards. Each card says what one run gives and what it costs. All points and minutes are a model.
:::
