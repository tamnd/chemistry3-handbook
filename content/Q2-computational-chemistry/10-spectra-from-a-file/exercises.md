---
title: Problems
---

If a problem does not say it, the computed waves come from B3LYP/6-31G*, and the factor is 0.960. Those of formaldehyde are our own run, and those of other molecules were computed by others [@cccbdbwaves2022]. More problems with shieldings will follow (@rem:irn-shifts-to-come).

::: exercise exr:irn-scale-six {level=1 kind=computation}
Take the six computed waves of formaldehyde from the table in Section 2.

*(a)* Multiply each wave by 0.960, the factor of many molecules, and round to whole numbers.

*(b)* How far is each forecast from its band, in cm⁻¹ and in per cent?

*(c)* Formaldehyde's own best factor is 0.957, and with it the largest misfit is 26 cm⁻¹. How much worse is the factor of others? Which of the two results tells you more about an unknown molecule?
:::

::: exercise exr:irn-which-is-missing {level=1 kind=context}
Say for each band why the computed row has no line there, or why its line stands somewhere else.

*(a)* A film of acetone has a weak band at 3400 cm⁻¹.

*(b)* The film of dimethyl ether has a weak band at 2340 cm⁻¹. (Which gas of the air has a band there? See @sec:ifr-silent.)

*(c)* Liquid methanol has a broad band at 3328 cm⁻¹, but one molecule by itself has a sharp band at 3681.

*(d)* A curve of a gas has a row of narrow lines on both sides of the place where one computed line stands.
:::

::: exercise exr:irn-best-part {level=2 kind=derivation}
In @der:irn-best-factor each misfit counts in cm⁻¹. Somebody says that each misfit should count as a *part* of its band.

*(a)* Write $r_i = \omega_i/\tilde\nu_i$. Show that the sum of the squares of $1 - f r_i$ is smallest for $f = \sum r_i/\sum r_i^2$.

*(b)* Two bands stand at 1000 and 3000 cm⁻¹, and the computed waves are 1020 and 3150. Find $f$ in both ways.

*(c)* Which way do you choose if you care about the band near 1000? What is its misfit in both ways?

*(d)* When do both ways give the same factor?
:::

::: exercise exr:irn-acetone-to-formaldehyde {level=2 kind=data}
**Guess the error first.** You fit a factor to five bands of acetone, and then use it for formaldehyde. How large will the largest misfit be: 10, 30 or 100 cm⁻¹? Write down your guess.

| acetone | | | | | |
| --- | ---: | ---: | ---: | ---: | ---: |
| band of the gas [@shimanouchi1972] | 3018.5 | 1731 | 1363.5 | 1215.5 | 777 |
| computed [@cccbdbwaves2022] | 3166 | 1824 | 1411 | 1245 | 786 |

*(a)* Find $f$ for acetone.

*(b)* Use it for the six B3LYP waves of formaldehyde (table in Section 2). What are the misfits?

*(c)* Compare with your guess, and with the misfits after formaldehyde's own factor.

*(d)* Why is *(b)* a fairer test than @ex:irn-formaldehyde? And why should one more molecule not make you sure?
:::

::: exercise exr:irn-mean-over-shapes {level=2 kind=computation}
Suppose that a carbon line of ethanol differs by 4 ppm between the anti shape and the gauche shapes. (The 4 is a number for this problem.) There is one anti shape, and there are two gauche shapes.

*(a)* How far from the anti shift does the line stand, if all three shapes have the same energy?

*(b)* And if gauche lies 2 kJ/mol higher, at 298 K?

*(c)* And at 150 K?

*(d)* A colleague computes only the anti shape. How wrong is he in these three cases? How would you find out if this matters?
:::

::: exercise exr:irn-a-width-that-hides {level=2 kind=estimation views=true}
Two lines of equal strength stand at a distance $d$. Each gets the bell of @eq:irn-curve with the width $w$.

*(a)* Guess first: how wide must the bells be before the two tops melt into one?

*(b)* Show that in the middle between the lines the curve has a dip as long as $w < \sqrt3\,d$. (Look at the sign of the second derivative of one bell at the distance $d/2$.)

*(c)* The two lowest lines of formaldehyde stand 80 cm⁻¹ apart. Which width hides them for sure, if they were equally strong? In fact their strengths are 1.4 and 12.8 km/mol. Is the weak one hidden sooner or later?

*(d)* *Formula, motion, curve.* Say what the width is in the formula, in the motion of the atoms, and on the paper. In which of the three does it exist at all?
:::

::: exercise exr:irn-read-the-methods {level=2 kind=context}
**Read the methods paragraph.** This one is invented, and no group has written it.

