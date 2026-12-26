# Citation

The repressor of the milk sugar genes on its place on DNA: the places of its amino acids and of the units of the DNA, in ångström. Chapter 10 draws and measures with them.

Entry 1EFA of the Protein Data Bank, <https://www.rcsb.org/structure/1EFA>, 2.6 Å, read on 2026-12-27. The book reference is `pdb1efa`. The paper is C. E. Bell and M. Lewis, *Nature Structural Biology* 2000, 7, 209 to 214 (`bell2000`, abstract read).

## Files

- `extract/places.csv`: one row for each place. The columns are the chain, the number of the unit in the file, the atom, and x, y and z in ångström. Chains A and B are the two halves of the protein, with the atom Cα of each amino acid. Chains D and E are the two strands of DNA, with the atoms P and C1′ of each unit. The two rows with the atom `sugar` are the middles of the two small molecules in the protein.
- `fetch.py` checks the table. With a folder it gets the file again and makes the table a second time.

## What we did with the numbers

- The places are turned and shifted and not changed in another way. The x axis is the axis of the DNA, y points from the DNA to the protein, and zero is the middle of the DNA.
- Unit n of strand D stands in a pair with unit 23 − n of strand E.
- The file has a third chain of protein, C. We left it out.

## What it does not say

- This protein is a shortened one with two chains. In a cell four chains hold together, and such a protein can hold two places.
- The DNA in the crystal is a symmetric text that was made for the purpose. The place in the cell has two halves that are a little different.
- The small molecule in the crystal is not the sugar that opens the switch. It is a relative that makes the protein hold *tighter*. It sits in the same pocket.
- The first amino acid and the last ones of each chain were not seen.

## Uncertainty

The resolution is 2.6 Å. The place of a single atom is good to some tenths of an ångström, and at the ends less. So distances of tens of ångström from this table are good to the ångström.
