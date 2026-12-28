---
title: Two ways to cut corners
---

The equation for the electrons of a molecule has been known since 1926. For one electron we can solve it. For the ten electrons of water nobody has an exact solution, and no larger computer will change this soon: with a small set of functions two water molecules already have $4 \times 10^{19}$ determinants (@prop:mis-growth). So each number that a program prints comes from an equation that somebody made easier first. There are two places to make it easier, and they have nothing to do with each other.

## Save on the electrons, or save on the functions {#sec:lev-two-savings}

Think of a tailor who has to make a coat for less money. He can use a simpler cut, or he can use a coarser cloth. A fine cloth does not mend a bad cut.

**The cut is the method.** It says how the electrons feel each other. In the cheapest way each electron feels only the mean cloud of all the others. In dearer ways they keep out of each other's way, first two at a time, then three at a time. At the end of this road stands the full equation.

**The cloth is the basis set.** It says out of which functions the orbitals are made (@sec:scf-three-bells). With seven functions the orbitals of water are coarse. With 115 they are fine. At the end of this road stand infinitely many functions.

::: figure fig:lev-two-axes {fig=q2-02-two-axes-of-saving width=1}
The two places to save. Upwards the electrons feel each other better, to the right the orbitals get more functions. Only the corner at the top on the right has the exact answer, and both ways have to be gone to reach it.
:::

Each calculation has one place in @fig:lev-two-axes, and you have to say both coordinates to name it. This is the reason for the odd names with a slash.

::: definition def:lev-level (Level of theory) {concept=level-of-theory lean="none: a naming rule"}
The **level of theory** of a calculation is its method together with its basis set. We write the method, a slash and the set, as in "B3LYP/def2-TZVP". Two slashes mean "at the structure of": in "A//B" the energy is that of level A, and the places of the nuclei come from level B.
:::

A paper may say "a high level of theory was used". Now you know what to ask: high in which direction?

## Read the name aloud {#sec:lev-read-aloud}

Names of methods look like the number plates of cars. They become readable when you cut them at the right places. Take a long one, B3LYP-D4/def2-TZVP//GFN2-xTB, and start in the middle, at the two slashes (@fig:lev-read-aloud).

::: figure fig:lev-read-aloud {fig=q2-02-read-the-name-aloud width=1}
A long name in four pieces. The two slashes cut it into an energy and a structure. The single slash cuts the energy into a method and a set. The hyphen marks something that was added to the method.
:::

Aloud it says: "The energy by B3LYP with the correction D4, in the set def2-TZVP, for the structure that GFN2-xTB found." You do not need to know yet what B3LYP is. You can already say four things about this calculation. Two programs or two runs took part. The structure is from a cheaper level than the energy. Something was added to B3LYP. And if a paper gives only "B3LYP" as its method, one half of the name is missing, and nobody can repeat the number.

GFN2-xTB has no slash of its own. It carries its small set with it, and you cannot choose another one.

## The map {#sec:lev-map}

How much does it matter where you stand? Take one small molecule, water, and go to many places with it. A database of the American institute NIST has its energy by many methods in many sets [@cccbdbenergy2022]. We took seven methods and seven sets. Two things can be compared with a reference. One is the energy of making water from its gases, $\ce{H2 + 1/2 O2 -> H2O}$, with the nuclei held still. The other one is the dipole moment (@fig:lev-map).

::: figure fig:lev-map {fig=q2-02-map-of-method-and-set width=1}
Water at 49 places of the map. Left, the error of the energy of making it from hydrogen and oxygen, in kJ/mol, against −263.9 kJ/mol from the set W4-11 [@karton2011]. Right, the error of the dipole moment in hundredths of a debye, against the measured 1.855 D [@cccbdb2022]. The computed numbers are from a table of others [@cccbdbenergy2022]. It has no dipole moment for CCSD(T).
:::

Look first at one row, from left to right. In the row of HF the error of the energy begins at 182 kJ/mol and ends at 36. On the way it was once as low as 28, and then it went up again. Then look at one column, from bottom to top. In the last column, the largest set, HF is wrong by 36 kJ/mol, the functionals by 11 to 22, MP2 by 12 and CCSD(T) by less than 1. In the first column the same climb does harm: 182 for HF becomes 240 for CCSD(T). The map has no slope that falls evenly to the corner. It has hills.

One field deserves a longer look. The simplest functional, LDA, is wrong by only 4 kJ/mol in the set cc-pVTZ. In the two larger sets it is wrong by 17. Such a number is right for the wrong reason: two errors of opposite sign have cancelled. The next molecule may have two errors of the same sign.

So what is the safe way over the map? Walk in one direction at a time, and watch the number.

::: figure fig:lev-walk {fig=q2-02-walk-to-the-corner width=1 interactive=walk-to-the-corner}
Two roads to the corner for the energy of making water. The grey road improves the set first and then the method. The red road improves the method first. The number in each field is the error in kJ/mol, as in @fig:lev-map. In the moving form you go step by step.
:::

On the grey road the error falls from 182 to 48 and then to 36 kJ/mol, and one more set changes nothing. Now you know what HF can do. The step up to MP2 brings −12, and CCSD(T) comes to less than 1. On the red road the first two steps make it worse: 182 becomes 254 and then 240. Only the better sets help, with 41, 3 and less than 1. Both roads end at the same place. But if you stop the red road after two steps, you will tell everybody that a dear method is worse than a cheap one.

This gives a rule that will come back in the whole volume. **Go to the end of one road before you judge the other one.** If a method gives a bad number in a small set, you do not know yet which of the two is to blame.

::: check chk:lev-place
1. @fig:lev-place has six names and an empty map. Put each name in its place.
2. "MP2/cc-pVTZ//B3LYP/def2-SVP". Say it aloud. For which part was the larger set used, and why could that be sensible?
3. A colleague computes a number by HF in three sets, and it settles. He says that it is now exact. What has he reached?
:::

::: figure fig:lev-place {fig=q2-02-check-place-the-name width=0.95}
For question 1 of @chk:lev-place. Six names, and a map with six empty places.
:::
