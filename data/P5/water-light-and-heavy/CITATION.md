# Citation

T. Shimanouchi, *Tables of Molecular Vibrational Frequencies*, as printed in the NIST Chemistry WebBook, Standard Reference Database 69, the pages of water, <https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=800>, of heavy water, <https://webbook.nist.gov/cgi/cbook.cgi?ID=C7789200&Mask=800>, and of half heavy water, <https://webbook.nist.gov/cgi/cbook.cgi?ID=C14940637&Mask=800>. The book reference is `nistwatervib2026`. The masses are from *Atomic Weights and Isotopic Compositions* of the same institute, with the book reference `nistisotopes2015`.

## What the numbers are

The middles of the bands of three kinds of water in the gas, in cm⁻¹. The WebBook prints whole numbers in its first column and the measured infrared bands with two decimals beside them. We took the numbers with two decimals.

## Files

| File | What it holds |
| --- | --- |
| `extract/lines.csv` | The kind of water, the number and the name of the dance in Chapter 6, and the wavenumber |
| `extract/masses.csv` | The masses of three atoms in u |

The names of the dances are ours. The WebBook calls them symmetric stretch, bend and antisymmetric stretch, and for half heavy water OD stretch, bend and OH stretch.

The checksums of the three pages in `SHA256SUMS` are those of our own copies.

## Uncertainty

- The WebBook gives a mark for the first column only. We found no uncertainty for the numbers with two decimals.
- `fetch.py --check` computes three springs from the lines of water and foretells the other six lines, and then the same from heavy water. The largest mistake is 1.4 percent. It comes from the model with springs that never get tired, and not from the measured numbers.
