# Citation

Four entries of the Protein Data Bank, got from https://files.rcsb.org/download/ on 2026-12-24.

| Entry | What it is | Book reference |
| --- | --- | --- |
| [4CHA](https://www.rcsb.org/structure/4CHA) | alpha-chymotrypsin at 1.68 angstrom, H. Tsukada and D. M. Blow, 1985 | `pdb4cha` |
| [5F19](https://www.rcsb.org/structure/5F19) | human cyclooxygenase-2 after aspirin, M. J. Lucido and others, 2016 | `lucido2016` |
| [3I40](https://www.rcsb.org/structure/3I40) | insulin at 1.85 angstrom, V. I. Timofeev and others, 2010 | `pdb3i40` |
| [1FQG](https://www.rcsb.org/structure/1FQG) | a lactamase with an opened penicillin on its serine, N. C. Strynadka and others | `pdb1fqg` |

## Files

All files are atoms of the entries, taken by `fetch.py`, the first place only where an atom has two. The columns are the letter of the chain, the name and the number of the unit, the name of the atom, the element, and x, y, z in angstrom (0.1 nm).

- `extract/triad.csv`: serine 195, histidine 57 and aspartate 102 of both molecules in 4CHA, with the two N of the hole.
- `extract/channel.csv`: the changed serine 530 of chain A in 5F19 (its name there is OAS) and six neighbours.
- `extract/insulin.csv` and `extract/lactamase.csv`: the atoms N, CA, C and O of each unit in 3I40 and 1FQG.

## Uncertainty

- No hydrogen atom is seen at these resolutions. A place is known to a tenth of an angstrom or a few tenths.
- The program that fits the atoms to the spots is helped with known lengths and planes. So the lengths and the flatness of the links are not independent of what is known from small crystals.
- The places are a mean over many molecules and over the time of the measurement.
- In 1FQG a glutamate of the enzyme has been changed to an asparagine.
