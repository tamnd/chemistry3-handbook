---
title: Too high by the same part
---

You wrote down a guess before Section 1: too high or too low, and the same number of cm⁻¹ or the same part? Now lay the six lines of formaldehyde beside the six bands of the gas.

## All lines miss to the same side {#sec:irn-too-high}

| measured in the gas | HF | B3LYP | PBE |
| ---: | ---: | ---: | ---: |
| 2843 | 3233 | 2968.2 | 2855 |
| 2782.5 | 3161 | 2917.0 | 2819 |
| 1746 | 2027 | 1851.6 | 1800 |
| 1500 | 1679 | 1561.7 | 1517 |
| 1249 | 1383 | 1277.7 | 1238 |
| 1167 | 1336 | 1197.7 | 1152 |

Table: The six waves of formaldehyde in cm⁻¹. Measured bands from [@shimanouchi1972]. The waves with B3LYP are our own run, those with HF and PBE were computed by others [@cccbdbwaves2022]. All of them have the set 6-31G*, and each one stands at the lowest point of its own method.

Go down the column of B3LYP first. Every number is too high. The misfit is about 30 cm⁻¹ for the two lowest bands and 135 for one of the highest, so it is not the same number. Divide instead: each computed wave is between 2.3 and 6.0 % too high. That is much closer to one number, though it is not one number yet.

Hartree-Fock has the same pattern, but larger: 134 to 390 cm⁻¹ too high, or 11 to 16 %. PBE is different. Its waves miss by $-1.3$ to $+3.1$ %, and the two lowest ones are too *low*. @fig:irn-over-measured shows all three methods.

::: figure fig:irn-over-measured {fig=q2-10-computed-over-measured width=1}
Computed wave against measured band for the six motions of formaldehyde, with three methods and the set 6-31G*. On the dashed line the two are equal. Rings: our own run. Triangles: computed by others [@cccbdbwaves2022]. Each full line goes through zero and fits its six points best.
:::

The points of each method lie near a straight line through zero. The line of Hartree-Fock is the steepest. Is this only so for formaldehyde? For many molecules, the waves of Hartree-Fock with this set are about 11 % too high, those of B3LYP about 4 %, and those of PBE between 1 and 2 % [@cccbdbscale2022].

Can you trust the waves of others? We made one test. The same source has formaldehyde with B3LYP/6-31G* too, and its six waves differ from ours by 2.3 cm⁻¹ at most. The two programs are different, and so are the points where the two walks downhill ended.

## One number for all lines {#sec:irn-factor}

If all lines are too high by the same part, one number can bring all of them down.

