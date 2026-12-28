---
title: Solutions
---

## Check yourself

::: answer chk:irn-which-lines
1. A is methanol: it has a band above 3500, and only an O-H bond gives one. B is formaldehyde: its band at 1746 is the C=O bond. C is ethane: nothing but C-H bonds, so there is a group near 3000, two bands near 1400, and little else.
2. In row A, the band at 3681. In the liquid the O-H bond holds on to a neighbour, and its band falls by some hundreds of cm⁻¹.
3. It did not find it. Your friend chose it.
:::

::: answer chk:irn-factor
1. From the highest band to the lowest: 0.958, 0.954, 0.943, 0.960, 0.978 and 0.974. The C=O row lies farthest below, and the row at 1249 farthest above. Both are nearly 2 % away.
2. Hartree-Fock. With the small set its factor is 0.899, and with the large one 0.910.
3. Nothing. One number for one row always fits.
:::

::: answer chk:irn-change-mind
A makes you surer: dimethyl ether is a gas in a room, and ethanol a liquid. B makes you surer, for another method has other errors. We did this test: with PBE/6-31G* and its factor 0.986, bottle A has 0.63 for the ether and 0.23 for anti ethanol, and bottle B has 0.27 and 0.37. (With Hartree-Fock the order of bottle A is wrong, as you saw.) C says nothing, because both candidates have CH₃ groups. D makes you doubt: neither candidate has a line near 1720, so a third substance is there, or the sample is another one. E makes you a little surer: the width did not choose the winner. But look at the distance too. In bottle B it stays small, 0.43 against 0.37.
:::

::: answer chk:irn-sigma-delta
1. It has the largest shift of the five, for both ways turn the scale round.
2. No. The field can mix an empty orbital with a full one, and then the nucleus feels more than the field of the magnet. A carbon atom of C=O is a good guess.
3. All five shifts move by the same number of ppm, the difference of the two references. The distances between the five stay, and their order too.
:::

::: answer chk:irn-how-many-lines
1. Carbon lines: propane two, propene three, acetic acid two. In a stiff shape the three protons of a CH₃ group have two different shieldings here: one proton lies in the mirror plane, and two stand at its sides.
2. For the proton on oxygen in acetic acid. It sits in a strong hydrogen bond or wanders from molecule to molecule.
3. Nothing about propane. By the mirror the two groups are the same. The 0.02 ppm is the roughness of the calculation: the shape was not brought to the lowest point to the last digit, and the integrals are sums over a grid.
:::

::: answer chk:irn-decide
In case 1 you can name A: its misfit is as large as on known molecules, and that of B is five times larger. In case 2 you can name none: both misfits are inside the spread. In case 3 look for a third candidate. A is better than B, but both are far worse than the method is on known molecules.
:::

## First steps

::: answer exr:irn-scale-six
*(a)* 2849, 2800, 1778, 1499, 1227 and 1150. *(b)* The largest miss is 32 cm⁻¹, at C=O. *(c)* Only a little worse.
:::

::: solution exr:irn-scale-six
*(a)* From the highest wave to the lowest: 2849, 2800, 1778, 1499, 1227 and 1150 cm⁻¹.

*(b)* Forecast minus band: $+6$, $+18$, $+32$, $-1$, $-22$ and $-17$ cm⁻¹. In per cent: $+0.2$, $+0.6$, $+1.8$, $-0.1$, $-1.8$ and $-1.5$.

*(c)* The largest misfit goes from 26 to 32 cm⁻¹. The second result tells you more. The factor 0.957 has seen the six bands before. For an unknown molecule you have no bands to fit, so you are in the position of the factor 0.960.
:::

::: answer exr:irn-which-is-missing
*(a)* An overtone. *(b)* Carbon dioxide. *(c)* Hydrogen bonds. *(d)* Rotation.
:::

::: solution exr:irn-which-is-missing
*(a)* It is the overtone of the C=O band: 3400 is a little less than twice 1712. A valley that is a perfect bowl gives no overtone (@law:irn-no-band).

*(b)* This band belongs to another substance. Carbon dioxide has its strong band near 2350 cm⁻¹. Here the missing line tells you of a second substance, but only because you know a gas of the air that fits. The place decides, and not the missing line.

