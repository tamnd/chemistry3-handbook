---
title: Names and shapes
---

So far we have looked at the lowest level of hydrogen. Give the atom 10.2 eV, and it is on the second one. What does the cloud look like now?

## A wave with a zero in it {#sec:orb-a-wave-with-a-zero}

Think of the string in @sec:orb-only-some-waves-fit. Its lowest tone has one hill. The next tone has a hill and a valley, and between the two there is a point that never moves. A point like this has a name. It is a **node**, a place where a wave is zero. The next tone of the string has two nodes, and so on: each step up brings one more.

The wave of an electron in an atom does the same, but it has the whole room around the nucleus for it. So a node is a surface here, and not a point. In the simplest case it is round, like the skin of a soap bubble. @fig:orb-one-and-two-s cuts through the round orbitals of the first three levels. They are called 1s, 2s and 3s.

::: figure fig:orb-one-and-two-s {fig=p1-06-one-and-two-s width=1}
Thin slices through 1s, 2s and 3s of hydrogen, on one scale. **Simulated.** The dashed circles are nodes. The two colours are the two signs of $\psi$.
:::

Two things catch the eye. The clouds grow with the number of the level. The mean distance from the nucleus is 79 pm in 1s, 318 pm in 2s and 714 pm in 3s. And there are empty rings. On a node $\psi$ is zero, so $\psi^2$ is zero too, and no electron is found there.

::: example ex:orb-2s (The empty ring of 2s)
With $x = r/a_0$ the orbital 2s follows the rule $(2 - x)\,\mathrm{e}^{-x/2}$, times a fixed number. The power of $\mathrm{e}$ is never zero. The bracket is zero for $x = 2$, and that is the node:
$$ r = 2 \times \const[4]{a_0} = \qty{105.8}{pm}. $$
Where is the most common distance? The number of dots in a thin shell goes as $x^2$, for the room, times the square of the orbital, so as $x^2(2-x)^2\,\mathrm{e}^{-x}$. Try some values. For $x = 4$ it is 1.17, for $x = 5$ it is 1.52, for $x = 5.24$ it is 1.53, and for $x = 6$ it is 1.43. The top lies at 5.24, which is 277 pm.
:::

How does the electron get from the inside of the node to the outside, if it is never on the node? This question is a trap, and it is a popular one. It takes for granted that the electron travels from one place to the next. Then the empty ring would be a wall. But the dots are not stops on a way. The orbital 2s is one wave, inside and outside at the same time, and the string has no trouble with its resting point either.

About five dots in a hundred lie inside the node of 2s. Remember this small spot near the nucleus. In atoms with many electrons it will explain why an electron in 2s is held more firmly than one in 2p. That is a matter for Chapter 8.

## Waves with a direction {#sec:orb-waves-with-a-direction}

The second level has another way to place its one node: a flat surface through the nucleus. Then the cloud has two halves, one on each side. Such an orbital is called a p orbital. @fig:orb-orbital-viewer shows one of them in the three ways that you know from the last section.

::: figure fig:orb-orbital-viewer {fig=p1-06-orbital-viewer width=1 interactive=orbital}
One orbital, 2p along the z axis, drawn in three ways. **Simulated**, except the curves. The dashed line is the node, seen from the side. The black line is the border of the 90 percent.
:::

At the nucleus the density of a p orbital is zero, since the node goes through it. Only 0.4 percent of its dots lie within 53 pm. For 2s it is 3.4 percent, nine times as many.

A flat node can lie in any direction. For three directions at right angles to each other you get three p orbitals (@fig:orb-p-orbitals). They are named after the axes: $\mathrm{p}_x$, $\mathrm{p}_y$ and $\mathrm{p}_z$. The first level has no p orbital. Its wave has no node, and a p orbital needs one.

::: figure fig:orb-p-orbitals {fig=p1-06-p-orbitals width=1}
The three p orbitals of the second level. **Simulated**, 700 dots each. The $x$ axis comes toward you.
:::

The two halves of a p orbital have two colours in our pictures, or in other books the signs + and −. This has misled many people. *The signs have nothing to do with charge.* The electron is negative in both halves. The sign is that of the wave, as in @fig:orb-sign-is-not-charge: one half is hill and the other is valley. The square is the same for both, so you find the electron as often here as there. The sign matters when two waves meet. Hill on hill gives more, and hill on valley gives nothing. In Chapter 12 this decides if two atoms bind.

::: figure fig:orb-sign-is-not-charge {fig=p1-06-sign-is-not-charge width=1}
Left, a string with two half waves. Right, the height of the wave 2p along its axis. In both there is a hill, a valley, and a node in the middle.
:::

The third level has two nodes to place. It can have two round ones (3s), a round one and a plane (3p), or two surfaces through the nucleus. The last kind is called d. There are five of them, and @fig:orb-d-orbitals has them all.

