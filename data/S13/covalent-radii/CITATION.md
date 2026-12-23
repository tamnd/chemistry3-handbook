# Citation

Beatriz Cordero, Verónica Gómez, Ana E. Platero-Prats, Marc Revés, Jorge Echeverría, Eduard Cremades, Flavia Barragán and Santiago Alvarez, "Covalent radii revisited", *Dalton Transactions* 2008, 2832, <https://doi.org/10.1039/B801115J>. The reference of the book is `cordero2008` in `refs/`.

We read the abstract of the paper and not its table. The numbers come from two public pages that name this paper as their source:

- the element pages of PubChem, for example <https://pubchem.ncbi.nlm.nih.gov/element/11>, section "Atomic Radius", line "Covalent Atomic Radius" (first reading, `extract/radii.csv`);
- the table of the page "Covalent radius" of Wikipedia, <https://en.wikipedia.org/wiki/Covalent_radius> (second reading, `typed-again/radii.csv`).

Both pages were read on 2026-12-23.

## What was measured

Distances between the nuclei of two joined atoms, in very many crystals. A radius is the part of the distance that belongs to one of the two atoms, so that the radii of both add up to the length of a single bond.

## Files

| File | What it holds |
| --- | --- |
| `extract/radii.csv` | Z, symbol, radius in pm, the standard deviation of the paper in pm, and which value was taken when the paper has more than one: `sp3` for carbon, `low spin` for manganese, iron and cobalt |
| `typed-again/radii.csv` | The same table from the second page |

The set has the elements 1 to 38, 49 to 56 and 85 to 88. The others were left out by us, because the volume does not use them.

## Two readings

A program took both tables out of the pages, and all numbers are the same. Both pages copy one paper, so this check finds a slip of a copy, but no fault of the paper.

## Uncertainty

- The deviation says how far the values from different crystals lie apart. It is 1 to 4 pm for most non-metals and up to 12 pm for potassium. The radius of an atom is not a fixed number, because an atom has no edge.
- `nan` as a deviation: helium, neon, astatine, radon and francium have a value and no deviation. There are few or no bonds to measure, and these values are estimates.
- Argon has 106 pm with a deviation of 10 pm, and krypton and xenon have few bonds as well. So the end of a row is less sure than its middle.
