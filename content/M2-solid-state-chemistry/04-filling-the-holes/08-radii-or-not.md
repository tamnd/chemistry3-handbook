---
title: Data lab, radii or not
---

If ions were balls, each distance would be the sum of two radii. You test this with fifteen crystals. Some will not play along, and it is worth looking at who they are.

::: lab lab:hol-radii-or-not (Radii or not) {kind=data data=M2/distances-and-radii}
**Question.** For which crystals is the distance between neighbours the sum of the radii, and what do the others have in common?

**The data.** The distances are computed from fifteen entries of the Crystallography Open Database. The number in the second column is the number of the entry. The sources are listed in the notes of this chapter.

| Crystal | Record | Neighbours of metal, of X | Distance, pm |
| ---------------- | -------: | ------: | -----: |
| Li₂O | 4121514 | 4, 8 | 199.8 |
| MgO | 9008671 | 6, 6 | 210.6 |
| CaO | 9008605 | 6, 6 | 240.5 |
| TiO₂, rutile | 9004141 | 6, 3 | 195.9 |
| NaF | 9007457 | 6, 6 | 231.7 |
| KF | 9008652 | 6, 6 | 267.4 |
| CaF₂ | 2300449 | 8, 4 | 236.6 |
| NaCl | 9003308 | 6, 6 | 282.0 |
| KCl | 9003112 | 6, 6 | 314.4 |
| KI | 9008654 | 6, 6 | 353.3 |
| ZnS | 9000107 | 4, 4 | 234.2 |
| CdS | 9008862 | 4, 4 | 253.2 |
| AgBr | 9008596 | 6, 6 | 288.7 |
| AgI | 1529745 | 4, 4 | 281.7 |
| CdI₂ | 9009138 | 6, 3 | 298.5 |

In rutile, CdS and AgI the distances from one metal ion are not all equal, and the table gives the mean. The radii come from Shannon's table [@shannonpymatgen2023; @shannoncompiled2026]. The number in brackets is the number of neighbours.

| Ion | Radius, pm |
| ------ | ------------------------- |
| Li⁺ | 59 (4), 76 (6) |
| Na⁺, K⁺ | 102 (6), 138 (6) |
| Mg²⁺ | 72 (6) |
| Ca²⁺ | 100 (6), 112 (8) |
| Ti⁴⁺ | 60.5 (6) |
| Zn²⁺ | 60 (4), 74 (6) |
| Cd²⁺ | 78 (4), 95 (6) |
| Ag⁺ | 100 (4), 115 (6) |
| O²⁻ | 136 (3), 138 (4), 140 (6), 142 (8) |
| F⁻ | 130 (3), 131 (4), 133 (6) |
| S²⁻, Cl⁻ | 184 (6), 181 (6) |
| Br⁻, I⁻ | 196 (6), 220 (6) |

For the last four ions the table has a value for six neighbours only. Take it in all crystals.

**Safety.** This is work with a table and a pencil. Compounds of cadmium are poisonous, and nobody needs the solids for it.

**Do this.**

1. Choose for each crystal the two radii with the right number of neighbours, and add them.
2. Compute the miss in percent: distance minus sum, divided by the sum.
3. Draw the distance against the sum. Add the line on which both are equal.
4. Mark all crystals that miss by more than 3 percent. Which metals are in them?
5. Do step 1 for ZnS once more with the radius of zinc for *six* neighbours. How large is the miss now?

**What you write down.** A table with fifteen rows and the columns sum and miss, your drawing, and two sentences: one says for which crystals you would trust a sum of radii, the other says what the exceptions have in common.
:::

## What we found {#sec:hol-lab-radii}

Cover this part until your drawing stands. A script of ours made the same table.

| Crystal | Sum, pm | Miss, % | Crystal | Sum, pm | Miss, % |
| ------ | -----: | -----: | ------ | -----: | -----: |
| Li₂O | 201 | −0.6 | KCl | 319 | −1.4 |
| MgO | 212 | −0.7 | KI | 358 | −1.3 |
| CaO | 240 | +0.2 | ZnS | 244 | −4.0 |
| TiO₂ | 196.5 | −0.3 | CdS | 262 | −3.4 |
| NaF | 235 | −1.4 | AgBr | 311 | −7.2 |
| KF | 271 | −1.3 | AgI | 320 | −12.0 |
| CaF₂ | 243 | −2.6 | CdI₂ | 315 | −5.2 |
| NaCl | 283 | −0.4 | | | |

::: figure fig:hol-lab-line-of-radii {fig=m2-04-lab-line-of-radii width=1}
Fifteen distances against the sums of the radii. Ten lie on the line within 3 percent. Five lie below it, by 3.4 to 12 percent.
:::

*Step 4.* The five are ZnS, CdS, AgBr, AgI and CdI₂. The metals are zinc, cadmium and silver. All five distances are too *short*, and none is too long.

*What it could mean.* Zinc, cadmium and silver have full d shells under their outer electrons, and their partners here have large, soft clouds. Such pairs share electrons, and a shared pair pulls two atoms closer than two balls can come (@sec:hol-soft). Your drawing does not prove this. It shows where to look.

*Step 5.* With 74 pm the sum is 258 pm and the miss −9.2 percent. So more than half of the miss would come from a wrong choice in the table. This is the most common mistake with radii.

Now be careful again. How surprised should you be that the oxides and fluorides lie on the line? Not much. The radii were *made* from measured distances, most of them in oxides and fluorides. Such a test looks at the same thing twice. More interesting are chlorides and iodides of sodium and potassium. And two radii in the table are weak: the values for silver with four and six neighbours are marked there as computed from a rule and not as an average of many crystals. A part of the miss of AgBr and AgI may come from this.

No person has done this lab with the chapter in hand yet.
