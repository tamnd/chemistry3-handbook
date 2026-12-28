---
title: Too high by the same part
---

You wrote down a guess before Section 1: too high or too low, and the same number of cm⁻¹ or the same part? Now lay the six lines of formaldehyde beside the six bands of the gas.

## All lines miss to the same side {#sec:irn-too-high}

| measured in the gas | HF | B3LYP | PBE |
| ---: | ---: | ---: | ---: |
| 2843 | @h6 | @b6 | @p6 |
| 2782.5 | @h5 | @b5 | @p5 |
| 1746 | @h4 | @b4 | @p4 |
| 1500 | @h3 | @b3 | @p3 |
| 1249 | @h2 | @b2 | @p2 |
| 1167 | @h1 | @b1 | @p1 |

Table: The six waves of formaldehyde in cm⁻¹. Measured bands from [@shimanouchi1972], computed waves with the set 6-31G*, our own runs, each at the lowest point of its own method.

Go through the column of Hartree-Fock. Every number is too high. The misfit is @hlow cm⁻¹ for the lowest band and @hhigh for the highest one, so it is not the same number. Divide instead: each computed wave is between @hpl and @hph % too high. That is nearly the same *part*. @fig:irn-over-measured shows this for all three methods.

::: figure fig:irn-over-measured {fig=q2-10-computed-over-measured width=1}
Computed wave against measured band for the six motions of formaldehyde, with three methods and the set 6-31G*. On the thin line the two are equal.
:::

The points of each method lie on a straight line through zero. The line of Hartree-Fock is the steepest one. With B3LYP the lines stand closer to the bands, and with PBE they are closer still.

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

*The two sums.* Above: $2843\times@b6 + 2782.5\times@b5 + \ldots = @babove$ million. Below: $@b6^2 + @b5^2 + \ldots = @bbelow$ million. So $f = @bf$.

*What is left?* Multiply each wave by $f$ and compare again. The misfits are @brest cm⁻¹, from the highest band to the lowest. Before, the largest one was @bbig.

*Look back.* One number has repaired six. For Hartree-Fock the same sums give $f = @hf$, and for PBE $f = @pf$.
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
The six bands of formaldehyde, measured, and the lines of HF/6-31G* before and after the factor @hf.
:::

## Two errors in one number {#sec:irn-two-gaps}

Why does a single number do so well? The factor hides two errors, and only one of them belongs to the method.

*The method makes the valley too narrow.* With Hartree-Fock the two electrons of a bond sit at the same atom in half of all looks, however far the atoms are apart (@sec:pic-half-and-half). When the bond gets longer, this costs more and more. So the wall of its valley is too steep, and its curvature is too large.

*The valley is no bowl.* The computed wave $\omega$ comes from the curvature at the lowest point. The measured band is a step from the lowest level to the next. In a real valley, which gets wider at the top, this step is shorter (@sec:shk-shorter-steps). This would be so with a perfect method too.

For hydrogen chloride we can take the two apart, because the true curvature is known from its many measured lines (@fig:irn-two-gaps). (The gas burns eyes, skin and lungs [@pubchem2026].)

::: figure fig:irn-two-gaps {fig=q2-10-two-gaps-one-factor width=1}
Hydrogen chloride. The true curvature at the lowest point would give 2991 cm⁻¹ [@huberherzberg2026], and the band stands at 2886 [@exomolhcl]. HF/6-31G* gives @hclhf and B3LYP/6-31G* gives @hclb.
:::

@hcltext

So a factor of 1 is not the sign of a perfect method. A perfect method gets the curvature right, and its lines are still a few per cent above the bands. When a cheap method has a factor near 1, two errors cancel each other.

Now go back to the six bands. @fig:irn-misfit shows what no single factor can repair.

::: figure fig:irn-misfit {fig=q2-10-misfit-after-the-factor width=1}
What is left after the best factor for formaldehyde, band by band: measured band minus scaled wave.
:::

@misfittext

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

Now a real forecast. The factor 0.960 comes from other molecules, and acetone is ours. @fig:irn-acetone-motion shows the motion that we ask about.

::: figure fig:irn-acetone-motion {fig=q2-10-waves-you-can-see width=1 interactive=waves-you-can-see}
Three motions of acetone, computed with B3LYP/6-31G*. The arrows show where the atoms go. On the web page you step through the motions and see them move.
:::

@acetonetext

::: check chk:irn-factor
@fig:irn-check-factor has six computed waves of a molecule and its six measured bands. The method is not named.

1. Work out the ratio of band and wave for each row. Which row does not fit, and by how much?
2. Which of the methods of @fig:irn-factors could it be?
3. A friend fits a factor to the row that does not fit, and uses it for this row only. What has he shown?
:::

::: figure fig:irn-check-factor {fig=q2-10-check-factor-from-six width=1}
Six waves from a file and six bands from a table.
:::
