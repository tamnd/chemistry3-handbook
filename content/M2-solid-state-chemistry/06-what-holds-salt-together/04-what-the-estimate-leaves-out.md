---
title: What the Estimate Leaves Out
---

## Every cloud pulls on every cloud {#sec:hld-clouds}

The simple estimate stays a few percent short for each of these salts. A fault that always has the same sign is no accident. Something that pulls is missing.

You know this pull from atoms that have no charge at all. The electrons of two neighbours move, and they avoid each other a little. This gives the dispersion force, which makes argon a liquid in the cold. Ions have electrons too. A chloride ion has as many as an argon atom, and it holds them less tightly. So clouds pull on clouds in salt as well, chloride on sodium and chloride on chloride.

This pull falls off fast, with the sixth power of the distance. It is small. In 1933 Mayer computed that it is still much larger than people had believed [@mayer1933].

## The balance of salt {#sec:hld-balance}

Now all parts can go into one account. We take constants for the push and the clouds that were made for salt and are printed in an open paper [@zykova2005]. They were chosen so that the model gives the right crystal, so do not call the result a prediction. We added the parts over all ions ourselves.

| Part | kJ/mol | Where it comes from |
| --- | --: | --- |
| pull of the charges | −861.0 | the constant and the distance |
| push of the clouds | +107.6 | an exponential, neighbour by neighbour |
| pull of the clouds | −24.3 | terms with $1/d^6$ |
| motion that never stops | +6.0 | the quantum motion at 0 K |
| sum | −772 | |
| from the ladder of heats | −787 | measured heats at 25 °C |

::: figure fig:hld-four-parts {fig=m2-06-four-parts-of-the-energy width=1}
The account of salt. The scale begins at −720, so the first arrow is cut. The clouds pull the sum below the estimate, and the motion lifts it a little.
:::

The last part needs a word. Even at the absolute zero, ions are never at rest. This rest motion has an energy of $\tfrac98R\theta_\mathrm{D}$ for each mole of atoms (@eq:qui-zero-point). Salt has two moles of ions in a mole and a Debye temperature of 321 K [@lewis1967], which makes 6.0 kJ/mol.

The sum is 2 % short of the ladder. Is that the fault of the model or of the comparison? Both have a part in it: the ladder is not for 0 K, and the constants carry the errors of the measurements behind them. We leave the 2 % open and do not push them away.

::: figure fig:hld-coulomb {fig=m2-06-error-coulomb-is-all width=1}
Two accounts. In (a) the pull of the charges is called the lattice energy, and it is 9 % too deep. In (b) it has company.
:::

> **What do you trust least?** Not the pull: it is geometry with one measured distance. Not the motion: it is small and measured. The weak points are the push and the clouds. Each of them can be made larger if the other is made larger too, and the sum hardly shows it.

## Why caesium chloride exists {#sec:hld-caesium-chloride}

Now go back to the gap of @sec:hld-eight-should-win. The CsCl type has a slightly better constant, and it lost because of its longer distance. What do the clouds say?

In the CsCl type the second neighbours are close, at only 1.155 times the nearest distance. In the NaCl type they are at 1.414. A force with $1/d^6$ notices this. If you add $1/d^6$ over all neighbours, in units of the nearest one, the NaCl type gives 8.4 and the CsCl type 12.3. Half as much again!

For sodium chloride this is not enough. With its constants the clouds would give −33 in place of −24 kJ/mol, and the loss in our simple model was over 20. But caesium ions and iodide ions have large soft clouds with many electrons. There the clouds pull much more, and they turn the balance. This is how Mayer explained the type of $\ce{CsCl}$, $\ce{CsBr}$ and $\ce{CsI}$ [@mayer1933].

So a part of 3 % of the energy decides the whole pattern. It is as in an election: the large parties stand equal, and the small one chooses.

There is a second way to turn the balance. Squeeze. Under about 27 to 30 GPa ordinary salt goes over to the CsCl type, and its volume falls by about 5 % [@badin2021; @rastogi2022]. Pressure pays for a small volume. You can estimate this pressure yourself in @exr:hld-squeeze-into-eight.

::: check chk:what-the-estimate-leaves-out
1. For $\ce{LiF}$ at 201.4 pm the parts are: pull −1205.6, push +181.4, clouds −19.0 kJ/mol [@devereux2026]. What is the sum, and how far is it from the 1046 of the ladder, before the motion is added?
2. Lithium ions have two electrons and iodide ions 54. For which salt would you expect the largest share of the clouds, $\ce{LiF}$ or $\ce{CsI}$?
:::