> "The infrared spectrum of the product was computed with density functional theory and scaled by 0.96. It agrees well with the measured spectrum of the solution (Figure 4). A band at 1870 cm⁻¹, which is missing in the computed spectrum, shows an impurity. The carbon shifts were obtained by subtracting the shieldings from 184.1 ppm. The largest error is 9 ppm. The structure is therefore certain."

*(a)* Which facts do you need to repeat this work? Find at least five that are missing.

*(b)* For which method and set does 0.96 fit? What if they used PBE?

*(c)* What do you say about the band at 1870?

*(d)* What do you ask about the 184.1, and about the 9 ppm?

*(e)* Write a better last sentence.
:::

::: exercise exr:irn-heavy-water {level=3 kind=derivation}
A nucleus with one more neutron changes the mass and not the cloud. So one set of curvatures serves for H₂O and for D₂O. Take $m_\mathrm H = 1.008$, $m_\mathrm D = 2.014$, $m_\mathrm O = 15.999$ and an angle of 104.5°. The gas of H₂O has its bands at 3756, 3657 and 1595 cm⁻¹, and that of D₂O at 2788, 2671 and 1178 [@shimanouchi1972].

*(a)* In the motion with one bond long and one short, the mass that counts is $\mu$ with
$$ \frac1\mu = \frac1{m_\mathrm H} + \frac{1-\cos\theta}{m_\mathrm O}. $$
The highest band belongs to this motion. By which number do the masses by themselves multiply it? Where do you expect the band of D₂O?

*(b)* The other two motions mix the stretch and the bend. For them only the product is simple, and the angle falls out:
$$ \left(\frac{\omega_1'\omega_2'}{\omega_1\omega_2}\right)^2 = \frac{D(m_\mathrm D)}{D(m_\mathrm H)}, \qquad D(m) = \frac1m\left(\frac1m + \frac2{m_\mathrm O}\right). $$
By which number do the masses by themselves multiply the product of the two waves?

*(c)* Compare both numbers with the measured bands.

*(d)* Both measured ratios miss your numbers to the same side. Why? Think of the second error in @sec:irn-two-gaps, and of the lowest level of the heavier molecule.
:::

::: exercise exr:irn-how-large-a-spread {level=3 kind=estimation}
Two candidates have computed lines that differ by $d$. The method has the spread $s$ on known molecules. The measured line lies on the forecast of candidate A.

*(a)* If the errors follow a bell curve, the odds of A over B from this line are $\mathrm e^{d^2/(2s^2)}$. What are they for $d = s$, $2s$ and $3s$?

*(b)* You want odds of 100 to 1. Which $d$ do you need?

*(c)* With $n$ lines, each with the same $d$, and errors that have nothing to do with each other, the exponents add. How many lines with $d = s$ give 100 to 1?

*(d)* In truth the errors of one molecule often go to the same side. Does (c) then give too much confidence or too little?
:::

::: exercise exr:irn-high-and-low {level=3 kind=data}
Take the six waves of formaldehyde with B3LYP/6-31G* and their bands from Section 2.

*(a)* Three motions change the length of a bond: the two CH stretches and the C=O stretch. The three others bend the molecule. Fit one factor to the three stretches, and another to the three bends.

*(b)* What is the largest misfit now, and what was it with a single factor?

*(c)* Why could a stretch need a smaller factor than a bend? Think of the second error in @sec:irn-two-gaps.

*(d)* With six factors every misfit is zero. Why is this no success? How many factors would you allow for a molecule with 21 waves?
:::

::: exercise exr:irn-error-of-the-reference {level=3 kind=estimation views=true}
Suppose that a program makes an error of 4 ppm in the shielding of tetramethylsilane, and no error in any other molecule.

*(a)* What happens to the shift of each carbon atom by the first way? And to the *difference* of two shifts?

*(b)* What happens by the second way, if tetramethylsilane is not among the known molecules?

*(c)* *Table, drawing, formula.* Draw computed shift against measured shift for a program that is right but for this error. Then say what it does to $a$ and to $b$ in @eq:irn-line, if you put in the shifts of the first way.

*(d)* A misfit has the same sign and size for all carbon atoms. A second one grows with the shift. Which of the two do you blame on the reference?
:::

::: exercise exr:irn-spectrum-of-a-mixture {level=3 kind=context}
A gas flask holds dimethyl ether and an unknown part of ethanol vapour. You have the computed lines of both.

*(a)* How do you compute the curve of the mixture? Write it with $x$ for the part of ethanol.

*(b)* Your strengths may be wrong by a factor of 1.5. What does this do to an $x$ that you get from a fit?

*(c)* With pure samples of both you could do much better. What would you measure, and what would you no longer need?

*(d)* For which question about the flask is the calculation good enough?
:::