*(c)* The O-H bond of a molecule in the liquid holds on to a neighbour. Its spring gets softer, and the band falls. The program had one molecule without neighbours.

*(d)* In a gas the molecules turn freely. With the step in the swing the turning changes too, and each change gives its own line. The program held the molecule at rest.
:::

## Two ideas at once

::: answer exr:irn-best-part
*(b)* 0.955 and 0.966. *(c)* The second one: 15 cm⁻¹ in place of 26. *(d)* When all $r_i$ are equal.
:::

::: solution exr:irn-best-part
*(a)* $\sum(1-fr_i)^2 = n - 2f\sum r_i + f^2\sum r_i^2$. The slope is $-2\sum r_i + 2f\sum r_i^2$, and it is zero for $f = \sum r_i/\sum r_i^2$.

*(b)* In cm⁻¹: $f = (1000\times1020 + 3000\times3150)/(1020^2+3150^2) = 0.955$. As parts: $r = 1.020$ and $1.050$, so $f = 2.070/2.143 = 0.966$.

*(c)* The second one. At 1000 the misfit is $1000 - 0.966\times1020 = 15$ cm⁻¹, and with the first factor it is 26. The price stands at 3000: 43 in place of 8.

*(d)* When all $r_i$ are the same number $r$. Then both give $1/r$, and nothing is left over.
:::

::: answer exr:irn-acetone-to-formaldehyde
*(a)* 0.957. *(b)* 2, $-10$, $-27$, 5, 26 and 20 cm⁻¹, from the highest band to the lowest. *(c)* Nearly the same as with its own factor.
:::

::: solution exr:irn-acetone-to-formaldehyde
*(a)* Above: $3018.5\times3166 + \ldots + 777\times786 = 16.762$ million. Below: $3166^2 + \ldots + 786^2 = 17.509$ million. So $f = 0.957$. Acetone itself is left with misfits of $-12$, $-15$, 13, 24 and 25 cm⁻¹.

*(b)* From the highest band to the lowest the forecasts are 2841, 2792, 1773, 1495, 1223 and 1147 cm⁻¹. Band minus forecast: 2, $-10$, $-27$, 5, 26 and 20 cm⁻¹.

*(c)* The right guess is 30. With formaldehyde's own factor the misfits were 2, $-9$, $-26$, 6, 26 and 21. Nothing is lost, for the two factors agree in the third decimal.

*(d)* The factor of acetone has seen no band of formaldehyde, so all six misfits are a test. But the two molecules are close relatives: both have a C=O bond and C-H bonds and nothing else that is stiff. For a molecule with other bonds you know less. The factor 0.960 of many molecules is the safer choice there.
:::

::: answer exr:irn-mean-over-shapes
*(a)* 2.7 ppm. *(b)* 1.9 ppm. *(c)* 1.1 ppm. *(d)* By these numbers.
:::

::: solution exr:irn-mean-over-shapes
*(a)* Gauche has two of three shapes, so the line stands $\tfrac23\times4 = 2.7$ ppm from the anti shift.

*(b)* $RT = 2.478$ kJ/mol, and each gauche shape counts $e^{-2/2.478} = 0.446$. The share of gauche is $0.892/1.892 = 0.47$, so the line stands 1.9 ppm away.

*(c)* $RT = 1.247$ kJ/mol, and each gauche shape counts 0.201. The share is $0.402/1.402 = 0.29$, and the line stands 1.1 ppm away.

*(d)* He is wrong by 2.7, 1.9 and 1.1 ppm. Whether this matters depends on the spread of his way on known molecules. If the spread is 1 ppm, the second shape is the larger error. If it is 5 ppm, he will not see the difference.
:::

::: answer exr:irn-a-width-that-hides
*(b)* At $w = \sqrt3\,d$ the dip is gone. *(c)* 139 cm⁻¹. The weak one is hidden much sooner. *(d)* Only on the paper of a real instrument, and in your choice.
:::

::: solution exr:irn-a-width-that-hides
*(b)* One bell has the form $1/(1+u^2)$ with $u = x/(w/2)$. Its second derivative has the sign of $3u^2 - 1$. In the middle both bells have the same $u = d/w$, and their slopes cancel. If $3d^2/w^2 > 1$, both bend upward there, so the middle is a dip. This holds as long as $w < \sqrt3\,d$.

