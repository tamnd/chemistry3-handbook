# Citation

*JPL Molecular Spectroscopy Catalog*, Jet Propulsion Laboratory, <https://spec.jpl.nasa.gov/>. The file of species 28001, carbon monoxide, version 4 of August 1997, contributed by H. S. P. Müller. Its lines rest on the measurements of G. Winnewisser, S. P. Belov, Th. Klaus and R. Schieder, *Journal of Molecular Spectroscopy* 184 (1997), as the information page of the catalog says. The book reference is `jplco2026`.

## What the numbers are

The frequencies of the light that a CO molecule in its lowest vibration takes in when it goes from the turn J to the turn J + 1, for J = 0 to 7. The molecule is the common one, carbon-12 with oxygen-16.

## Files

| File | What it holds |
| --- | --- |
| `extract/co-lines.csv` | The number J of the lower and of the upper state, the frequency in megahertz, and its uncertainty in megahertz |

We changed nothing in the numbers. The file of the catalog has 83 more lines and a strength for each line, which we left out.

## Uncertainty

- The catalog gives 0.0005 MHz for the first six lines and 0.0050 MHz for the other two.
- `fetch.py --check` divides each frequency by J + 1 and lays a straight line through the eight values against the square of J + 1. No value lies more than 0.002 MHz off this line.
- The length that follows from these lines is an average over the lowest vibration. It is about 0.3 pm longer than the length at the lowest point of the energy curve.
