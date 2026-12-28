---
title: Two Laws and Their Small Print
---

There is not one law for this but two. Both are short, and both sound as if they said nothing. Then you read the small print, and they become interesting. *What does each of them forbid?*

## Only what is taken {#sec:mea-only-what-is-taken}

The first law is from 1817, when Theodor Grotthuss wrote it down, and from 1842, when John William Draper found it again on his own [@wikipediaphotoelectrochemical2026].

::: law law:mea-only-absorbed-light (Only absorbed light acts) {evidence=xp:mea-one-colour-at-a-time lean="none: an empirical law"}
Light can start a reaction in a substance only if the substance absorbs it. (Law of Grotthuss and Draper, the first of the two **laws of photochemistry**.)
:::

What does it forbid? It forbids you to count light that passes by. A photon that goes through the glass, or that the wall of the glass throws back, has done nothing, no matter how large it is. When you ask "how much light did this take?", you must ask for the light that *stayed*.

::: figure fig:mea-only-taken {fig=p9-01-only-what-is-taken width=1}
Three beams of the same strength and one glass with a yellow dye. Blue light is taken nearly whole, green light in part, and red light goes through as if nothing were there. Only the part that stays can act. The numbers are invented.
:::

You know already how to count this. A glass with the absorbance $A$ lets the share $10^{-A}$ through (@def:sol-absorbance). All the rest stays. Let $I_0$ be the number of photons that arrive in each second for each litre, in moles, and let $I_\mathrm{a}$ be the number that is absorbed. Then

$$ I_\mathrm{a} = I_0\left(1 - 10^{-A}\right). $$ {#eq:mea-photons-absorbed}

Try it. At $A = 0.05$ the share that stays is 11 percent, at $A = 1$ it is 90 percent, and at $A = 2$ it is 99 percent. From 2 to 3 you gain less than one more percent. So a thin yellow solution wastes most of the light, and a dark one wastes nearly none. But in a dark one the light is used up in the first thin layer, and the back of the glass stays in the shade.

The law has a cousin in daily life. An old photo paper for black and white pictures takes blue and green light and leaves the red. So one can work with it under a red or an amber lamp [@wikipediasafelight2026]. The paper is not strong against red light. *It does not take it.*

## One photon, one molecule {#sec:mea-one-photon-one-molecule}

The second law is younger. It could not come before the photon. Johannes Stark and Albert Einstein found it independently of each other between 1908 and 1913 [@wikipediaphotoelectrochemical2026].

::: law law:mea-one-photon-one-molecule (One photon, one molecule) {evidence=xp:lin-photoelectric lean="none: an empirical law"}
Each photon that is absorbed excites one molecule and no more. (Law of Stark and Einstein, the second of the two laws of photochemistry.)
:::

What does this one forbid? A photon cannot be shared out among two molecules in the first step. And it cannot be saved: half a photon does not wait in a molecule for the other half. So you may count *molecules with a star* by counting photons, one by one, like tickets at a door.

::: figure fig:mea-one-one {fig=p9-01-one-photon-one-molecule width=1 interactive=one-photon-one-molecule}
Ten photons are taken, and ten molecules have a star. A shorter wavelength makes each star richer. It does not make more stars. The picture is a sketch.
:::

Look at the two things you can change in the moving form of @fig:mea-one-one. The number of photons gives the *number* of stars. The colour gives the *energy* in each star. The two do not mix. When somebody says "more light", ask at once which of the two they mean.

Now the most frequent error with this law. It says that ten photons make ten *excited* molecules. It does not say that ten molecules *react*. An excited molecule has other ways out. Perhaps only one of the ten reacts, and nine give their energy away as light or warmth. The share that does what you count is the quantum yield, and for the yellow page it is far below one (@exr:mea-one-letter). Chapter 5 is about how one measures it.

## The small print {#sec:mea-small-print}

Can one photon ever give more than one molecule of product? By the second law it seems impossible. Yet it happens, and nothing in the law is broken, because the law speaks of the *first step* only.

::: figure fig:mea-small-print {fig=p9-01-small-print width=1}
Four cases at the edge of the second law. In each of them the first step is still one photon for one molecule, except in the last row.
:::

*A chain.* The first step can make a partner that goes on by itself. The famous case is hydrogen with chlorine, a mixture that explodes in light. For each photon of blue light that is taken, up to a million molecules of HCl can form [@wikipediaquantumyield2026]. The light breaks one molecule of chlorine, as the price list of @fig:mea-price-list allows. Then two atoms run through the gas, and each of them starts a long row of steps that need no light. P4 counts such rows with the chain length (@def:whl-chain-length).

::: figure fig:mea-million {fig=p9-01-a-million-from-one width=1}
Molecules of product for each photon that is absorbed, on a scale where each step is a factor of ten. The value for hydrogen and chlorine is the upper number from [@wikipediaquantumyield2026]. The law allows at most one *excited* molecule in each row. For the leaf it is one O₂ for at least eight photons (@sec:psn-price).
:::

So the light was not the food for this reaction. It was the match. All the energy of the million came out of the bonds. *When a yield is larger than one, look for a chain.*

*One photon breaks one molecule into two.* Then you find two pieces for each photon. Nothing is wrong here either: it was one molecule.

*Two photons in one molecule.* In the light of the Sun or of a lamp, a molecule that has taken a photon loses the energy long before a second one comes. In the beam of a strong laser this is not so. Photons come so close together that one molecule can take two, one after the other or both at once. Then the second law fails in its simple form. It is a law for ordinary light, and "ordinary" can be put in numbers. You do so in @exr:mea-two-in-one.

*A photon that is lost.* This is the most common case of all. The molecule takes the photon, has its star, and comes back as if nothing had been. The law is satisfied, and you have no product.

Read the law once more with all this in mind. It is a law about *starting*. What happens after the start is chemistry, and it takes the rest of this volume.

::: check chk:mea-which-law
1. In @fig:mea-check-laws stand four sentences. Which of them break the first law, which the second, and which none?
2. A solution has $A = 0.30$ at the wavelength of the lamp. Which share of the photons can act?
3. A hundred photons are taken, and three molecules of product form. How many molecules were excited? Does this break a law?
4. A reaction gives 2000 molecules of product for each photon. What do you suspect?
5. Why could Draper not have found the second law in 1842?

::: figure fig:mea-check-laws {fig=p9-01-check-which-law width=1}
Four sentences for the check.
:::
:::

If photons are tickets, then somebody has to count them. *How many are there in the light of a lamp?*
