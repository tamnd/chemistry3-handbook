---
title: Pull them apart
---

A bond is worth what it costs to break it. So a picture of a bond must be right at two places, at the bottom of the valley and far outside. We take both functions there.

## Far away {#sec:pic-far-away}

::: example ex:pic-far-away (Two atoms, one nanometre apart)
*The question.* What do the two functions say at 20 bohr, a little more than 1 nm?

*What must come out.* Two hydrogen atoms that do not feel each other: $2 \times (-0.5) = -1.000$ hartree.

*The second picture.* All areas that need an overlap are gone. $Q$ is −1.0000 and $S^2$ is zero. The energy is −1.0000.

*The first picture.* The program says −0.7125. That is 0.2875 hartree, or 7.8 eV, too high.

*Check it by thinking.* Half of this function is two atoms, −1. The other half is $\ce{H+}$ and $\ce{H-}$. An $\ce{H-}$ with two unchanged clouds has $2 \times (-0.5) + 0.625 = -0.375$, for the two electrons in one atom push each other with $\frac58$ hartree (Chapter 8). At 20 bohr the two ions still pull each other with $1/20$. The mean is
$$ \tfrac12(-1) + \tfrac12(\qty{-0.375}{} - \qty{0.050}{}) = -\qty{0.7125}{} . $$
Fits.
:::

::: figure fig:pic-apart-one-fails {fig=q1-11-apart-one-fails width=1}
Both pictures out to 10 bohr, with the best size at each distance. The second one arrives at two free atoms, as the exact curve does. The first one climbs to a place between atoms and ions.
:::

@fig:pic-apart-one-fails is the answer to the question at the start. The picture with one cloud for both fails, and it ends *too high*. It would be too high for any size of the atoms. If they may choose, they become a little wider, with $\zeta = 27/32$, and the end is at −0.712 in place of −0.6875.

Somebody who trusts this curve would sell you a bond that costs 11.3 eV to break. The right price is 4.75 eV. No molecule of hydrogen has ever cost so much.

::: figure fig:pic-far-corners {fig=q1-11-where-are-they-when-far width=1 interactive=where-are-they-when-far}
Pull the atoms apart and watch the corners. Left the first picture, right the second. In the first picture all four hills stay, at any distance. In the second one the two corners with both electrons at one atom become empty.
:::

@fig:pic-far-corners lets you do it. The reason is visible at once: a product of one orbital with itself has no way to empty two corners and keep the others. If you lay your counters, the first picture always needs all four fields.

## The price of an ion {#sec:pic-price-of-an-ion}

How much is it to make $\ce{H+}$ and $\ce{H-}$ out of two atoms? You can compute it from two measurements. Taking the electron away costs 13.60 eV [@kramida2024]. The other atom gives back 0.75 eV when it takes the electron [@linstrom2026]. So the price is 12.84 eV (@fig:pic-price-of-an-ion).

::: figure fig:pic-price-of-an-ion {fig=q1-11-the-price-of-an-ion width=0.95}
Two atoms, and two ions far apart. The step is 12.84 eV as measured. With unchanged clouds it is 17.0 eV. When two ions come near each other, they pull and get part of the price back.
:::

Bring the ions together and they pull each other. At the distance $R$ this gives back 14.40 eV divided by $R$ in ångström. Two ions would be level with two atoms at $14.40/12.84 = 1.12$ Å. That is one and a half times the length of the bond. So near the bond length an ionic term is not absurd at all. Far away it is.

::: remark rem:pic-when-ions-win (Neutral at the end)
Two atoms far apart are neutral atoms, for every pair of elements that has been measured. The lowest price for a first electron is 3.89 eV, for caesium, and the highest gain is 3.61 eV, for chlorine (@sec:pul-who-pays).
:::

So the far end of the first picture is wrong not only for hydrogen. It is wrong for every bond that breaks into two atoms.

## Why it is used all the same {#sec:pic-why-still-used}

Most programs of today begin with the first picture. Why, if it fails like this?

- *Molecules live near their lowest place.* The error there is about one electronvolt for this bond. It is nearly the same for similar bonds, so in a comparison most of it falls out.
- *One orbital after the other.* In a molecule with 42 electrons the first picture needs 21 orbitals and one determinant (Chapter 13). The second one must pair the electrons in every sensible way, and the number of ways explodes.
- *Light and ions.* A photon that takes one electron away takes it out of one level. The levels come for free in the first picture. In the second one you must work for them.

And where do you need care? Where bonds are half broken: at the top of a hill in a reaction, in a molecule that light has torn, in many compounds of metals. There a program with one determinant can be wrong by electronvolts, and it gives no warning.

::: figure fig:pic-check-far {fig=q1-11-check-far-apart width=0.95}
For question 1 of the check. Curves of three programs for one molecule, $\ce{N2}$ as a sketch, with invented numbers.
:::

::: check chk:pull-them-apart
1. In @fig:pic-check-far the two free atoms have the energy zero. Which program uses one orbital for each pair and nothing more? How do you know it from the right end?
2. At 10 bohr the program gives −0.7386 for the first picture. Find this number again, nearly, from atoms and ions as in @ex:pic-far-away.
3. Why does it not help the first picture to make its clouds larger or smaller far away?
4. A chemist compares two shapes of one molecule, both near their lowest places, with a program of the first kind. Is @fig:pic-apart-one-fails a reason to stop her?
:::

One picture is good near the bond and useless far away. The other one is good far away and a little better near the bond. It looks like a clear winner. But we have used only *one* function of each kind.