::: figure fig:orb-d-orbitals {fig=p1-06-d-orbitals width=1}
The five d orbitals of the third level. **Simulated.** Four of them look like a clover leaf in different positions. In the fifth, $\mathrm{d}_{z^2}$, the two nodes are cones, and a ring lies around the middle.
:::

## Three numbers make a name {#sec:orb-three-numbers}

Now we can bring order into this. Count the nodes in @fig:orb-count-the-nodes. In each column the number is the same.

::: figure fig:orb-count-the-nodes {fig=p1-06-count-the-nodes width=1}
The orbitals of hydrogen, sorted. **Simulated.** Each column has its own scale, so that the pictures have the same size. From one column to the next there is one more node.
:::

Three whole numbers say which orbital you mean. They are called **quantum numbers**.

- The number $n$ is the number of the level, 1, 2, 3 and so on. The orbital has $n - 1$ nodes. In hydrogen $n$ fixes the energy, and all orbitals with the same $n$ have the same one, up to differences far too small for this chapter.
- The number $\ell$ counts the nodes that go through the nucleus. It runs from 0 to $n - 1$. For $\ell = 0$, 1, 2 and 3 one writes the letters s, p, d and f. The other $n - \ell - 1$ nodes are round.
- The number $m_\ell$ counts off the directions. It runs from $-\ell$ to $\ell$ through zero. So there is one s orbital in a level, three p, five d and seven f.

A name such as 3d has the number $n$ and the letter for $\ell$. "3p" is right, and "2d" does not exist, because $\ell = 2$ needs at least two nodes, and the second level has one. @fig:orb-numbers-to-names goes through the fourth level.

::: figure fig:orb-numbers-to-names {fig=p1-06-numbers-to-names width=1}
From $n$ to $\ell$ to $m_\ell$. Each box is one orbital of the fourth level.
:::

::: remark rem:orb-real-orbitals (Which $m_\ell$ has $\mathrm{p}_x$?)
None of its own. The orbital $\mathrm{p}_z$ belongs to $m_\ell = 0$. The two waves with $m_\ell = 1$ and $m_\ell = -1$ have the form of a ring around the $z$ axis. Added and subtracted, they give $\mathrm{p}_x$ and $\mathrm{p}_y$. From two waves you can always make two others in this way. The number of orbitals does not change, and the number is what we need.
:::

How many orbitals has a level? One, then $1 + 3 = 4$, then $1 + 3 + 5 = 9$, then 16. You have seen these numbers before. They are squares.

::: derivation der:orb-count (A level has $n^2$ orbitals)
The level $n$ has the values $\ell = 0$ to $n - 1$, and each gives $2\ell + 1$ orbitals. So we add the first $n$ odd numbers. Lay them out as dots (@fig:orb-odd-numbers-square). Start with one dot. Put three dots around it as an angle, and you have a square of 2 times 2. A square with the side $\ell$ needs $\ell$ dots along one edge, $\ell$ along the other and one in the corner to become the next square. That is $2\ell + 1$, the next odd number. So after $n$ steps there is a square with the side $n$:
$$ 1 + 3 + 5 + \dots + (2n - 1) = n^2. $$ {#eq:orb-count}
:::

::: lean der:orb-count
**A computer checked this.** Lean took each whole number $\ell$ from 0 to $n - 1$, with each whole number $m_\ell$ from $-\ell$ to $\ell$, and counted the pairs. There are $n^2$ of them, for each $n$. That such a pair names one orbital went in as it is. It comes from the equation of Schrödinger, and Lean did not solve this equation.
:::

::: figure fig:orb-odd-numbers-square {fig=p1-06-odd-numbers-square width=0.68}
One dot for each orbital. Each angle of dots makes the next square.
:::

That $\ell$ stops at $n - 1$, and that $m_\ell$ has $2\ell + 1$ values, is not explained here. Both come out of the equation of Schrödinger, as the number of half waves came out of the length of the string. The dots only do the adding.

## What do they look like from the nucleus? {#sec:orb-radial-graphs}

@fig:orb-radial-graphs puts six orbitals side by side as radial graphs. A round node shows as a point where the curve touches zero. A flat node does not show at all, because the graph counts whole shells and hides the direction.

::: figure fig:orb-radial-graphs {fig=p1-06-radial-graphs width=1}
How the distance is spread in six orbitals of hydrogen, from the same rule as in @sec:orb-dots-in-a-shell. The hill of 1s is too high for the picture.
:::

Compare 2s and 2p. The highest point of 2p lies nearer, at 212 pm against 277 pm. But only 2s has the small hill close to the nucleus. In the third level it is the same story: 3s comes closest, then 3p, and 3d stays away. In a hydrogen atom this makes no difference to the energy that we could notice here. In every other atom it makes a large one.

::: check chk:names-and-shapes
1. Which of these orbitals do not exist: 1p, 3s, 3f, 4d, 5g?
2. How many nodes has 4p, and how many of them are round?
3. A friend sees the two colours of a p orbital and says: "The electron is negative here and positive there." What do you answer?
4. How many orbitals has the fifth level, and how many of them are d orbitals?
:::
