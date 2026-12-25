---
title: A Tube Inside a Tube
---

A balance needs a powder and a good deal of patience. Today the same question is often put to a liquid, in an instrument that stands in nearly every chemistry department: the NMR spectrometer. The method carries the name of Dennis Evans, who published it in 1959 [@evans1959]. We know that paper by its title only, and describe the method as it is used today [@asik2020].

## One substance, two lines {#sec:spn-two-lines}

In NMR each hydrogen nucleus of a molecule answers at a frequency that depends on the field at its place. Chemists use this to see which atoms are neighbours in a molecule. Here we use it for something simpler. The nucleus is a probe that says: *so strong is the field where I am.*

::: figure fig:spn-tube-in-tube {fig=i2-06-tube-in-tube width=1}
A narrow tube stands inside a wide one. The same solvent with the same marker is in both. Only in the outer tube there is also the complex.
:::

A solution with single electrons becomes a weak magnet in the field of the instrument, exactly like the powder in the tube of Gouy. Its own small field adds to the large one. So a molecule of the marker that swims in the outer tube feels a little more field than its sister in the inner tube. The two sisters have the same atoms and the same bonds. In a spectrum of the marker you would expect one line, and there are two.

::: figure fig:spn-two-lines {fig=i2-06-two-lines-where-one-was width=1}
The line of the marker, computed. Above there is no complex, and both tubes give the same line. Below, the outer tube holds nickel(II), and its line has moved by 0.37 ppm. The scale grows to the left, as usual in NMR.
:::

The unit *ppm* means millionths of the field. A shift of 0.37 ppm is little, but a line of an NMR spectrum is narrow, and one can read such a shift without effort.

## From hertz to electrons {#sec:spn-from-hertz}

How far does the line move? It must depend on two things: how strong the magnet of one mole is, and how many moles are in a cubic centimetre.

::: law law:spn-evans-shift (The shift of Evans) {lean="none: a law of measurement"}
In a long tube along the field, a solution with the concentration $c$ of a complex moves the lines of everything in it by the share
$$\frac{\Delta f}{f} = \frac{4\pi}{3}\,c\,\chi_\mathrm{m}$$
of the frequency $f$ of the instrument, with $c$ in $\unit{mol/cm^3}$ and $\chi_\mathrm{m}$ in $\unit{cm^3/mol}$.
:::

::: figure fig:spn-hertz {fig=i2-06-hertz-to-electrons width=1}
The way back, from what one reads to the number of single electrons. The last two steps are those of @sec:spn-staircase.
:::

::: example ex:spn-evans-shift (A shift of 148 hertz)
*The question.* A solution holds 20 mmol/L of a nickel(II) complex. At 400 MHz the line of the marker outside lies 148 Hz from the line inside. The temperature is 287 K. How many single electrons has the nickel?

*The shift.* $148\ \unit{Hz} / 400 \times 10^6\ \unit{Hz} = 0.370 \times 10^{-6}$, or 0.370 ppm.

*The concentration.* A litre has 1000 cubic centimetres, so 20 mmol/L are $2.0 \times 10^{-5}\ \unit{mol/cm^3}$.

*The susceptibility.* From the law,
$$\chi_\mathrm{m} = \frac{3}{4\pi} \times \frac{0.370\times10^{-6}}{2.0\times10^{-5}} = 4.42\times10^{-3}\ \unit{cm^3/mol}.$$

*The moment.* $2.828 \times \sqrt{0.00442 \times 287} = 3.18$. That is the value of nickel(II) with two single electrons, as in @ex:spn-nickel-too-high.

*What it says.* The numbers of this example are not from a spectrum. We went the other way and computed the shift from the value of the powder in 1929. Real shifts have the same size: in a paper of 2025 three complexes of nickel, iron and manganese moved the line by 0.07, 0.17 and 0.30 ppm, and the authors found moments of 3.1, 5.0 and 5.9 from them [@skavenborg2025].
:::

What do the three moments of that paper say? Two single electrons, four and five. All three ions have high spin or no choice.

::: remark
**Where the errors sit.** The moment goes with the root of the shift, so an error of 4 % in the concentration gives only 2 % in the moment. The closed shells push here too, and one corrects for them as before. A more dangerous thing is a complex that falls apart in the solution. Then the lines report honestly about something that is no longer the substance in the bottle.
:::

There is one more use. If one knows the metal and its moment, one can turn the law round and find the *concentration* from the shift. This has been done with ions of the lanthanides in samples of tissue [@hingorani2013].

::: figure fig:spn-check-shift {fig=i2-06-check-read-the-shift width=1}
Two solutions with 20 mmol/L each and at the same temperature. The small line belongs to the inner tube, the tall one to the outer tube. One solution holds nickel(II) and the other manganese(II).
:::

::: check chk:spn-shift
Look at @fig:spn-check-shift.

1. Which solution holds the manganese? Say how you see it without any computation.
2. By which factor do the two shifts differ? Which factor would the spins only give?
3. Where would the tall line be if the concentration in A were only 10 mmol/L?
4. A third solution, with a complex of cobalt(III) with six ammonia, shows one line. Is the instrument broken?
:::
