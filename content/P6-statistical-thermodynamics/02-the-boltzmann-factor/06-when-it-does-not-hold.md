---
title: When it does not hold
---

The factor is so short that people write it down without a thought. Four things can spoil it. You find each of them when you look at what went into the count.

## The store is too small {#sec:bol-small-store}

We said that the store has the same temperature before and after it pays. A store of two or five molecules cannot do this. @fig:bol-small-store compares the full count with the factor.

::: figure fig:bol-small-store {fig=p6-02-small-store-fails width=1}
The share of a molecule with 0 to 4 packets, for stores of 2, 5 and 20 places. Bars: the full count, with one packet for each place. Line: the Boltzmann factor, which here is one half for each step.
:::

With a store of two places the molecule has nothing in 40 % of the ways, and the factor says 50 %. It can never have four packets, because there are only three. With twenty places it is 48.8 % in place of 50 %. Small stores are not only a game. A molecule that got energy from a hit is a store for its own bonds, and they are not many. In P4 you counted this case, with ten portions on five springs (@der:alo-springs). There the chance went as a power of $1 - E_0/E$ and not as an exponential.

What to do: go back to @law:bol-store and count the store. It holds for each size.

## The sample is not at rest {#sec:bol-not-at-rest}

The count is about a sample that was left in peace. A lamp that shines into it lifts molecules from one level to another all the time.

::: figure fig:bol-not-at-rest {fig=p6-02-not-at-rest width=1}
Left: a crowd at rest, with bars that fall by the same factor. Right: light lifts molecules to the third level, and they come down slowly. No temperature gives these bars. The numbers are invented.
:::

How would you notice? Take *two* pairs of levels and read the temperature from each. In the right half of @fig:bol-not-at-rest the first two bars, 100 and 20, give a cold sample. The next two, 20 and 30, have more molecules above than below, and no temperature does this. One pair of numbers always gives some temperature. Only the second pair tests it.

So a temperature from two lines of a spectrum is a claim, and from ten lines on a straight line it is a result. When somebody shows you a temperature of a flame, ask how many levels were counted.

## The molecules push each other {#sec:bol-push}

The energy of our molecule stood on its own ladder, and the rest of the world only gave and took packets. In a gas this is nearly true. In a liquid the energy of a molecule depends on where its neighbours are at this moment (@fig:bol-crowded).

::: figure fig:bol-crowded {fig=p6-02-crowded-molecules width=1}
Left: a molecule far from the others has a ladder of its own. Right: in a crowd the same molecule feels its neighbours. Its ladder changes when they move, so "the energy of one molecule" has no fixed meaning.
:::

The way out is to take a larger thing as our molecule. For a pair of neighbours, or for a whole drop, @law:bol-share-per-step holds again with the energy of the *whole* thing. The store does not ask how large the customer is. Chapter 3 makes this step for whole samples, and Chapters 10, 11 and 13 live from it.

## Alike, light and crowded {#sec:bol-alike}

Our molecules were marked. Real molecules of one gas are alike, and two electrons are never in one state (@law:orb-spin-pair). As long as there are many more states than molecules, two of them hardly ever ask for the same state, and no harm is done. For the electrons of a metal, or for helium near 1 K, the count changes. Chapter 4 says where the border is.

## Four questions first {#sec:bol-four-questions}

::: figure fig:bol-when-may-i {fig=p6-02-when-may-i-use-it width=1}
Four questions before you write the factor, and what to do when the answer is no.
:::

::: check chk:bol-which-fails
Here are three cases. *(a)* A gas at 300 K, and you ask for the share of molecules on the first level of their shaking. *(b)* A laser that is switched on. *(c)* Water molecules in liquid water, each with "its" energy. Where may you use the factor for one molecule, and which question of @fig:bol-when-may-i stops you?
:::
