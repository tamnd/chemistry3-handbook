---
title: Solutions
---

## Check yourself

::: answer chk:irn-which-lines
1. A is methanol: it has a line above 3500, and only an O-H bond gives one. B is formaldehyde: it has six lines, one of them strong near 1850, for C=O. C is ethane: nothing but C-H bonds, so there is a group near 3000, a small one near 1500, and little else.
2. In row A, at the O-H line. In the liquid the O-H bond holds on to a neighbour, and its band falls by some hundreds of cm⁻¹.
3. It did not find it. Your friend chose it.
:::

::: answer chk:irn-factor
1. @chkratios The first row does not fit. After the common factor it is @chkoh cm⁻¹ too high.
2. B3LYP, with the small or the large set. The spread of the ratios is too large to tell 0.960 from 0.967.
3. Nothing. One number for one row always fits. (The row is the O-H stretch of methanol, and the bands are those of the liquid. The hydrogen bonds make this misfit.)
:::

::: answer chk:irn-change-mind
A makes you surer: dimethyl ether is a gas in a room, and ethanol a liquid. B makes you surer: another method has other errors. C says nothing, because both candidates have CH₃ groups. D makes you doubt: neither candidate has a line near 1720, so a third substance is there, or the sample is another one. E says nothing. All pairs got better together, and the order is the same.
:::

::: answer chk:irn-sigma-delta
@chksigma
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

::: answer exr:irn-scale-five
@a_five
:::

::: solution exr:irn-scale-five
@s_five
:::

::: answer exr:irn-sigma-to-delta
@a_sd
:::

::: solution exr:irn-sigma-to-delta
@s_sd
:::

::: answer exr:irn-which-row
*(a)* Y. *(b)* Methanol has 12 lines, the other two have 21. *(c)* X is methanol, Z ethanol.
:::

::: solution exr:irn-which-row
@s_row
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
@a_af
:::

::: solution exr:irn-acetone-to-formaldehyde
@s_af
:::

::: answer exr:irn-mean-over-shapes
@a_ms
:::

::: solution exr:irn-mean-over-shapes
@s_ms
:::

::: answer exr:irn-two-ways-to-pair
@a_tw
:::

::: solution exr:irn-two-ways-to-pair
@s_tw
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
@a_hw
:::

::: hint exr:irn-heavy-water
A wave goes with the square root of $k/\mu$, and $k$ is the same for both. So you need only the root of a ratio.
:::

::: answer exr:irn-how-large-a-spread
*(a)* 1.6, 7.4 and 90. *(b)* $d = 3.03\,s$. *(c)* Ten lines. *(d)* Too much. *(e)* @a_three
:::

::: hint exr:irn-how-large-a-spread
Take the logarithm of 100 first. For (d) think of a method that sets all carbon atoms beside oxygen 5 ppm too high.
:::

::: answer exr:irn-high-and-low
@a_hl
:::

::: hint exr:irn-high-and-low
Use @eq:irn-best-factor twice, with two and with four rows. For (d) count the numbers that you fit, and the numbers that are left to test you.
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
