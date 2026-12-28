---
title: Wrong about computed spectra
---

Three sentences that sound right. Answer each question before you read on.

::: misconception mis:irn-must-lie-on (Computed lines must lie on the bands)
You lay the computed lines over the measured curve, and all of them stand to the left. So the calculation has the wrong structure, or the program is broken. Is this so?

Look first *how* they miss. If all lines are too high by nearly the same part, you see the method and the shape of the valley (@sec:irn-two-gaps). One factor brings them down. If one line misses by much more than the others, you have something to think about: a hydrogen bond, a Fermi pair, or a wrong structure. Even a perfect harmonic result would stand 2 to 4 % too high. We found no study about this idea among students.
:::

::: misconception mis:irn-factor-is-a-trick (The factor hides the errors)
"You multiply by 0.96 until it fits. With such a trick I can fit everything." Can you?

Try it. One number cannot move one line up and another one down. It cannot change the order of the lines or their strengths, and it cannot make a band where there is none. For formaldehyde one number brings six bands from a largest misfit of 135 cm⁻¹ down to 26, so five of them are a test. And for your own molecule you do not even choose the number: it was fitted to other molecules (@sec:irn-whose-factor). The trick would be a factor *for each band*. Then the critic is right. We found no study about this one.
:::

::: misconception mis:irn-large-sigma (A large shielding is a large shift)
In the file one carbon atom has 190 ppm and another one has 130. So the first has its line farther to the left, at the larger shift. Has it?

It is the other way round. The shielding is what the electrons *keep away* from the nucleus. The shift tells how much more of the field gets through than in tetramethylsilane. Where $\sigma$ is large, $\delta$ is small (@sec:irn-reference). Check it with a carbon atom that you know: C=O has the largest shift of all and the smallest number in the file. We found no study about this one either.
:::

The next idea is about a band that is *not* there. A measured curve has a band, and the computed row has no line at this place. A sample must be dirty then, says a colleague. @fig:irn-missing has such a case.

::: figure fig:irn-missing {fig=q2-10-error-missing-band width=1}
A part of the measured curve of frozen acetone, 40 times enlarged [@hudson2018acetone], and the computed lines of acetone in the same part. The lines are from B3LYP/6-31G* with the factor 0.960, computed by others [@cccbdbwaves2022].
:::

The band near 3400 cm⁻¹ stands at about twice 1712. It belongs to acetone itself, and the bowl of the program has no overtones (@law:irn-no-band). A sample can be dirty, but a missing line does not show it. First go through the list of bands that no such file has.
