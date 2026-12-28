---
title: Summary
---

@fig:irn-summary goes from the file to the name. Cover the right side and say what each step needs from you.

::: figure fig:irn-summary {fig=q2-10-summary-from-file-to-name width=1}
From a file to a name. On the left infrared light, on the right carbon atoms. The way is the same: compute, repair with known molecules, leave out what cannot fit, compare all candidates.
:::

- *A file holds lines.* For each motion there is a wave and a strength. The curve comes from a width that you choose (@eq:irn-curve).
- *Nearly all waves are too high, and by nearly the same part.* One scale factor brings them down (@def:irn-scale). It repairs two errors at once: the method, and the valley that is no bowl (@sec:irn-two-gaps).
- *A factor belongs to its method, its set and its molecules.* Take one that was fitted to other molecules (@sec:irn-whose-factor).
- *Some bands are never in the file:* overtones, sums, Fermi pairs, rotation (@rule:irn-no-band). O-H bands of a crowd stand hundreds of cm⁻¹ lower than those of a lone molecule.
- *A shift comes from a shielding,* with a reference (@law:irn-reference) or with a line through known molecules (@rule:irn-line).
- *Nuclei that change places quickly have one line at the mean* (@rule:irn-fast-mean). Take the mean over the turns of CH₃ and over the shapes.
- *A decision needs three numbers:* the misfit of each candidate, and the spread of the method on known molecules (@alg:irn-decide). A score picks the best one of a list, and it cannot say that the list is complete.

## The formulas and their limits

| Formula | Number | It holds when |
| -------------------------------- | ------------ | ------------------------------ |
| $\varepsilon = \sum\frac{100}{\ln10}\frac{2S_k}{\pi w}\frac{1}{1+(\ldots)^2}$ | @eq:irn-curve | you say which width you took |
| $\tilde\nu_\mathrm{band}\approx f\omega$ | @eq:irn-scale | same method and set, similar bonds, no hydrogen bond |
| $f = \sum\tilde\nu_i\omega_i/\sum\omega_i^2$ | @eq:irn-best-factor | the high waves may count more |
| $L = \sum a_ib_i/\sqrt{\sum a_i^2\sum b_i^2}$ | @eq:irn-likeness | range, factor and width were fixed before |
| $\delta\approx\sigma_\mathrm{ref}-\sigma$ | @eq:irn-reference | same method and set, atoms of a similar kind |
| $\delta = a - b\sigma$ | @eq:irn-line | the unknown atom lies inside the range of the known ones |

Numbers worth knowing by heart. The factor of HF/6-31G* is 0.90 and that of B3LYP/6-31G* is 0.96. A spread of 2 % is 34 cm⁻¹ at 1700. A strength of 100 km/mol with a width of 20 cm⁻¹ gives a band of about 140 L/(mol cm).

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\omega$ | computed wave, cm⁻¹ | @eq:irn-scale |
| $\tilde\nu$ | wavenumber of the light or of a band, cm⁻¹ | @eq:irn-curve |
| $S$ | strength of a line, km/mol | @eq:irn-curve |
| $w$ | width of a band at half its height, cm⁻¹ | @eq:irn-curve |
| $f$ | scale factor, no unit | @def:irn-scale |
| $L$ | likeness of two curves, 0 to 1 | @def:irn-likeness |
| $\sigma$ | shielding, ppm | @def:irn-shielding |
| $\delta$ | shift, ppm | @law:irn-reference |
| $s$ | spread of a method on known molecules | @alg:irn-decide |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Which parts of a computed curve did somebody choose? (@sec:irn-by-hand)
2. Why would a perfect method still need a factor below 1? (@sec:irn-two-gaps)
3. Why did we look only at the part below 1600 cm⁻¹ for the two bottles? (@sec:irn-score-limits)
4. What does tetramethylsilane do well as a reference, and for which atoms does it do little? (@sec:irn-reference)
5. Which nuclei do you strike out before you compute a misfit? (@sec:irn-leave-out)
6. Your best candidate has a likeness of 0.95. What do you still not know? (@sec:irn-sentence)
