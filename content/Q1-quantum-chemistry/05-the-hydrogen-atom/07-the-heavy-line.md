---
title: The heavy line
---

**A lab on paper.** You need eight numbers, a calculator with nine digits and squared paper. A program read the numbers from the database. No person has compared them with it yet.

## The question

A nucleus sits in the middle of an atom, a hundred thousand times smaller than the atom. No light microscope shows it. Can you *weigh* it, with nothing but the colours of a lamp?

::: lab lab:hat-the-heavy-line (Weigh a nucleus with eight wavelengths) {kind=data data=hydrogen-lines}

All the work here is with numbers. Do not build a lamp for it. A tube with hydrogen needs a voltage that can kill.

The wavelengths of four lines in empty space, for light and for heavy hydrogen [@kramida2024]. The last digit is uncertain by a few units, and in the red line by up to nine.

| Upper level $n$ | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: |
| $\ce{H}$, nm | 656.4632 | 486.2691 | 434.1691 | 410.2899 |
| $\ce{D}$, nm | 656.2824 | 486.1358 | 434.0501 | 410.1775 |

**Your work.**

1. **Before you compute.** Which atom has the shorter waves, and why? Is the shift in nm the same for all four lines? Write down a guess.
2. **The constant of each atom.** For each of the eight numbers compute $R = \dfrac{1}{\lambda}\Big/\left(\dfrac14 - \dfrac1{n^2}\right)$, in 1/cm. One cm is $10^7$ nm. Are the four values of one atom equal?
3. **One number for the shift.** For each line compute $\lambda_\mathrm{H}/\lambda_\mathrm{D} - 1$. You get four small numbers. Take their average.
4. **The mass.** By @eq:hat-mass-factor the number of step 3 is, to a good approximation, $\dfrac{m_\mathrm{e}}{m_\mathrm{H}} - \dfrac{m_\mathrm{e}}{m_\mathrm{D}}$, with the masses of the two nuclei. The proton has $m_\mathrm{e}/m_\mathrm{H} = 1/1836.153$. Find $m_\mathrm{D}/m_\mathrm{e}$, and then $m_\mathrm{D}/m_\mathrm{H}$.
5. **How sure are you?** Change the last digit of one wavelength by one, and see how far the mass moves. Which of the four lines would you trust most?
6. **A forecast.** Tritium has a nucleus of 5497 electron masses. Where is its red line?

:::

::: figure fig:hat-data-lab-lines-plot {fig=q1-05-data-lab-lines-plot width=0.95}
A frame for step 2. Eight points belong into it, four for each atom. The points are not drawn, because they are your work.
:::

## Compare

Do your own work first. These are our numbers.

- **The constants.** For $\ce{H}$: 109,678.7, 109,678.6, 109,678.6 and 109,678.5 per cm. For $\ce{D}$: 109,708.9, 109,708.7, 109,708.6 and 109,708.6. The four values of one atom agree to 2 parts in a million. The two atoms differ by 30, which is 270 parts in a million. No one can take the two for the same.
- **The shift.** 2.755, 2.742, 2.742 and 2.740, each times $10^{-4}$. The average is $2.745 \times 10^{-4}$, one part in 3640. In nm the shifts are *not* equal: 0.181, 0.133, 0.119 and 0.112. A longer wave moves by a larger piece.
- **The mass.** $m_\mathrm{e}/m_\mathrm{H} = 5.446 \times 10^{-4}$. Take the shift away, and $2.701 \times 10^{-4}$ is left. So the nucleus has 3702 electron masses, and that is 2.016 times the proton. Weighed in a trap, it is 1.999 times [@codata2022].
- **How sure.** A change of 0.0001 nm in the red line moves the mass by 2 electron masses. The uncertainties of the red line allow about 30 up or down. The other three lines are better known.
- **The forecast.** The factor for tritium gives 656.232 nm, 0.238 nm from the red line of light hydrogen.

**What the data say.** The colour of the light tells the mass of the nucleus to 1 %. No atom was put on a scale for it, and none was touched.

**What stays.** Our mass is 0.9 % too large, and the four lines do not scatter around the true value. All four are on one side. So this is no error of chance. Is it the equation, which leaves out relativity and the spin? No. These move the lines of both atoms by nearly the same part, and so they drop out of the ratio. The cause sits in the numbers of the table. The red line has seven fine parts, and there is more than one way to take their average. For deuterium the database gives the plain average of the fine levels. For hydrogen its level $n = 2$ lies 6 millionths of an eV above the plain average. So we compared two averages that were not made in the same way.

**Like with like.** One fine part of the red line was measured in both atoms: 656.466464 nm in light hydrogen and 656.287893 nm in heavy hydrogen [@kramida2024]. The shift is $2.7209 \times 10^{-4}$. For so good a number the short formula of step 4 is too rough. Use @eq:hat-mass-factor for both atoms:
$$ \frac{\lambda_\mathrm{H}}{\lambda_\mathrm{D}} = \frac{1 + m_\mathrm{e}/m_\mathrm{H}}{1 + m_\mathrm{e}/m_\mathrm{D}}. $$
The nucleus comes out with 3670.4 electron masses. The trap says 3670.5. It is the same simple equation with the same mass of the proton, and the error has gone from one part in a hundred to a few parts in 100,000. The equation leaves the same rest in both atoms, 4.8 parts in a million, and in the ratio nothing of it is left.

**The question at the end.** You used the mass of the proton as an input. Suppose that nobody had told you. Could you find both masses from the eight numbers? Try to write down two equations, and see what is missing.
