---
title: A bonus for near places
---

A place that is taken counts nothing. A place far away counts one. What does a place count where the other atom pulls?

## Two beads on a ring {#sec:vir-ring}

Take ten places on a ring, a blue bead and a red one. They cannot share a place. When they sit side by side, their energy is lower than elsewhere by a small $\varepsilon$. How large is the sum over all ways?

A state with the energy $E$ counts $\mathrm{e}^{-E/(kT)}$, as in Chapter 3. The energy of two neighbours is $-\varepsilon$, so such a way counts $\mathrm{e}^{+\varepsilon/(kT)}$. This is *more* than one. For argon we will find $\varepsilon/k = 93$ K. At 150 K that gives $\mathrm{e}^{93/150} = 1.86$.

Put the blue bead somewhere. The red one has ten places:

- the place of the blue bead: it counts 0;
- the two places beside it: they count 1.86 each;
- the other seven: they count 1 each.

Together that is $0 + 3.72 + 7 = 10.72$. The blue bead has ten places, so the sum is $10\times10.72 = 107.2$. Two points without a size and without a pull would have 100.

::: figure fig:vir-bonus {fig=p6-10-room-with-a-bonus width=1}
What each place counts for a second atom at 150 K. In the atom: nothing. Beside it: 1.86. Farther away: one. Below it is the ring of the text, laid out as a line.
:::

*So the pull does not take anything away from the hits on the wall. It changes the count of the places.* P1 told it as a tug on an atom that is about to hit the wall, and the picture is not wrong. But the count is easier to do well.

Compare each place with one. The taken place has lost 1. Each neighbour has won 0.86. The balance is $-1 + 2\times0.86 = +0.72$, and just this number stands behind the 10 in 10.72.

::: example ex:vir-ring-cold-and-hot (The same ring, hotter)
At which temperature does the balance vanish? The two neighbours must win 0.5 each, so $\mathrm{e}^{\varepsilon/(kT)} = 1.5$. With $\varepsilon/k = \qty{93}{K}$
$$ T = \frac{\qty{93}{K}}{\ln\qty{1.5}{}} = \qty{229}{K}. $$
At this temperature the two beads have 100 for their sum, as if they were points. In a colder ring the near places win, and in a hotter one the taken place wins.

*Look back.* At 229 K the beads still have a size, and they still pull. The two only cancel in the sum.
:::

## The energy of a pair {#sec:vir-pair-energy}

Real atoms do not sit on places with numbers. They can have any distance $r$. So the energy of a pair is a curve.

::: definition def:vir-pair-potential (Pair potential) {concept=pair-potential lean="none: a definition, with nothing to prove"}
The **pair potential** $u(r)$ is the energy of two molecules at the distance $r$, less their energy when they are far apart. It is negative where they attract each other. For molecules that are not round it is a mean over all directions.
:::

@fig:vir-pair-curve has a curve for argon. Its form is the one that P1 used (@mod:sti-well), and its two numbers come from the nine points, as Section 4 shows. Compare the depth of the valley with the energy of the heat. At 300 K it is only four tenths of $kT$. Two atoms that meet do not stay together. They only come by a little more often than chance would have it.

::: figure fig:vir-pair-curve {fig=p6-10-pair-curve-of-argon width=1}
The energy of two argon atoms against the distance of their centres, divided by $k$. The curve is our own fit of Section 4. The dashed lines are $kT$ at 100 and 300 K, drawn as a height above the bottom of the valley.
:::

Now give each distance its factor, $\mathrm{e}^{-u(r)/(kT)}$. @fig:vir-factor shows it at three temperatures. Inside the wall it is 0. In the valley it is above 1, and the colder the gas, the higher it goes. Far away it is 1.

::: figure fig:vir-factor {fig=p6-10-factor-at-each-distance width=1}
What a place at the distance $r$ counts, at 100, 300 and 700 K. The wall is nearly the same at all three. The bonus is not.
:::

