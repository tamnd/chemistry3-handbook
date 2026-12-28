---
title: A Square from Two Colours
---

You have gone round the square once with 2-naphthol. In this lab you go round it for three more dyes, and one of them will not play along. Then you ask the second question for a photoacid in five liquids.

::: lab lab:nap-square-from-two-colours (Strong in light, and in time?) {kind=data data=acids-in-light}

You need paper, a pencil and a calculator. The numbers were measured by others [@hurley2021; @sulzner2025]. No dye and no lamp is needed.

**Part A. The square.** All wavelengths are in nm. The last column has the value from the literature. *Cover it* until you are at step 4.

| Dye | acid takes | acid glows | base takes | base glows | p$K_\mathrm{a}$ | p$K_\mathrm{a}^*$, yours | p$K_\mathrm{a}^*$, literature |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 7-hydroxycoumarin | 324 | 397 | 366 | 453 | 7.8 | ______ | 0.4 |
| pyranine | 400 | 418 | 450 | 510 | 7.2 | ______ | 0.4 |
| fluorescein | 453 | 515 | 490 | 515 | 6.4 | ______ | 6.3 |

1. *Forecast.* Look only at the colours. Which dyes become stronger acids in light, and which one the most?
2. *Compute the energies.* Change each wavelength to kJ/mol with $119{,}627/\lambda$. Take the mean of the two for the acid and for the base.
3. *Go round.* Compute p$K_\mathrm{a}^*$ with @eq:nap-forster.
4. *Compare* with the literature. For which dye is the square far off? Look at its two glows. What do you notice?

**Part B. The clock.** The photoacid B loses its proton with $k_\mathrm{PT}$ = 3 × 10¹¹ s⁻¹ in water, 8 × 10⁹ in methanol, 5 × 10⁹ in ethanol, 1.25 × 10⁹ in DMSO and 0.25 × 10⁹ in acetone.

5. *Compute* with @eq:nap-in-time the share that loses its proton for a lifetime of 1 ns, and then for 10 ns.
6. *Draw* both rows against $\log_{10}k_\mathrm{PT}$ on one sheet. How far apart are the two curves along the axis?
7. *Decide.* You want a dye that shows by its colour whether there is a little acetone in water or a little water in acetone. Would you rather take one with a short or with a long lifetime? Give a reason from your curves.
:::

## What you should find {#sec:nap-what-you-should-find}

7-Hydroxycoumarin has the means 335.3 and 295.5 kJ/mol, and p$K_\mathrm{a}^*$ is 0.8. Pyranine has 292.6 and 250.2 kJ/mol and −0.2. The literature gives 0.4 for both. So the square is right to about half a unit here, although the glow of the acid had to be measured in alcohol, since in water one hardly sees it.

Fluorescein comes out at 4.7, and the literature has 6.3. The square is wrong by one and a half units. The two glows have the same wavelength, 515 nm. If the acid and the base glow with the same light, one must ask whether it is the same form that shines. The authors discuss this. The experiments so far speak against it, and in the absorption the acid form of fluorescein has a second band, at 472 nm [@hurley2021]. With this band the square gives 5.6, which is nearer. *A maximum is a number about a band, and the square wants a number about a rung.* When the bands of the two forms have different shapes, the mean of two maxima misleads you.

In part B the shares for 1 ns are 1.00, 0.89, 0.83, 0.56 and 0.20, and for 10 ns 1.00, 0.99, 0.98, 0.93 and 0.71. The two curves have the same form, and they are one power of ten apart along the axis, because only the product $k_\mathrm{PT}\,\tau_0$ counts.

For step 7 the short lifetime is the better choice. With 10 ns the share hardly moves over four of the five liquids. With 1 ns it falls from 1.00 to 0.20, so the colour tells more. A dye that lives too long forgets what the liquid is like.
