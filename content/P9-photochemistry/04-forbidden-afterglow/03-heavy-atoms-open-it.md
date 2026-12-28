---
title: Heavy Atoms Open It
---

Now get out your forecast. Three copies of one molecule, with chlorine, bromine and iodine at the edge. Which one shines longest after the lamp is off?

It is tempting to say iodine. A heavy atom is slow and lazy, one thinks, and holds things back. The opposite is true. To see why, you need only the atom itself, and one measured number.

## Three atoms and a gap {#sec:aft-three-atoms}

Take one chlorine atom, not the molecule. In its outer shell there is one place free. The electron cloud with this hole turns around the nucleus, and it has a spin. The spin can stand with the turning or against it. So the lowest level of the atom is two levels, a small distance apart. This distance is a *direct measure* of how strongly the spin feels the orbit.

::: figure fig:aft-halogens {fig=p9-04-halogens-split-their-level width=1}
The lowest level of a halogen atom is two levels, because the spin feels the orbit. All distances are on one scale. Measured values [@nistatomiclevels2026].
:::

| Atom | Protons | Distance of the two levels, cm⁻¹ |
| --- | ---: | ---: |
| Fluorine | 9 | 404.14 |
| Chlorine | 17 | 882.35 |
| Bromine | 35 | 3685.24 |
| Iodine | 53 | 7603.15 |

The numbers come from the tables of the National Institute of Standards and Technology [@nistatomiclevels2026]. From fluorine to iodine the distance grows 19 times. A nucleus with more protons pulls the electron past it at a higher speed, and the electron feels a stronger magnetic field.

Now the leak. The spin-orbit coupling mixes a part of a singlet into the triplet. If the coupling is twice as strong, the mixed-in part of the *wave function* is twice as large. But light asks for the *square* of the transition dipole (@sec:jmp-square). Twice the coupling gives four times the rate.

::: example ex:aft-halogens (Squares of three ratios)
*The question.* How much faster should a change of spin be when the chlorine atoms of a molecule are replaced by bromine, and bromine by iodine, if nothing counts but the coupling of the halogen?

*Work.* Square the ratios of the distances:
$$ \left(\frac{\qty{3685.24}{}}{\qty{882.35}{}}\right)^2 = \qty{17.4}{}, \qquad \left(\frac{\qty{7603.15}{}}{\qty{3685.24}{}}\right)^2 = \qty{4.3}{}, \qquad \left(\frac{\qty{7603.15}{}}{\qty{882.35}{}}\right)^2 = 74 . $$

*Look back.* From chlorine to iodine the change of spin is 74 times faster, and what takes 74 times less time lasts 74 times shorter. If the copy with chlorine shines for one second, the copy with iodine shines for about a hundredth of a second. Multiply the first two results as a check: $17.4 \times 4.3 = 75$, as it must be, up to rounding.
:::

So here is the answer to the forecast. *Heavy atoms do not hold the light back. They let it out.* The afterglow gets brighter in the first moment, and it is over sooner.

## What was measured {#sec:aft-measured}

In 1949 Donald McClure in Berkeley measured how long the light from triplets lasts, for a large number of organic molecules. The times went from a ten-thousandth of a second to about ten seconds. When he compared molecules that were alike and had halogens of growing weight, the chance of the way home grew about as the square of the spin-orbit energy of the halogen [@mcclure1949]. He used this as evidence. If heavier atoms make the light faster in just this way, then the way must need a change of spin, and the state that waits must be the triplet.

::: law law:aft-heavy-atom (Heavy-atom effect) {evidence=xp:aft-phthalimides lean="none: a rule from measured series, with exceptions"}
A heavy atom in a molecule or beside it makes every change of spin faster. In a series of molecules of the same kind the rate constant for the light from T₁ grows roughly as the square of the spin-orbit coupling of the heavy atom. This is the **heavy-atom effect**.
:::

