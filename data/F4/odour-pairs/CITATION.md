# Citation

Two studies of how well people tell mirror images apart by the nose. Only the abstracts were read, in the records of Europe PMC, on 2026-12-23. The papers are closed.

- M. Laska, P. Teubner, "Olfactory discrimination ability of human subjects for ten pairs of enantiomers", *Chemical Senses* 24, 161, 1999, doi:10.1093/chemse/24.2.161, reference `laska1999`.
- M. Laska, "Olfactory discrimination ability of human subjects for enantiomers with an isopropenyl group at the chiral center", *Chemical Senses* 29, 143, 2004, doi:10.1093/chemse/bjh019, reference `laska2004`.

## Files

- `extract/pairs.csv`: 10 pairs of 1999 and 9 pairs of 2004, in the order of the abstracts. `told_apart` is `yes` when the group of 20 people as a whole could tell the two mirror images apart.
- `extract/people.csv`: for each study the number of people and pairs, and how many pairs the best and the weakest person could tell apart. The abstracts say how many the weakest person failed: 9 of 10 and 6 of 9. We subtracted.
- `extract/skeletons.csv`: a line of SMILES for each of the 17 substances, without the hands, and four marks that we read from it.

| Column | What it holds |
| --- | --- |
| `centres` | the number of centres |
| `prop_1_en_2_yl_at_a_centre` | is a group C(CH3)=CH2 on a centre of the ring? |
| `methyl_across` | is there also a CH3 at the ring atom across from it? |
| `oxygen_beside_methyl` | is there also an oxygen at the ring atom beside the one with the CH3? |

## How it was made

A program typed the names and the numbers from the abstracts. `fetch.py` gets the abstracts again and looks for each of them in the right half of the sentence. We wrote the lines of SMILES ourselves. RDKit counted the centres and tested the three other marks, and it agreed with all 17 rows. No person has compared the tables with the abstracts yet.

## Uncertainty

- The abstracts give no number of right answers and no limit for "told apart". The columns are only yes and no.
- `no` means that the group did not do better than guessing by enough. It does not show that the two smell the same.
- Rose oxide, menthol and others have more than one centre. The abstracts name the (+) and the (-) form and do not say which forms of the skeleton they are.
