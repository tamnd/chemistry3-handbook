# Citation

*JPL Molecular Spectroscopy Catalog*, Jet Propulsion Laboratory, <https://spec.jpl.nasa.gov/>. The file `c028001.cat` and the information page `doc/d028001.pdf` of species 28001, carbon monoxide, version 4 of August 1997, contributed by H. S. P. Müller. The page names the measurements of G. Winnewisser, S. P. Belov, Th. Klaus and R. Schieder, *Journal of Molecular Spectroscopy* 184 (1997), and for the light the paper of D. Goorvitch, *Astrophysical Journal Supplement* 95, 535 (1994). We did not open these two papers. The book reference is `jplco2026`.

The meaning of the columns is in H. M. Pickett, E. A. Cohen, B. J. Drouin and J. C. Pearson, *Submillimeter, Millimeter, and Microwave Spectral Line Catalog* (2003), `doc/catintro.pdf` on the same server. The book reference is `pickett2003`.

## What the numbers are

The strengths are *computed*, for 300 K, from the energies of the levels and from the pull of light on the molecule. Nobody measured them at this temperature for the catalog. The same holds for the sums over states.

## Files

| File | What it holds |
| --- | --- |
| `extract/lines.csv` | The number J of the lower and of the upper state, the frequency in megahertz, the logarithm (base 10) of the strength at 300 K, and the energy of the lower state in wave numbers |
| `extract/sums.csv` | The sum over the turning states of CO at seven temperatures, from the information page |

We changed nothing in the numbers. The file of the catalog has 79 more lines. The strengths have the unit nm² MHz. The unit does not matter here, because only the change from line to line is used.

## Uncertainty

- The logarithms have four digits after the point, so a strength is rounded by up to 0.012 percent.
- The information page says that the strengths have corrections for a molecule that turns fast and gets longer. `fetch.py --check` finds what they do: from the first to the twelfth line the light grips the molecule less, by 2.9 percent in the strength. A reader who leaves this out reads 293.6 K from the lines, and not 300 K.
- The seven sums agree with the levels of the file to 0.013 percent, which is the last printed digit.
