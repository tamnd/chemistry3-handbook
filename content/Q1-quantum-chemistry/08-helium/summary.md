---
title: Summary
---

Look at @fig:hli-summary-ladder. Can you say for each function what it knows that the one before did not?

::: figure fig:hli-summary-ladder {fig=q1-08-summary-ladder width=1}
Five functions for helium and five numbers. Each function knows one thing more than the one before it.
:::

- *Three distances.* The energy of an atom with two electrons has two pulls and one push. The push depends on both places at the same time, so the problem does not part (@sec:hli-does-not-part).
- *Without the push* helium has $-108.85$ eV. This is 38 % too low (@sec:hli-without-the-push).
- *The average push.* Outside of a charged shell the push is that of a point, and inside there is none (@sec:hli-shell). For two equal clouds the average is $\tfrac58\zeta$ (@der:hli-repulsion).
- *The size of the cloud.* The best one is $\zeta = Z - \tfrac5{16}$ (@law:hli-best-charge). The nucleus keeps all its protons. What gets wider is the cloud (@sec:hli-not-the-nucleus).
- *Correlation.* In a product no electron knows where the other one is (@def:hli-correlation). Electrons avoid each other in and out, and left and right (@sec:hli-in-and-out).
- *The distance in the function.* With $1 + b\,r_{12}$ helium comes to 0.33 eV (@ex:hli-with-the-distance). In our function the second electron is found beside the first one half as often as opposite to it.
- *H⁻.* With one cloud of one size it falls apart. It holds only because its two electrons avoid each other (@ex:hli-hydride).
- *The family.* One formula gives the price of the first electron from He to C⁴⁺ within 1.7 eV. At Ca¹⁸⁺ relativity takes over (@ex:hli-row-of-ions).

## The formulas and their limits

| Formula, in hartree | Number | It holds when |
| ------------------------------ | ------------ | ------------------------------ |
| $E = -Z^2$ | @sec:hli-without-the-push | two electrons in 1s, no push |
| $V = \zeta\left[\frac1x - \left(1 + \frac1x\right)\mathrm{e}^{-2x}\right]$ | @eq:hli-cloud-potential | a cloud $\mathrm{e}^{-2\zeta r}$ with one unit of charge, $x = \zeta r$ |
| $J = \frac58\zeta$ | @eq:hli-five-eighths | two equal clouds of this form |
| $E = \zeta^2 - 2Z\zeta + \frac58\zeta$ | @eq:hli-three-bills | both electrons in $\mathrm{e}^{-\zeta r}$ |
| $E = -\left(Z - \frac5{16}\right)^2$ | @eq:hli-best | the best size, for two electrons |
| $I = \left(Z - \frac5{16}\right)^2 - \frac12Z^2$ | @eq:hli-row | the same, to 1.5 to 2 eV up to $Z = 8$ |

Three numbers are worth knowing by heart: helium has $-79.0$ eV, the best cloud has $\zeta = 1.69$, and avoiding each other is worth 1.1 eV.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $r_1$, $r_2$ | distance of each electron from the nucleus, bohr | @eq:hli-energy |
| $r_{12}$ | distance between the electrons, bohr | @eq:hli-energy |
| $Z$ | number of protons in the nucleus | @eq:hli-energy |
| $\Psi$, $\Phi$ | the wave function of both electrons, and a guess for it | @sec:hli-five-terms |
| $\zeta$ | size of a cloud $\mathrm{e}^{-\zeta r}$: large means narrow, 1/bohr | @sec:hli-cloud |
| $x$ | distance in units of the cloud, $\zeta r$ | @der:hli-cloud |
| $q$ | share of a cloud that is nearer to the nucleus | @eq:hli-cloud-charge |
| $V$ | energy of an electron in the cloud of another one, hartree | @eq:hli-cloud-potential |
| $J$ | average push between two clouds, hartree | @eq:hli-five-eighths |
| $a$, $b$ | two different sizes; in the Hylleraas function $b$ is the growth with $r_{12}$ | @eq:hli-split, @eq:hli-hylleraas |
| $I$ | price of the first electron, hartree or eV | @eq:hli-row |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Which term of the energy does not let the problem part, and why? (@sec:hli-does-not-part)
2. What does an electron feel inside a charged shell, and what outside? (@sec:hli-shell)
3. The best cloud of helium is wider than $\mathrm{e}^{-2r}$. Which costs fall, and which one rises? (@sec:hli-knob)
4. Why are 1.69 and 1.34 both right? (@sec:hli-not-the-nucleus)
5. What can a product not say? (@sec:hli-correlation)
6. Why does H⁻ exist? (@sec:hli-hydride)
