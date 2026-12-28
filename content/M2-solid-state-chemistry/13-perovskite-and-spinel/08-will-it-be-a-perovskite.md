---
title: Data lab, will it be a perovskite?
---

Goldschmidt asked for three radii and gave an answer. Now you are the one who draws the limits. Twenty oxides wait, and somebody has measured each of them.

::: lab lab:pvk-tolerance (Will it be a perovskite?) {kind=data data=M2/tolerance}
**Question.** Which limits for the tolerance factor sort twenty oxides best, and how much are your limits worth for others?

**The data.** The twenty are a choice of ours from the 576 solids of a paper of 2019 [@bartel2019]. The radii are those that the authors used, from Shannon's table. "Yes" means that the solid was found with the perovskite structure, straight or leaned.

| No. | Oxide | Found | No. | Oxide | Found |
| --: | ------ | ---- | --: | ------ | ---- |
| 1 | MgSiO₃ | yes | 11 | SrGeO₃ | yes |
| 2 | MgGeO₃ | no | 12 | SrTiO₃ | yes |
| 3 | MgTiO₃ | no | 13 | SrSnO₃ | yes |
| 4 | CaSiO₃ | yes | 14 | SrZrO₃ | yes |
| 5 | CaGeO₃ | yes | 15 | SrCeO₃ | yes |
| 6 | CaTiO₃ | yes | 16 | BaSiO₃ | no |
| 7 | CaSnO₃ | yes | 17 | BaGeO₃ | no |
| 8 | CaZrO₃ | yes | 18 | BaTiO₃ | yes |
| 9 | BaCeO₃ | yes | 19 | BaSnO₃ | yes |
| 10 | SrSiO₃ | no | 20 | BaZrO₃ | yes |

| Ion | Radius, pm | Ion | Radius, pm |
| ------ | -----: | ------ | -----: |
| Mg²⁺ (8 neighbours) | 89 | Si⁴⁺ | 40 |
| Ca²⁺ (12) | 134 | Ge⁴⁺ | 53 |
| Sr²⁺ (12) | 144 | Ti⁴⁺ | 60 |
| Ba²⁺ (12) | 161 | Sn⁴⁺ | 69 |
| O²⁻ | 140 | Zr⁴⁺ | 72 |
| | | Ce⁴⁺ | 87 |

Shannon has no value for magnesium with twelve neighbours, and so the authors took the one for eight. For titanium they round 60.5 to 60.

**Safety.** This is work with a table and a pencil. Compounds of barium that dissolve are poisonous, and nobody needs any of the solids for it.

**Do this.**

1. Compute the factor of all twenty with @eq:pvk-tolerance. A spreadsheet helps, but a pencil is enough.
2. Draw a line from 0.80 to 1.20. Put each oxide on it, with a full mark for yes and an open one for no.
3. Choose two limits that sort the twenty as well as possible. Write them down.
4. Count the hits of your limits. Then count the hits of the limits 0.825 and 1.059 of the paper.
5. How many hits has the rule "always yes"?
6. Now the important question. The paper has 369 oxides. Will your limits be better or worse than those of the paper on all of them? Write down a guess and a reason before you read on.

**What you write down.** A table with twenty factors, your drawing, your limits, three numbers of hits, and the guess of step 6.
:::

## What we found {#sec:pvk-lab-limits}

Cover this part until your guess is written.

| Oxide | $t_\mathrm{G}$ | | Oxide | $t_\mathrm{G}$ | |
| ------ | -----: | ---- | ------ | -----: | ---- |
| MgTiO₃ | 0.810 | no | CaGeO₃ | 1.004 | yes |
| MgGeO₃ | 0.839 | no | SrTiO₃ | 1.004 | yes |
| SrCeO₃ | 0.885 | yes | BaZrO₃ | 1.004 | yes |
| MgSiO₃ | 0.900 | yes | BaSnO₃ | 1.018 | yes |
| CaZrO₃ | 0.914 | yes | SrGeO₃ | 1.041 | yes |
| CaSnO₃ | 0.927 | yes | BaTiO₃ | 1.064 | yes |
| BaCeO₃ | 0.938 | yes | CaSiO₃ | 1.076 | yes |
| SrZrO₃ | 0.947 | yes | BaGeO₃ | 1.103 | no |
| SrSnO₃ | 0.961 | yes | SrSiO₃ | 1.116 | no |
| CaTiO₃ | 0.969 | yes | BaSiO₃ | 1.182 | no |

*Steps 3 and 4.* Limits like 0.85 and 1.09 sort all twenty without a mistake. The limits of the paper make three: MgGeO₃, BaTiO₃ and CaSiO₃. So yours are better, 20 against 17?

*Step 5.* "Always yes" has 15 hits of 20.

*Step 6.* We took 0.85 and 1.09 to all 369 oxides. They are right for 282, and the limits of the paper are right for 305. On all 576 solids it is 416 against 425.

So your perfect rule is the worse one. Why? You made the limits *after* you had seen the twenty. With two free numbers and a line of twenty points it is easy to hit everything. A rule shows its worth on solids that it has not seen. This is the most useful sentence of this lab, and it holds for each rule in each science.

*Look at the losers.* Three of the five that are no perovskites have silicon or germanium with a large ion: the factor is above 1.1. The other two have magnesium, the smallest A ion. Nothing in the list has a carbonate or a borate in it. We chose the twenty from families where the factor works well. On the 369 oxides it is right for 83 percent.

*One more catch.* MgSiO₃ and CaSiO₃ say "yes", and yet no stone of the garden is one. They have this structure under the pressure of the deep Earth (@sec:pvk-under-your-feet). "Found with this structure" does not say at which pressure.

No person has done this lab with the chapter in hand yet.
