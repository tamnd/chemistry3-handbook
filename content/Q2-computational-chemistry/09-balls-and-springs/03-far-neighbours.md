---
title: Far neighbours
---

Two argon atoms share no bond, and still a cold box of them becomes a liquid. A long chain folds back on itself, and its two ends touch without a bond between them. For such pairs a force field needs a rule that asks only one thing: how far are the two from each other?

## Two numbers for a pair {#sec:spr-pair}

P6 had this rule for argon, and we take it over. There the two constants had the index p. Programs and papers write LJ, after the physicist Lennard-Jones, and so do we from here on.

::: law law:spr-pair (The energy of a far pair) {evidence=lab:spr-is-it-argon lean="none: a chosen form, fitted to measured values"}
Two atoms at the distance $r$ that share no bond have the energy
$$ u(r) = 4\varepsilon_\mathrm{LJ}\left[\left(\frac{\sigma_\mathrm{LJ}}{r}\right)^{12} - \left(\frac{\sigma_\mathrm{LJ}}{r}\right)^{6}\right]. $$ {#eq:spr-pair}
The *size* $\sigma_\mathrm{LJ}$ is the distance at which the energy is zero, and the *depth* $\varepsilon_\mathrm{LJ}$ is how far the lowest point lies under zero. If the atoms carry charges, the energy of the charges is added.
:::

For argon we use the numbers of P6: the size is 0.3486 nm, and the depth is 118 K times $k_\mathrm{B}$, or 0.981 kJ/mol for a mole of pairs. They were fitted to the pressure of the *gas* (@sec:vir-smooth). The lowest point is at $\sqrt[6]2\,\sigma_\mathrm{LJ} = 0.391$ nm (@fig:spr-pair).

::: figure fig:spr-pair {fig=q2-09-pair-curve-with-names width=1}
The energy of two argon atoms by @eq:spr-pair, with its two numbers.
:::

Inside 0.35 nm the curve is a wall. Outside it is a gentle slope that is nearly over at 0.8 nm. There the energy is 2.7 % of the depth. So two balls feel each other only when they are near.

```go file=examples/Q2/field/field.go region=pair
// Pair gives the energy of two atoms that share no bond. It is zero at r = size,
// and the lowest point is -depth.
func Pair(r, size, depth float64) float64 {
    s := math.Pow(size/r, 6)
    return 4 * depth * (s*s - s)
}
```

The listing takes the sixth power once and squares it for the twelfth. The square is the only reason for the number 12. The sixth power of the pull has a reason in physics, and Q7 tells it. For the wall any steep curve would do.

## Which pairs count? {#sec:spr-which-pairs}

In argon every pair counts. In a chain this would be nonsense. Two bonded carbon atoms are 0.15 nm apart, and @eq:spr-pair would make them fly from each other. But their distance has a spring already. The same is true for the two ends of an angle.

So a force field leaves out the pairs with one bond or two bonds between them (@fig:spr-count-half). With three bonds between them the two atoms are the ends of a twist, and the cosines have a part of their energy. Many force fields count such a pair, but only in part, for example with one half. With four bonds or more the pair counts in full.

::: figure fig:spr-count-half {fig=q2-09-one-two-three-four width=1}
A chain of five atoms and the pairs of atom 1. The part for the pair 1 and 4 is a choice of the force field.
:::

This part is one more constant that belongs to the table. Different force fields make different choices. It is a second reason why you must not take the twist from one force field and the pairs from another.

## Count each pair once {#sec:spr-count}

::: example ex:spr-count-pairs (How many pairs has a box?)
There are 108 balls in the box. How many pairs do they have, and how many have 10,000 atoms?

Each of the 108 balls has 107 partners. This gives $108\times107 = 11{,}556$. But now the pair of ball 3 and ball 8 is in the count twice, once for 3 and once for 8. So the number of pairs is half of it, 5778.

For 10,000 atoms it is $10{,}000\times9999/2 = 49{,}995{,}000$, about 50 million.

*Look back.* A hundred times more atoms make ten thousand times more pairs. So the time of a plain force field, which looks at every pair, grows with the square of the number of atoms when there are many. But most of these pairs are far apart. In a liquid with 21 atoms in 1 nm³ only about 46 are within 0.8 nm of a given atom. A program that keeps a list of near ones needs 230,000 pairs, and not 50 million.
:::

In a program the count is one small sign. The loop runs over all $i$, and inside it over all $j$ that are *smaller* than $i$. If it runs over all $j$, each energy is twice too large, and nothing looks wrong at first sight.

## Charges reach far {#sec:spr-charges}

In water the atoms are not neutral. The oxygen atom has more than its share of the electrons. A force field puts a fixed charge on each atom, and two charges have the energy of Coulomb, $q_1q_2/(4\pi\varepsilon_0r)$. With $r$ in pm and charges in units of the proton this is $138{,}935\,q_1q_2/r$ kJ/mol.

@fig:spr-water has a well-known model with the name TIP3P. Its molecule is stiff: no stretch, no bend. It has only three charges and one pair term, on the oxygen atom. You can compute its dipole moment. Along the middle line the two hydrogen atoms lie $95.72\times\cos 52.26° = 58.6$ pm in front of the oxygen atom. So the moment is $2\times0.417\times58.6 = 48.9$ proton charges times pm, or 2.35 D. A free molecule has 1.85 D.

::: figure fig:spr-water {fig=q2-09-charges-on-a-rigid-water width=1}
Left: TIP3P, a water molecule of three charges [@jorgensen1983] with the numbers of [@lammpstip3p2026]. Right: the dipole moment that these charges make, and the measured one of a molecule in the gas [@cccbdb2022].
:::

Is this a bad fit? No, it was made for the *liquid*. There each molecule has neighbours that pull at its electrons, and its charges are stronger than in the gas. A fixed charge cannot grow when neighbours come. So the makers put the stronger charge in from the start. The price is that the model is wrong for a molecule by itself.

@fig:spr-far-pull shows how differently the two pulls end. Double the distance, and the pull of two argon atoms falls to a 64th. The energy of two charges falls to a half. At 3.2 nm two charges of 0.4 still have 7 kJ/mol. The argon atoms have some millionths. So a program may forget argon atoms that are 0.8 nm away, and it may *not* do the same with charges. Programs for water have special sums for this, and Q5 explains them.

::: figure fig:spr-far-pull {fig=q2-09-far-pull-of-charges width=1}
The size of the energy against the distance: two charges of +0.4 and −0.4, and the pull of two argon atoms. Both axes go in powers, so each step to the right doubles the distance.
:::

```go file=examples/Q2/field/field.go region=charges
// Coulomb is the energy of two charges of a proton at 1 pm, in kJ/mol.
const Coulomb = 138935.458

// Charges gives the energy of two charges at the distance r.
func Charges(r, q1, q2 float64) float64 {
    return Coulomb * q1 * q2 / r
}
```

If you put the distance into this function in nm, the energy comes out a thousand times too large. Again nothing in the formula can tell you so.

::: check chk:spr-pairs
1. @fig:spr-check-pairs is butane with its 14 atoms. How many pairs of atoms are there? How many are left out because they have one or two bonds between them?
2. At which distance has a pair of argon atoms no force, and at which distance has it no energy?
3. Two atoms with the charges +0.2 and −0.2 are 0.5 nm apart. Is their energy larger or smaller than the depth of the argon pair?
:::

::: figure fig:spr-check-pairs {fig=q2-09-check-count-the-pairs width=0.95}
Butane, drawn flat, for the count of its pairs.
:::
