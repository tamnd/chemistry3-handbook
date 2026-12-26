# Citation

Six records of the Crystallography Open Database (COD), <https://www.crystallography.net/cod/>. Each record takes its structure from a paper. We read the records and the public summaries of the papers, and not the papers.

| Record | Crystal | Paper | Book reference |
| --- | --- | --- | --- |
| 2200710 | Λ-tris(ethane-1,2-diamine)cobalt(III) triiodide monohydrate, 123 K | R. Matsuki, M. Shiro, T. Asahi and H. Asai, Acta Crystallographica E 57, 2001, pages m448 to m450, doi:10.1107/S1600536801015008 | `cod2200710` |
| 1525674 | a salt of the hexol ion, no temperature given | I. Bernal, J. Cetrullo and S. Berhane, Journal of Coordination Chemistry 52, 2000, pages 185 to 205 | `cod1525674` |
| 2006152 | pentaamminenitrocobalt(III) dichloride, 290 K | E. V. Boldyreva, J. Kivikoski and J. A. K. Howard, Acta Crystallographica C 53, 1997, pages 523 to 526, doi:10.1107/S0108270196014205 | `cod2006152` |
| 2100829, 2100830, 2100831 | the same salt at 116 K, before light and after 40 and 150 minutes of light | M. Kubota and S. Ohba, Acta Crystallographica B 48, 1992, pages 627 to 632, doi:10.1107/S010876819200404X | `cod2100829` |

## Files

`fetch.py` computes all numbers from the cell, the symmetry and the places of the atoms, so nobody typed them.

| File | What it holds |
| --- | --- |
| `extract/distances.csv` | the distance from cobalt to each neighbour, and from nitrogen to oxygen in the nitrite, in picometres |
| `extract/angles.csv` | the angles in the nitrite and at the atom that holds the cobalt, in degrees |
| `extract/hands.csv` | the hand of the three pairs round the cobalt in the middle, Λ or Δ, and the mean turn from the lower to the upper triangle; 60 degrees is the regular octahedron |
| `extract/places.csv` | the places of the atoms that the drawings use, in picometres from the cobalt in the middle |

## Uncertainty

- The records 2200710, 2006152 and 2100829 are good to about 0.5 pm. The record 1525674 gives no uncertainty.
- The places of the nitrito part in 2100830 and 2100831 are uncertain by 5 pm and more, because only a part of the ions has changed. In these records the oxygen that holds the cobalt was put on the same place as the nitrogen of the other part. So its distance is an assumption of the authors and not a separate measurement.
- The files of 1992 give no temperature and no times. The 116 K, the lamp and the 40 and 150 minutes are in the summary of the paper. That the three files belong to the three states in this order follows from their names (a, b and c) and from the nitrito part, which is only in the second and the third.
- The hand in 1525674 is that of the ion in the list. The crystal has a centre of symmetry, so it holds both hands in equal number.
- Hydrogen atoms are left out.