*(c)* $\sqrt3\times80 = 139$ cm⁻¹. The strengths are 1.4 and 12.8. The foot of the strong bell climbs steeply where the weak one has its top, so the weak top is lost earlier. We tried it with a program: from a width of about 48 cm⁻¹ on, the weak line has no top of its own.

*(d)* In the formula $w$ is a number that somebody puts in. In the computed motion there is no width: one molecule at rest has a sharp line. On the paper of an instrument the width is real, and it comes from neighbours, from collisions and from the turning of the molecules.
:::

::: answer exr:irn-read-the-methods
*(b)* B3LYP/6-31G*; for PBE 0.986. *(c)* Look for half of it first: a missing line is no impurity. *(d)* Is it from the same method and set?
:::

::: solution exr:irn-read-the-methods
*(a)* For example, any five of these:

- the functional and the set for the infrared spectrum, and the same for the shieldings;
- the shape at which each was computed, and if it was a lowest point;
- which shapes of the molecule were counted, and with which shares;
- the solvent, the width of the drawn bands, and the molecule behind the 184.1;
- which nuclei were left out, and which other candidates were tried.

*(b)* For B3LYP/6-31G*. With PBE/6-31G* the factor is 0.986. At 1700 cm⁻¹ the difference is 44 cm⁻¹.

*(c)* The file has no overtones and no sums. Look for a strong band near 935 cm⁻¹, or for two bands with the sum 1870. Only then think of another substance.

*(d)* Is 184.1 the shielding of tetramethylsilane by the same method, with the same set? And is 9 ppm much? That depends on the spread on known molecules, which is not given.

*(e)* For example: "Of the three structures that we compared, only this one has all misfits within the spread that the method shows for known molecules."
:::

## An evening each

::: answer exr:irn-heavy-water
*(a)* 0.733, so 2752 cm⁻¹. *(b)* 0.528. *(c)* Measured: 0.742 and 0.539. *(d)* The heavier molecule sits lower in the valley.
:::

::: hint exr:irn-heavy-water
A wave goes with the square root of $k/\mu$, and $k$ is the same for both. So you need only the root of a ratio. For (d) draw a valley that gets wider at the top, and put in two lowest levels.
:::

::: answer exr:irn-how-large-a-spread
*(a)* 1.6, 7.4 and 90. *(b)* $d = 3.03\,s$. *(c)* Ten lines. *(d)* Too much.
:::

::: hint exr:irn-how-large-a-spread
Take the logarithm of 100 first. For (d) think of a method that sets all carbon atoms beside oxygen 5 ppm too high.
:::

::: answer exr:irn-high-and-low
*(a)* 0.954 for the stretches and 0.969 for the bends. *(b)* 20 cm⁻¹ in place of 26. *(d)* No numbers are left to test you.
:::

::: hint exr:irn-high-and-low
Use @eq:irn-best-factor twice, with three rows each time. For (d) count the numbers that you fit, and the numbers that are left to test you.
:::

::: answer exr:irn-error-of-the-reference
*(a)* Each shift gets 4 ppm larger, and the difference of two shifts stays as it was. *(b)* Nothing. *(c)* All points move by the same step. The slope $b$ stays, and the constant $a$ takes up the error. *(d)* The first one.
:::

::: hint exr:irn-error-of-the-reference
Write $\sigma_\mathrm{ref} + 4$ in place of $\sigma_\mathrm{ref}$, and see where it ends up.
:::

::: answer exr:irn-spectrum-of-a-mixture
*(a)* $\varepsilon = (1-x)\,\varepsilon_\mathrm{ether} + x\,\varepsilon_\mathrm{ethanol}$. *(b)* The ratio $x/(1-x)$ gets the same factor. *(c)* The measured curves of the two pure gases. You no longer need any computed strength. *(d)* For the question whether ethanol is there at all, and for the choice of the bands to measure.
:::

::: hint exr:irn-spectrum-of-a-mixture
The law of Lambert and Beer adds. Which number of the fit stands beside $x$ in each term?
:::
