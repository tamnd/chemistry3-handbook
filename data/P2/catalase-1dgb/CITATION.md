# Citation

Protein Data Bank entry [1DGB](https://www.rcsb.org/structure/1DGB), human erythrocyte catalase. C. D. Putnam, A. S. Arvai, Y. Bourne and J. A. Tainer, "Active and inhibited human catalase structures: ligand and NADPH binding and catalytic mechanism", *Journal of Molecular Biology* **296**, 295-309 (2000). doi:[10.1006/jmbi.1999.3458](https://doi.org/10.1006/jmbi.1999.3458).

The book reference is `putnam2000` in `refs/putnam2000.yaml`. We read the entry and the abstract of the paper.

## What was measured

X-rays went through a crystal of the enzyme from human red blood cells, and the places of the atoms were computed from the spots. The molecule has four equal chains, and each chain holds one heme with an iron atom.

## Files

Both files are lines of the entry, taken by `fetch.py`. The columns are the name and the number of the link, the name of the atom, the element, and x, y, z in angstrom (0.1 nm).

- `extract/chain.csv`: the alpha carbon atom of each link of chain A.
- `extract/pocket.csv`: all atoms of the heme of chain A and of the links Tyr 358, His 75 and Asn 148.

## Uncertainty

- The resolution is 2.20 angstrom. At this resolution a place is known to a few tenths of an angstrom, and no hydrogen atom is seen.
- The places are a mean over many molecules and over the time of the measurement. A protein moves.
- The entry has the links 4 to 501 of the chain. The two ends gave no clear picture.
