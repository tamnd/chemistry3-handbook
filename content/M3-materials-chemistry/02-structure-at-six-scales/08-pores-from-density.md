---
title: Data lab, pores from a density
---

Six small blocks lie on a bench. All are alumina. Somebody has weighed and measured them, and then each took a bath and was weighed again. You find out how much of each is nothing, and which job it fits. One line has a mistake.

::: lab lab:spo-pores-from-density (Six white blocks) {kind=data data=M3/grains-model}
**Question.** How large is the porosity of each block, and which size in the table must be wrong?

**The data.** All numbers are invented. The full density of alumina is 3.987 g/cm³ [@wikipediaaluminiumoxide2026]. The last column is the mass of the water that went in. The sizes were read to 0.1 mm.

| Block | Mass in g | Size in mm | Water taken up in g |
| :-- | --: | :-- | --: |
| A | 7.90 | 20.0 × 20.0 × 5.0 | 0.00 |
| B | 8.64 | 30.0 × 20.0 × 4.0 | 0.20 |
| C | 12.00 | 25.0 × 25.0 × 8.0 | 1.95 |
| D | 15.15 | 40.0 × 10.0 × 10.0 | 0.02 |
| E | 22.60 | 50.0 × 50.0 × 2.0 | 0.01 |
| F | 6.73 | 15.0 × 15.0 × 15.0 | 0.10 |

1. Compute the volume, the density and the porosity of each block.
2. One result is impossible. Which one, and why? Which of its three sizes was most likely read wrongly?
3. Compute the open porosity from the water, for a density of 1.00 g/cm³. What is left is closed.
4. Give each block a job: a filter for hot gas, a light block that keeps heat in, a tube that must not leak. Which blocks fit, and which number decided?
5. How sure is the porosity of block A, when each size is uncertain by 0.1 mm?
:::

## Compare {#sec:spo-blocks-compare}

| Block | Density in g/cm³ | Porosity | open | closed |
| :-- | --: | --: | --: | --: |
| A | 3.95 | 0.9 % | 0 % | 0.9 % |
| B | 3.60 | 9.7 % | 8.3 % | 1.4 % |
| C | 2.40 | 39.8 % | 39.0 % | 0.8 % |
| D | 3.79 | 5.0 % | 0.5 % | 4.5 % |
| E | 4.52 | impossible | 0.2 % | |
| F | 1.99 | 50.0 % | 3.0 % | 47.0 % |

*The mistake.* Block E would be denser than alumina without a single pore. No porosity can be negative. The thin side is the suspect, because there a small slip counts most. With 2.4 mm in place of 2.0 mm the density is 3.77 g/cm³, and the block has 5.5 percent of pores. But this is a guess of ours. The right thing is to measure block E again, and not to repair the table at the desk.

*The jobs.* C is the filter: nearly all of its pores are open. F is the light block: half of it is air, and the air is shut in. A and D can become a tube that does not leak. B looks nearly as full as D, and yet it leaks, for its pores are open. The porosity by itself would have put B and D together. The second weighing took them apart.

*Block A.* The size of 5.0 mm is uncertain by 2 percent. So the porosity is $0.9 \pm 2$ percent, and the block may as well be full.

*What this table cannot tell.* A mistake that makes a block look *lighter* gives no impossible number. If the size of B were wrong, nobody would see it. One wrong line showed itself. That does not make the other five right.
