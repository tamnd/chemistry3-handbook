---
title: Two, three, six
---

Let us begin with things that you could draw in your sleep, and look at them with a new question. In Q1 you asked which molecule is stable. Now ask only this: *where are the levels, and where are they never?*

## Four rings on one scale {#sec:rtb-four-rings}

@fig:rtb-small-rings has the rings with 3, 4, 6 and 10 equal atoms. They all have the same $\alpha$ and the same $\beta$. The dark levels hold the electrons, if each atom brings one.

::: figure fig:rtb-small-rings {fig=m2-07-levels-of-small-rings width=1}
The levels of four rings on one scale. Two lines side by side are two levels with the same energy. Each ring has as many levels as atoms.
:::

Count first. Three atoms, three levels. Ten atoms, ten levels. It must be so, because an orbital of the ring is a mixture of the orbitals of the atoms, and from $N$ things you can make $N$ independent mixtures, no more and no fewer.

Then look at the bottom. All four rings have a level at $\alpha + 2\beta$, and none goes lower. Is this an accident? Take the atom's side for a moment. It has two neighbours. The best thing that can happen is that both neighbours have the same sign as itself, and then the electron gains one $\beta$ from each. It cannot gain more, for there is no third neighbour. *The lowest energy is set by the number of neighbours and not by the length of the ring.*

The top works the same way. The worst case is that both neighbours have the opposite sign, and this costs one $\beta$ from each. In a ring of three it cannot happen. Give the first atom a plus and the second a minus, and the third has no good answer. It is next to both. So the ring of three stops at $\alpha - \beta$, and rings with an even number go up to $\alpha - 2\beta$.

::: informal (What one level gains, another one pays)
Add up all levels of one ring, and the sum is $N\alpha$. You can check it with each column of @fig:rtb-small-rings. The links between the atoms move the levels apart, but they do not move their mean. So a full ladder, with two electrons on each level, gains nothing from the links.
:::

The last sentence is worth a second look. In helium all seats are taken, and two helium atoms do not hold on to each other. A chain with all seats taken is in the same position. You will need this in Chapter 8.

::: check chk:rtb-ring-of-four
::: figure fig:rtb-check-four {fig=m2-07-check-ring-of-four width=1}
Four columns with four levels each.
:::

1. Which column belongs to a ring of four atoms?
2. One of the others belongs to an open chain of four. Which one? Think of the first and the last atom, which have only one neighbour.
3. Which column can belong to no set of four equal atoms, whatever the links are?
:::

## Test the rule by hand {#sec:rtb-by-hand}

The rule for the ring came from Q1, and there it has a derivation (@der:huc-ring). We will lean on it for the whole chapter, so test it once with your own hands. The ring of four is small enough.

::: derivation der:rtb-ring (The levels of a ring, tested for four atoms) {lean="none: recalled from @der:huc-ring and tested here for four atoms"}
The rule says $E_j = \alpha + 2\beta\cos(2\pi j/N)$. For $N = 4$ the angles are 0°, 90°, 180° and 270°. The cosines are 1, 0, −1 and 0, and the levels are
$$ \alpha + 2\beta, \qquad \alpha, \qquad \alpha - 2\beta, \qquad \alpha. $$

Now the test. An orbital has the energy $E$ if at *each* atom the two neighbours, multiplied by $\beta$, bring $(E - \alpha)$ times the number of the atom itself. Go around the square with the four numbers.

- $(1, 1, 1, 1)$: each atom has a 1 and its neighbours sum to 2. So $E - \alpha = 2\beta$.
- $(1, -1, 1, -1)$: the neighbours of a 1 sum to $-2$. So $E - \alpha = -2\beta$.
- $(1, 0, -1, 0)$: the neighbours of the 1 are two zeros. The neighbours of a zero are 1 and $-1$ and sum to 0. So $E - \alpha = 0$.
- $(0, 1, 0, -1)$: the same thing, turned by one atom. Again $E = \alpha$.

Four different orbitals, four levels, and all of them where the rule puts them.
:::

It takes one minute. Do it for the ring of six too, if you like: $(2, 1, -1, -2, -1, 1)$ has the energy $\alpha + \beta$. Try it on the atom with the 2 and then on the atom with the 1.

One more thing is hidden in the third and the fourth orbital. They have the same energy, and one is the other one, pushed along by one atom. Think of them as two waves that run around the ring, one to the left and one to the right. A wave that runs to the left has the same energy as its mirror image. This is why the levels come in pairs, and it stays true for a ring with a million atoms.
