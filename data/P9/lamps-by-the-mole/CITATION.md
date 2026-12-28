# Citation

Invented for this book. Nothing in this folder is measured, no lamp was bought, and there is no source to fetch. `fetch.py` holds the six lamps and computes the rest.

## What the numbers are

Six lamps with a power from the socket, a share that comes out as light, and a main wavelength. They are the lamps of no shop and no guide for buying one. The Avogadro constant, the Planck constant and the speed of light are the exact numbers of the SI, as in the CODATA set of 2022, <https://physics.nist.gov/cuu/Constants/>.

| File | What it holds |
| --- | --- |
| `extract/lamps.csv` | the six lamps |
| `extract/worked.csv` | power of the light, energy of a mole of photons, photons in each second, and hours for one mole, computed from the lamps |

## Uncertainty

The program acts as if all light of a lamp had its main wavelength. A real lamp has a band of colours. Then one adds up over the band, and the photons in each second change by some percent.
