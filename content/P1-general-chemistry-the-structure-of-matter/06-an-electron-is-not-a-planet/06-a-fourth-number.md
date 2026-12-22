---
title: A fourth number
---

Three numbers name an orbital. An electron needs a fourth one. Its most famous trace is a stain on a small glass plate, and the man who made it was looking for something else.

## A beam that splits in two {#sec:orb-a-beam-that-splits}

Some atoms are tiny magnets. Silver atoms are. A magnetic field that is equally strong everywhere can only turn a small magnet. It does not pull it to one side. But a field that is stronger above than below pulls a needle up when it stands one way, down when it stands the other way, and only a little when it lies across. So the way of an atom through such a field tells you how its magnet stands. This was the plan of Otto Stern, and he and Walther Gerlach carried it out in Frankfurt (@fig:orb-stern-gerlach-setup).

::: figure fig:orb-stern-gerlach-setup {fig=p1-06-stern-gerlach-setup width=1}
The experiment of 1922. The pole above ends in a sharp edge, and near this edge the field is strongest. Not to scale: the magnet was 3.5 cm long, and the two beams were a fifth of a millimetre apart.
:::

::: experiment xp:orb-stern-gerlach (Silver between the poles)
Silver evaporates in a hot oven. Its atoms fly through two fine openings and then between the poles of a magnet, as in @fig:orb-stern-gerlach-setup. Behind the magnet they stick to a cold glass plate. The atoms leave the oven with their magnets in all directions. If they were like compass needles, they would be spread over all distances between the largest pull up and the largest pull down, and the plate would show one broad spot. In the night from 7 to 8 February 1922 Gerlach got a plate on which he could see the answer: two lines, and an empty space between them (@fig:orb-two-spots) [@schmidtbocking2016, pp. 13 to 14]. In the middle they were 0.2 mm apart, and the whole trace was 1.1 mm long [@mostafaeipour2024].
:::

::: figure fig:orb-two-spots {fig=p1-06-two-spots width=1}
Silver on the plate, **simulated** with the sizes of 1922. The heights are drawn twice as large as the widths. The lines meet at the ends because the field gets weaker away from the edge.
:::

Two lines and nothing in between. The atom has *two* ways to stand in the field, and no third one. Gerlach sent a postcard with a picture of the plate to Bohr, who had foretold two beams. It looked like a triumph for the circles. We know today that it was not. The number two was right, and the reason was wrong.

## The spin of the electron {#sec:orb-the-spin}

The reason came three years later and from another side. The lines in the light of many atoms are double when you look closely, and three numbers were not enough to sort them. In 1925 two young physicists in Leiden, George Uhlenbeck and Samuel Goudsmit, made a proposal. *The electron itself is a small magnet, as if it turned about its own axis, and it can stand in two ways* [@uhlenbeck1926].

This property is called the **electron spin**. It has nothing to do with the orbital in which the electron is, and it is always there, as the charge is. When you measure it along a direction, you get one of two answers. We call them "up" and "down" and draw them as arrows. The fourth quantum number says which one it is: $m_s = +\tfrac12$ or $m_s = -\tfrac12$.

Now the silver plate makes sense. A silver atom has 47 electrons. In 46 of them the spins cancel in pairs. One electron is left over, in an orbital with $\ell = 0$ that has no magnet of its own. So the atom behaves like the spin of this one electron, up or down.

Is the electron a ball that turns? The name says so, and it does not work. The next example shows why.

::: example ex:orb-spinning-ball (A ball that would have to turn too fast)
Suppose that the electron were a ball as large as a proton, with the radius $r$ = 0.84 fm. Then its surface would need the speed $v = 5h/(8\pi m_\mathrm{e}r)$ to have the spin that is measured:
$$ v = \frac{5 \times \const[4]{h}}{8\pi \times \const[4]{m_e} \times \qty{8.4e-16}{m}} = \qty{1.72e11}{m/s}. $$
That is more than 500 times the speed of light, and nothing is faster than light. A smaller ball would have to turn faster still. So spin is a property that has two values, and no picture of a turning ball goes with it.
:::

## Two in one orbital {#sec:orb-two-in-one}

An atom with many electrons raises a question that worried Bohr from the start. The lowest level is the cheapest. Why do not all the electrons sit in it? Early in 1925, before the spin had its name, Wolfgang Pauli found the rule from the lines of many atoms [@pauli1946, pp. 28 to 29]. An electron, he said, has four numbers, and no two electrons share them all.

::: law law:orb-spin-pair (The exclusion principle of Pauli) {evidence=lab:per-core-levels lean="none: a law of nature found from spectra"}
In an atom no two electrons have the same four quantum numbers $n$, $\ell$, $m_\ell$ and $m_s$. So an orbital holds two electrons at most, and their spins are opposite.
:::

In drawings an orbital is often a box, and each electron in it is an arrow (@fig:orb-two-in-one-orbital).

::: figure fig:orb-two-in-one-orbital {fig=p1-06-two-in-one-orbital width=0.8}
What may stand in the box and what may not. Two equal arrows in one box would be two electrons with the same four numbers.
:::

This is a law found by looking, and in this volume we take it as such. There is a more general form of it. No two electrons with the same spin can be found at the same place, and so electrons with the same spin keep out of each other's way. Volume Q1 goes into the reason. It lies in the wave of two electrons together. That wave changes its sign when the two change places.

Do not read the law as a push. Two electrons do push each other, since both are negative, and they do it with any spin. The exclusion is something else. It would hold even if electrons had no charge.

The rest is counting. A level has $n^2$ orbitals, and each has two places. So the level $n$ has $2n^2$ places (@fig:orb-level-table).

::: figure fig:orb-level-table {fig=p1-06-level-table width=1}
All places for electrons in the first four levels: 2, 8, 18 and 32.
:::

::: example ex:orb-four-numbers (An address for each electron)
Which sets of four numbers does the subshell 2p allow? Here $n = 2$ and $\ell = 1$. For $m_\ell$ there are three values, $-1$, 0 and 1, and for $m_s$ two. That makes six addresses: $(2, 1, -1, +\tfrac12)$, $(2, 1, -1, -\tfrac12)$, $(2, 1, 0, +\tfrac12)$, $(2, 1, 0, -\tfrac12)$, $(2, 1, 1, +\tfrac12)$ and $(2, 1, 1, -\tfrac12)$. The set $(2, 2, 0, +\tfrac12)$ is not allowed, because $\ell$ stops at $n - 1$. The set $(2, 1, 0, 0)$ is not allowed either. The spin has no zero.
:::

You may know the numbers 2, 8, 18 and 32 from another place. They are the lengths of rows in the periodic table. But the table has two rows of 8 and two rows of 18, and the third row has 8 elements and not 18. So counting places is not enough. You also have to know in which order they are filled, and for this one needs the prices. That is Chapter 7.

::: check chk:a-fourth-number
1. What would the plate of Gerlach show if silver atoms were like compass needles?
2. Which of these sets $(n, \ell, m_\ell, m_s)$ are allowed: $(1, 0, 0, -\tfrac12)$, $(3, 3, 1, +\tfrac12)$, $(4, 2, -2, +\tfrac12)$, $(2, 1, 2, -\tfrac12)$?
3. A third electron comes to an atom whose 1s orbital has a pair. Why can it not go in too?
4. How many electrons fit into 4f, and how many into the whole level $n = 5$?
:::
