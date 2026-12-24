---
title: Summary
---

A line of letters goes in, and four answers come out: the neighbours, the formula, the rings, and whether two lines may be the same molecule. @fig:gph-summary shows the way.

::: figure fig:gph-summary {fig=f5-11-summary-graphs width=1}
From the line to the lists, and from the lists to the answers, with the section in which each step is made.
:::

1. *A molecule is two lists.* One has the atoms with their numbers, the other the bonds as pairs (@def:gph-graph). The numbers are free. There is no shape in the lists.
2. *A line is read with a finger, a pile and a waiting place.* The pile is for the brackets, and the places are for the digits (@alg:gph-read). The hydrogens that nobody wrote are filled in from the usual number of bonds (@alg:gph-fill).
3. *Rings are bonds minus atoms plus pieces.* It does not matter which bonds you take away first (@thm:gph-ring-count). A bond is in a ring when nothing falls off without it.
4. *Different is easy to prove, and the same is hard.* One label that does not agree is enough for "different" (@alg:gph-refine). For "the same" you need a partner for each atom, and "no difference found" is not a proof.

## Formulas

| Formula | What it is good for | When it fails |
| ------------------------ | ------------------------ | ------------------------ |
| $R = E - V + P$ | the ring count from the two lists | when a bond is missing in the list, or $P$ is taken as 1 for a salt |
| $E = V - P$ | a molecule without rings; the bonds of a walk | as soon as one ring is closed |
| hydrogens = usual number − bonds | the formula from a line | for atoms with a charge, and for the unusual cases |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------- | ------------ |
| $V$ | number of atoms besides hydrogen | @sec:gph-take-away |
| $E$ | number of bonds between them; a double bond counts once | @sec:gph-take-away |
| $P$ | number of pieces that are not joined | @sec:gph-two-pieces |
| $R$ | ring count | @thm:gph-ring-count |
| `*Molecule`, `&m` | the same molecule and not a copy | @sec:gph-card-in-go |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Why does each bond stand two times in the table of neighbours? (@sec:gph-neighbours)
2. Why does a bracket need a pile and a digit a place of its own? (@sec:gph-finger)
3. When does the program refuse a line, and when does it fill up a wrong one without a word? (@sec:gph-rule-ends)
4. How do 28 and 31 become 4? (@ex:gph-rings)
5. Why does the cage with four faces have only three rings? (@sec:gph-eye)
6. What does "no difference found" prove? (@sec:gph-no-difference)