::: definition def:irn-scale (Scale factor) {concept=scale-factor lean="none: a rule of thumb that is fitted to measured bands"}
A **scale factor** $f$ belongs to a method and a set of functions. It turns a computed wave $\omega$ into a forecast for the band:
<!-- chb:allow U003 the omega here is a computed wavenumber in 1/cm, the units are those of the text -->
$$ \tilde\nu_\mathrm{band} \approx f\,\omega . $$ {#eq:irn-scale}
:::

Which $f$ is the best one? For each band $i$ there is a misfit $\tilde\nu_i - f\omega_i$. As in @def:cur-sum-of-squares we want the sum of the squares of the misfits to be as small as it can be.

::: derivation der:irn-best-factor (The best factor) {lean="none: the lowest point of a parabola, two lines of algebra"}
Call the sum of the squares $S$. Multiply it out:
<!-- chb:allow U003 the omega here is a computed wavenumber in 1/cm, the units are those of the text -->
$$ S(f) = \sum_i(\tilde\nu_i - f\omega_i)^2 = \sum_i\tilde\nu_i^2 - 2f\sum_i\tilde\nu_i\omega_i + f^2\sum_i\omega_i^2 . $$
This is a parabola in $f$ that opens upward. Its slope is $-2\sum\tilde\nu_i\omega_i + 2f\sum\omega_i^2$. At the lowest point the slope is zero, so
<!-- chb:allow U003 the omega here is a computed wavenumber in 1/cm, the units are those of the text -->
$$ f = \frac{\sum_i\tilde\nu_i\,\omega_i}{\sum_i\omega_i^2} . $$ {#eq:irn-best-factor}
:::

A high wave counts more than a low one here, because its misfit in cm⁻¹ is larger. Keep this in mind when you care about the low waves.

::: example ex:irn-formaldehyde (Six bands, one factor)
What is the best factor for B3LYP/6-31G* and the six bands of the table?

*The two sums.* Above: $2843\times2968.2 + 2782.5\times2917.0 + \ldots = 25.124$ million. Below: $2968.2^2 + 2917.0^2 + \ldots = 26.253$ million. So $f = 0.957$.

*What is left?* Multiply each wave by $f$ and compare again. The misfits are now 2, $-9$, $-26$, 6, 26 and 21 cm⁻¹, from the highest band to the lowest. Before, the largest one was 135.

*Look back.* One number has repaired six, but not to the last bit. For Hartree-Fock the same sums give $f = 0.880$, and for PBE $f = 0.991$.
:::

```go file=examples/Q2/spectrum/spectrum.go region=factor
// BestFactor gives the factor f with the smallest sum of squares of band - f*computed.
func BestFactor(bands, computed []float64) float64 {
    var above, below float64
    for i, w := range computed {
        above += bands[i] * w
        below += w * w
    }
    return above / below
}
```

On the web page of this book @fig:irn-one-factor has a slider for $f$. Move it from 1 downward and watch all six lines walk to the right, the high ones faster than the low ones.

::: figure fig:irn-one-factor {fig=q2-10-one-factor-moves-all width=1 interactive=one-factor-moves-all}
The six bands of formaldehyde, measured, and the lines of B3LYP/6-31G* before and after the factor 0.957.
:::

## Two errors in one number {#sec:irn-two-gaps}

Why does a single number do so well? The factor hides two errors, and only one of them belongs to the method.

*The method makes the valley too narrow.* With Hartree-Fock the two electrons of a bond sit at the same atom in half of all looks, however far the atoms are apart (@sec:pic-half-and-half). When the bond gets longer, this costs more and more. So the wall of its valley is too steep, and its curvature is too large.

*The valley is no bowl.* The computed wave $\omega$ comes from the curvature at the lowest point. The measured band is a step from the lowest level to the next. In a real valley, which gets wider at the top, this step is shorter (@sec:shk-shorter-steps). This would be so with a perfect method too.

For hydrogen chloride we can take the two apart, because the true curvature is known from its many measured lines (@fig:irn-two-gaps). (The gas burns eyes, skin and lungs [@pubchem2026].)

::: figure fig:irn-two-gaps {fig=q2-10-two-gaps-one-factor width=1}
Hydrogen chloride. The true curvature at the lowest point would give 2991 cm⁻¹ [@huberherzberg2026], and the band stands at 2886 [@exomolhcl]. HF/6-31G* gives 3186 and B3LYP/6-31G* gives 2935, both computed by others [@cccbdbwaves2022].
:::

First the shape of the valley. The ratio of 2886 and 2991 is 0.965. So for this bond even a perfect curvature needs a factor of 0.965. Now the method. Hartree-Fock gives 3186, which is 195 cm⁻¹ above the true curvature. Its valley is too narrow, as we said. The two errors add up to 300 cm⁻¹.

B3LYP gives 2935. This is 56 *below* the true curvature, so here the valley of the method is a little too wide. But it is still 49 above the band. The two errors have opposite signs, and a part of one hides the other.

So a factor of 1 is not the sign of a perfect method. A perfect method gets the curvature right, and its lines are still a few per cent above the bands. When a cheap method has a factor near 1, two errors cancel each other. PBE with its 0.991 is such a case.

Now go back to the six bands of formaldehyde. @fig:irn-misfit shows what no single factor can repair.

::: figure fig:irn-misfit {fig=q2-10-misfit-after-the-factor width=1}
What is left after the best factor for formaldehyde, band by band: measured band minus scaled wave, for three methods with the set 6-31G*. Each method has its own factor.
:::

With B3LYP the wave of the C=O stretch was 6.0 % too high, and those of the two lowest motions only 2.6 and 2.3 %. One factor must lie between them. So it takes too little from C=O and too much from the two others. No single factor repairs this. The other two methods have the same weak point: 37 cm⁻¹ are left at C=O for both of them. And look at the height of the bars. Before the factor, Hartree-Fock was three times as wrong as B3LYP. After it, the largest misfits are 37, 26 and 37 cm⁻¹. *A bad factor is no bad sign. What counts is what is left.* In @exr:irn-high-and-low you try it with two.

## Whose factor may you use? {#sec:irn-whose-factor}

In the example we fitted the factor to the same six bands that we then compared. That is a fair way to see the pattern, but it is no forecast. For an unknown molecule you have no bands to fit. So you take a factor that somebody has fitted to *other* molecules, with the same method and the same set. @fig:irn-factors has eight of them.

::: figure fig:irn-factors {fig=q2-10-factors-in-a-table width=1}
Factors for eight pairs of a method and a set [@cccbdbscale2022]. With a factor of 1 (dashed) nothing changes.
:::

::: example ex:irn-factor (A stretch at 2000)
Three programs give a computed wave of 2000 cm⁻¹, one with HF, one with B3LYP, one with PBE, all with 6-31G*. Where do you expect the band?

With the factors of @fig:irn-factors: at $0.899\times2000 = 1798$, at $0.960\times2000 = 1920$, and at $0.986\times2000 = 1972$ cm⁻¹.

*Look back.* The same number in a file means three different bands. *A wave without its method is worth nothing.*
:::

::: example ex:irn-spread (How sure is the forecast?)
Say that a factor of 0.960 has a spread of 2 %, so that it could as well be 0.98 or 0.94 for your molecule. How far may a band be from its forecast?

At 1700 cm⁻¹ two per cent are 34 cm⁻¹. At 3000 they are 60, and at 700 only 14.

*Look back.* Do not write a scaled wave with a decimal. And do not call a misfit of 30 cm⁻¹ at 1700 an error of the structure.
:::

Now a real forecast. The factor 0.960 was fitted to many molecules, and we use it for one line. The C=O wave of formaldehyde is 1851.6 cm⁻¹, so the forecast is $0.960\times1851.6 = 1778$. The band stands at 1746. The forecast misses by 32 cm⁻¹, or 1.8 %. Without the factor the miss was 106.

::: check chk:irn-factor
Take the column of B3LYP in the table at the start of this section.

1. Work out the ratio of band and wave for each row. Which two rows are farthest from 0.960, and to which side?
2. A file has lost its first page. Its waves need a factor of about 0.90. Which of the methods of @fig:irn-factors could it be?
3. A friend fits a factor to the C=O row, and uses it for this row only. What has he shown?
:::