For the gas we want to compare each place with "one". So subtract one. What is left is zero almost everywhere. Its letter is $f(r)$:
$$ f(r) = \mathrm{e}^{-u(r)/(kT)} - 1. $$ {#eq:vir-f}
@fig:vir-from-energy shows the step from the energy to $f(r)$. The steep wall, which has no end, turns into a hole with the depth of exactly one. The valley turns into a hill.

::: figure fig:vir-from-energy {fig=p6-10-from-energy-to-f width=1}
Left: the energy of the pair. Right: the factor less one, at 300 K. The wall has become a hole, and the valley has become a hill.
:::

## The sum over all places {#sec:vir-sum-over-places}

For the whole gas we need the sum over all states of all atoms. The energy has two parts. The flight of the atoms has one, and the places have the other. The flight does not ask where an atom is, so its states multiply with the places (@law:prt-product). For points the places gave the factor $V$ for each atom, and all of them $V^N$ (@law:mon-q). Now the places have energies, and the factor $V^N$ becomes a sum with factors.

::: definition def:vir-configurational-integral (Configurational integral) {concept=configurational-integral lean="none: a definition, with nothing to prove"}
Let $U(1, 2, \dots, N)$ be the energy of $N$ atoms that sit at the places $1, 2, \dots, N$. The **configurational integral**
$$ Z = \int\mathrm{d}V_1\int\mathrm{d}V_2\cdots\int\mathrm{d}V_N\;\mathrm{e}^{-U(1,2,\dots,N)/(kT)} $$ {#eq:vir-z}
counts the places of all atoms, each arrangement with its factor. The [[partition-function|partition function]] of the gas is
$$ Q = \frac{Z}{N!\,\Lambda^{3N}}. $$ {#eq:vir-q-from-z}
:::

If $U = 0$ everywhere, each integral gives $V$, and $Z = V^N$. This is the gas of Chapter 4. *All that is new in a real gas sits in $Z/V^N$.*

(We treat the places as if they lay without gaps. That is allowed when the wavelength $\Lambda$ is much shorter than the atom. For argon at 100 K it is 28 pm, and the atom has 300. For helium in the cold it is not allowed.)

A sum over $10^{23}$ places at once looks hopeless. Two things help. First, we take the energy of the gas as the sum of the energies of its pairs. Second, the gas is thin.

::: derivation der:vir-pairs (Only pairs count) {lean="none: a product of independent pairs, right for a thin gas; the text says what is left out"}
1. *Two atoms.* Put the first one anywhere. This gives $V$. For the second one add up all places, each with its factor. If each place counted one, you would get $V$. The rest is the sum of $f(r)$:
$$ Z_2 = V\left(V + v_\mathrm{x}\right), \qquad v_\mathrm{x} = \int f(r)\,\mathrm{d}V. $$
2. We call $v_\mathrm{x}$ the *extra room* of a pair. It is the number 0.72 of the ring, now as a volume. For hard balls it is $-\tfrac43\pi d^3$. When the bonus wins, it is positive.
3. *Many atoms.* So each pair changes the count by the factor $1 + v_\mathrm{x}/V$. There are $\tfrac12N(N-1)$ pairs, and this is $\tfrac12N^2$ for a large $N$. If the pairs are independent, the factors multiply:
$$ \frac{Z}{V^N} = \left(1 + \frac{v_\mathrm{x}}{V}\right)^{N^2/2}. $$
4. The logarithm of $1 + x$ is $x$ for a small $x$. So
$$ \ln\frac{Z}{V^N} = \frac{N^2v_\mathrm{x}}{2V}. $$ {#eq:vir-ln-z}

*Are the pairs independent?* Not fully. If atom 1 is near 2 and 2 is near 3, then 1 cannot be far from 3. In a thin gas three atoms are hardly ever close together, and then the mistake is small. It goes with the square of the density, and it belongs to the third virial coefficient (@sec:vir-not-enough).
:::

::: figure fig:vir-pairs-only {fig=p6-10-pairs-only width=1}
A thin gas and a dense one, simulated. A line joins two atoms that are nearer than 1.7 diameters. In the thin gas there are only pairs. In the dense gas most atoms belong to several of them.
:::

::: check chk:vir-bonus
1. @fig:vir-check-far has four curves. Each claims to be the factor of a place at the distance $r$. What must the factor be far away? Which curves are impossible?
2. On the ring the pull becomes twice as strong, and the temperature twice as high. What happens to the sum?
3. Two atoms are 0.32 nm apart, on the wall of @fig:vir-pair-curve. Is the factor there zero, or only small?
:::

::: figure fig:vir-check-far {fig=p6-10-check-far-away width=0.9}
For the first question. Four curves for the factor of a place.
:::

The gas has one new number, $v_\mathrm{x}$, and it is the sum of a curve over the space around an atom. How do you add up such a curve?
