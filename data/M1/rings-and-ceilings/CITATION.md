# Citation

- Four lactones with a ring of six: P. Olsén, K. Odelius and A.-C. Albertsson, "Thermodynamic Presynthetic Considerations for Ring-Opening Polymerization", *Biomacromolecules* 17, 699-709 (2016), https://doi.org/10.1021/acs.biomac.5b01698, PMC4793204. The book reference is `olsen2016thermodynamic`.
- The lactone with a ring of five: W. Zhao, J. He and Y. Zhang, "Chemical closed-loop recycling of polymers realized by monomer design", *Fundamental Research* 5, 951-965 (2025), https://doi.org/10.1016/j.fmre.2024.05.015, PMC12167886. The book reference is `monomerdesign2025`.

## File

- `extract/lactones.csv`: heat, entropy and ceiling for the opening of five lactones. Everything belongs to 1 mol/L. An empty place means that the text of the review does not have the number.

| Column | What it holds |
| --- | --- |
| `ring` | the number of atoms in the ring |
| `group` | what hangs on the ring |
| `heat` | the heat that one mole of rings gives off, in kJ |
| `entropy` | the entropy that one mole of rings loses, in J/K |
| `ceiling` | the ceiling temperature that the review prints, in °C |

`SHA256SUMS` has also the two texts, without tags and spaces, as the program saves them (`PMC4793204.txt`, `PMC12167886.txt`). The texts are not kept here.

## A slip in the review

The sentence with the three heats says "δVL = −20 kJ/mol" for the third ring, but δVL is already the first ring, and the sentence before it names the third one as δDL. We read the number as the heat of δDL. With the entropy of δDL it gives the ceiling that the review prints for δDL, within one degree.

## Uncertainty

Neither review gives an uncertainty in its text. The ceilings follow from the heats and the entropies within two degrees, so they are probably not separate measurements. `fetch.py` looks for each number in the text of the two reviews. No person has compared the table with the pages yet.
