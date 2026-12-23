---
title: Rings Under Strain
---

A chain of carbon atoms can turn at each bond. What happens when its two ends join? The bonds of the ring can no longer turn all the way, for the ring would break. Each turn at one bond now pulls at all the others. In a small ring even the angles are no longer free. Does that cost something, and can we measure it?

## Weigh the ring against a chain {#sec:trn-weigh-a-ring}

We need a fair comparison: two sets of molecules with the same atoms and the same kinds of bonds, one set with a ring and one without. Three molecules of propane have the same atoms as one cyclopropane and three molecules of ethane. Both sets have six C-C bonds and 24 C-H bonds. If a ring cost nothing, both sets would have about the same energy. @fig:trn-loop shows what the measured heats say.

::: figure fig:trn-loop {fig=o1-05-strain-by-a-loop width=0.8}
Two sets with the same atoms and the same bonds, on the scale of the heats of formation. The set with the ring stands higher.
:::

::: definition def:trn-ring-strain (Ring strain) {lean="none: a definition by a comparison of measured heats"}
The **ring strain** of a ring is the energy by which it stands above a chain of the same groups. The groups of the chain have their usual angles and are staggered. We give it for one mole of rings.
:::

::: example ex:trn-strain-of-three (The strain of the smallest ring)
**Cyclopropane.** *The heats of formation of the gases at 25 °C are 53.3 kJ/mol for cyclopropane, −84.0 for ethane and −104.7 for propane [@linstrom2026]. How large is the ring strain in @fig:trn-loop?*

*Solution.* One mole of cyclopropane and three moles of ethane have together
$$ \qty{53.3}{kJ/mol} + 3 \times (\qty{-84.0}{kJ/mol}) = \qty{-198.7}{kJ/mol}. $$
Three moles of propane have $3 \times (-104.7) = -314.1$ kJ/mol. The difference is
$$ \qty{-198.7}{kJ/mol} - (\qty{-314.1}{kJ/mol}) = \qty{115.4}{kJ/mol}. $$

*Check.* From ethane to propane a chain grows by one CH₂ group, and its heat of formation falls by 20.7 kJ/mol. Three such groups without strain would have −62.1. Cyclopropane has 53.3, and that is 115.4 more.
:::

The check shows the short way. Each CH₂ group in a free chain counts −20.7 kJ/mol. For a ring of $n$ groups you add $20.7 \times n$ to its heat of formation, and the result is the strain. In @fig:trn-strain-bars this is done for six rings and divided by the number of groups.

::: figure fig:trn-strain-bars {fig=o1-05-strain-bars width=0.8}
Ring strain for each CH₂ group, from the heats of formation of the gases [@linstrom2026]. The whole ring has 115, 109, 27, 1, 27 and 40 kJ/mol, from three atoms to eight.
:::

The ring of six has almost no strain, and the rings of three and four have the most. The zero of this scale is a convention: with another chain for comparison, a table gives cyclohexane 5 kJ/mol instead of 1 [@wikipediaringstrain2026]. The order of the rings stays the same.

## A good idea that was half right {#sec:trn-old-theory}

Why does size matter? Adolf von Baeyer had an answer that is easy to draw. Four single bonds of a carbon atom like to stand at 109.5° to each other. Let the ring be flat, like a coin. Then geometry gives the angle at each corner, and @fig:trn-flat-angles shows how much of it is wrong.

::: figure fig:trn-flat-angles {fig=o1-05-flat-angles width=1}
Four flat rings. The broken lines at the lowest corner open by 109.5°.
:::

A triangle has 60° and is wrong by 49.5°. A square is wrong by 19.5°, and a pentagon by only 1.5°. So far this fits the bars. But the idea goes on: a flat ring of six would have 120° and be too wide, and each larger ring would be worse. The ring of five should be the best of all. In @fig:trn-old-theory this forecast stands on the left.

::: figure fig:trn-old-theory {fig=o1-05-half-the-old-theory width=1}
Left, what the flat rings foretell. Right, how the ring of six gets away from it.
:::

Nature says no. Cyclohexane is *better* than cyclopentane, and rings of seven and eight are not bad either. The fault is in the word "flat". Hermann Sachse, an assistant in Berlin, saw in 1890 that a ring of six can have 109.5° at each corner if it leaves the plane. He sent folded paper models with his idea, and he died in 1893, when few had understood it. In 1918 Ernst Mohr took it up again, with the pattern of carbon atoms in diamond in front of him [@wikipediacyclohexaneconformation2026].

Three carbon atoms always lie in one plane, for three points do. All larger rings with single bonds only can fold, and all of them do.

## Two bills, and one that you know already {#sec:trn-two-bills}

A small ring pays for its angles. In cyclopropane the clouds of the bonds cannot lie on the straight lines between the atoms. The two clouds at one carbon atom open by about 104°, and the corner of the triangle has 60° [@wikipediacyclopropane2026]. So the clouds meet outside the triangle, as in @fig:trn-bent-bonds. Such a bond is *bent*, and it is weaker than a straight one, because its clouds overlap less.

::: figure fig:trn-bent-bonds {fig=o1-05-bent-bonds width=1}
A model of the clouds. Left, a straight C-C bond. Right, the three bent bonds of cyclopropane.
:::

The second bill you know from ethane. In a flat ring each CH₂ group stands exactly behind the next one, so all hydrogens hide each other. Two hidden pairs belong to each bond of the ring, and a pair costs 4.2 kJ/mol. A flat cyclopentane has ten pairs and would pay 42 kJ/mol for them, although its angles are nearly perfect.

But the measured strain of cyclopentane is only 27 kJ/mol. So it cannot be flat! It lifts one corner out of the plane, loses some of the hidden pairs, and pays a little more for its angles. @fig:trn-folds shows this, and also cyclobutane, which folds along a diagonal by about 25° [@wikipediacyclobutane2026].

::: figure fig:trn-folds {fig=o1-05-ring-of-four-folds width=1}
The carbon atoms of cyclobutane and cyclopentane in space.
:::

The ring of five has five corners, and any of them can be the one that is up. The fold runs around the ring like a wave, and it never stops [@wikipediaringstrain2026].

Does strain matter outside a table? It is energy that comes free when the ring opens. A ring of three opens in reactions that leave a ring of six untouched, and in a later chapter of this volume a ring of two carbon atoms and one oxygen atom lives from this.

::: check chk:trn-strain
1. @fig:trn-check-heat has four rings and four heats of burning, for one mole of CH₂ groups each. Which heat belongs to which ring?
2. Cyclopropane and cyclobutane have nearly the same strain in total, 115 and 109 kJ/mol. Why is a CH₂ group of cyclobutane still the better one?
3. A friend says that cyclopentane must be flat, because the pentagon has nearly the right angle. What did he leave out?
4. How large is the strain of a ring of seven groups with the heat of formation −117.9 kJ/mol?
:::

::: figure fig:trn-check-heat {fig=o1-05-check-which-ring-gives-heat width=0.8}
Four rings, and four heats of burning in kJ for one mole of CH₂ groups. The heats are sorted by size and not by ring.
:::
