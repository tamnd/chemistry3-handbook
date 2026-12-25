# Citation

Two entries of the Protein Data Bank.

- [5F19](https://www.rcsb.org/structure/5F19), a human cyclooxygenase with the acetyl group of aspirin on serine 530. M. J. Lucido, B. J. Orlando, A. J. Vecchio and M. G. Malkowski, "Crystal Structure of Aspirin-Acetylated Human Cyclooxygenase-2: Insight into the Formation of Products with Reversed Stereochemistry", *Biochemistry* **55**, 1226-1238 (2016). doi:[10.1021/acs.biochem.5b01378](https://doi.org/10.1021/acs.biochem.5b01378). The book references are `lucido2016` and `pdb5f19`.
- [1HWK](https://www.rcsb.org/structure/1HWK), a part of human HMG-CoA reductase with a statin in its pocket. E. S. Istvan and J. Deisenhofer, "Structural mechanism for statin inhibition of HMG-CoA reductase", *Science* **292**, 1160-1164 (2001). doi:[10.1126/science.1059344](https://doi.org/10.1126/science.1059344). The book references are `istvan2001` and `pdb1hwk`.

We read the entries and the abstracts. We did not read the papers.

## What was measured

X-rays went through crystals, and the places of the atoms were computed from the spots. The set is for looking at a pocket. It holds no amounts, no doses and no strengths.

## Files

The files are lines of the entries, taken by `fetch.py`. The columns are the entry, the chain, the residue and its number, the name of the atom, the element, and x, y, z in angstrom (0.1 nm).

- `extract/serine-530.csv`: chain A of 5F19, all atoms of serine 530 with its acetyl group (residue OAS) and of the six residues around it. The atoms C1A, OAC and C2A are the acetyl group.
- `extract/statin-seat.csv`: the statin of chain A of 1HWK (residue 117) and all atoms of eight residues that it touches. Four of them belong to chain A and four to chain B, because the pocket lies where two chains meet. The atoms O1A, O1B, O3, O5 and C1 to C7 copy the half finished stage of the reaction.

## Uncertainty

- The resolution is 2.04 angstrom for 5F19 and 2.22 angstrom for 1HWK. A place in a quiet part of the molecule is then known to one or two tenths of an angstrom. No hydrogen atom is seen, so a hydrogen bond is a guess from the distance of two heavy atoms.
- The lengths of bonds in such a file are pulled towards the usual values while the model is made. They are no measurement of a bond.
- The enzyme of 5F19 carries a cobalt atom in its haem in place of iron. The crystal of 1HWK holds only the part of the enzyme that does the reaction.
- A crystal holds each molecule in one shape. In water it moves.
