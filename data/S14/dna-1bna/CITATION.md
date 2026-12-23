# Citation

Two pairs of a piece of DNA with twelve pairs, and the lengths of all dotted lines between its bases. S14, Chapter 10, draws the two pairs.

H. R. Drew, R. M. Wing, T. Takano, C. Broka, S. Tanaka, K. Itakura and R. E. Dickerson, "Structure of a B-DNA dodecamer: conformation and dynamics", *Proc. Natl. Acad. Sci. USA* 78, 2179 (1981), doi:[10.1073/pnas.78.4.2179](https://doi.org/10.1073/pnas.78.4.2179). We read the entry 1BNA of the Protein Data Bank, <https://files.rcsb.org/view/1BNA.pdb>, on 2026-12-23, and not the paper. The book reference is `drew1981`.

| File | What it holds |
| --- | --- |
| `extract/two-pairs.csv` | the places of the atoms of the bases, and of the first carbon atom of the sugar, for pair 3 (C with G) and pair 5 (A with T), in ångström, as in the entry |
| `extract/dotted-lines.csv` | for each of the twelve pairs the distance between the two atoms at the ends of each hydrogen bond, computed from the entry. The hydrogen atoms are not in the entry |

## Uncertainty

- The entry gives a resolution of 1.90 ångström and an R value of 0.178. It gives no estimated error for the places of the atoms.
- Pairs of the same kind show the scatter. In the eight pairs of C with G the three lengths go from 2.61 to 2.88, from 2.72 to 3.09 and from 2.69 to 3.06 ångström. In the four pairs of A with T the two lengths go from 2.87 to 3.25 and from 2.70 to 2.85. So a single length is not surer than some tenths of an ångström, and Chapter 10 prints none of them.
- The hydrogen atoms in the figure are not measured. The figure program puts them at the usual length of the bond.