::: experiment xp:aft-phthalimides (One molecule, three edges)
In 2024 a group in Rennes made copies of one molecule, a phthalimide, with eight hydrogen atoms at the edges of its rings, or eight fluorine atoms, or eight bromine atoms [@demangeat2024]. They dissolved each one and froze the solution at 77 K, the temperature of boiling nitrogen. After the lamp was off, all three gave blue-green light with a top near 460 nm. Its lifetime was about 1.0 s with hydrogen, about 1.0 s with fluorine, and 6.3 ms with bromine. The authors write that one sees a long afterglow with the naked eye, and hardly any with bromine.
:::

::: figure fig:aft-square {fig=p9-04-square-of-a-ratio width=1}
Lifetime of the light from T₁ against the spin-orbit distance of the halogen atom, both on scales of powers of ten. Filled dots: the two phthalimides with fluorine and bromine, measured [@demangeat2024]. The dashed line falls with the square, as the rule says. It is drawn through the dot of bromine and is a model. The band at the top is the lifetime of the copy with hydrogen, which has no halogen.
:::

Put your own rule to the test. From fluorine to bromine the square of the ratio is $(3685/404)^2 = 83$. The measured lifetimes differ by $1.0\ \mathrm{s} / 6.3\ \mathrm{ms} = 160$. Is this good or bad?

It is what such a rule can do. The order is right, and the size is right to a factor of two. More must not be expected, for three reasons. The rule counts only the light, and the lifetime counts the loss without light as well. The copy with fluorine shines as long as the copy with hydrogen, so in it the fluorine is not in charge: the rest of the molecule has a small leak of its own. And two halogens can change more in a molecule than its magnetism.

There is a fourth warning, from the same paper. In *crystals* of these molecules the simple order was gone. There the bromine also changed how the molecules stack, and this counted more [@demangeat2024]. *The rule holds in a series where only the weight changes.* Few series are so kind.

## A heavy neighbour is enough {#sec:aft-heavy-neighbour}

Must the heavy atom belong to the molecule? No. It is enough that the cloud of the excited molecule reaches into the cloud of a heavy atom next to it.

Reineke and Baldo put an organic molecule, NPB, into two plastics [@reineke2013]. One was polystyrene. The other was polystyrene with one bromine atom on each ring. The molecule inside was the same, and nothing was bound to it. In the plain plastic its afterglow had a lifetime of 400 ms, at room temperature and under nitrogen. In the one with bromine it had 108 ms.

::: figure fig:aft-neighbour {fig=p9-04-heavy-neighbour-is-enough width=1}
The same molecule in two plastics. Only the neighbours differ: on the right each ring of the plastic carries a bromine atom. Lifetimes of the afterglow measured at room temperature [@reineke2013].
:::

The two authors looked at the brightness, too, and this is a nice riddle. The life became 3.7 times shorter, and still there was *more* late light, 1.55 times as much, measured against the glow. How can a life be shorter and brighter? Think of the shares. The yield of the light from T₁ is its rate constant times the lifetime. The lifetime has fallen to $1/3.7$, and the light has grown 1.55 times. So the rate constant for the light, times the number of molecules that reach T₁, must have grown $1.55 \times 3.7 = 5.7$ times. A heavy atom opens *all* doors that need a change of spin: into T₁, out of T₁ with light, and out of T₁ without light. The two authors say openly that their numbers cannot tell how much each of them has gained.

How far can this go? Put the heavy atom not at the edge but into the middle, and let the light come from its own electrons. The complex of ruthenium that you met in @sec:jab-five-molecules has done its change of spin after 40 fs [@bhasikuttan2002], and it gives its red light from the triplet with a lifetime of 650 ns [@wikipediarubpy2026]. From a second to less than a millionth of a second: this is the range in which chemists can set the clock of a triplet by the choice of an atom. The makers of screens use it (@exr:aft-screen).

## Check yourself

::: check chk:aft-order
@fig:aft-check-order shows three ring molecules with a different atom at the edge.

1. Order them by the lifetime of their afterglow in a frozen glass, the longest first.
2. The one with chlorine has a lifetime of 0.30 s. Estimate the lifetime of the one with bromine with @law:aft-heavy-atom.
3. In which of the three do most molecules get to T₁ at all? Why does this not follow from the lifetime of the afterglow?
:::

::: figure fig:aft-check-order {fig=p9-04-check-order-the-lifetimes width=1}
For @chk:aft-order. Three molecules, alike except for one atom.
:::
