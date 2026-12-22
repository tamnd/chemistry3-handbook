# Citation

S. S. Batsanov, "Energy Electronegativity and Chemical Bonding", *Molecules* **27**, 8215 (2022). doi:[10.3390/molecules27238215](https://doi.org/10.3390/molecules27238215). Table 1. The book reference is `batsanov2022`.

C. Tantardini and A. R. Oganov, "Thermochemical electronegativities of the elements", *Nature Communications* **12**, 2087 (2021). doi:[10.1038/s41467-021-22429-0](https://doi.org/10.1038/s41467-021-22429-0). Figure 1. The book reference is `tantardini2021`.

W. H. Strehlow and E. L. Cook, "Compilation of Energy Band Gaps in Elemental and Binary Compound Semiconductors and Insulators", *Journal of Physical and Chemical Reference Data* **2**, 163 (1973). doi:[10.1063/1.3253115](https://doi.org/10.1063/1.3253115). Read at <https://srd.nist.gov/jpcrdreprint/1.3253115.pdf>. The book reference is `strehlow1973`.

## What the numbers are

Two scales of electronegativity for 24 elements, and 30 substances made from them. For 17 of the substances there is a band gap: the smallest energy that sets an electron of the solid free to move.

## Files

| File | What it holds |
| --- | --- |
| `extract/elements.csv` | The element, its value on the scale of Batsanov, and its value on the scale of Tantardini and Oganov. Where the table of Batsanov has two values, the metals have the one of their lower charge and the other elements the one with all outer electrons |
| `extract/substances.csv` | The substance, its two elements with the lower value first, the kind of bond that chemists give it, the band gap in eV, the temperature in kelvin, and the number of the entry in the compilation |

A substance with no gap in the table is a metal, or the compilation has no value for it. CsAu has a gap, but only its abstract was open to us (`jansen2005`), and it gives no number. White phosphorus is missing in the compilation; it has the red and the black form.

## Uncertainty

- The compilation says that the uncertainty of a gap is often more than 5 percent and seldom less than 1 percent. Two measurements of one solid can differ by much more: for aluminium oxide the entries go from 7.0 to 9.9 eV, for lithium fluoride from 11.7 to 13.6 eV.
- We took the first entry that the authors mark as most reliable. It is from 1973 or before, and later work has other values for some solids.
- The gap of boron nitride is calculated and not measured. The one of caesium fluoride was measured at 80 K, the others at 291 to 300 K.
- The two scales of electronegativity have no stated uncertainty. They come from different ideas, so their numbers must not be mixed.
- The kind of bond is a name that chemists give, and not a measurement. Two substances have the kind "doubt" because they stand among the metals on the map and are none.
