# Citation

- K. P. Huber and G. Herzberg (data prepared by J. W. Gallagher and R. D. Johnson III), "Constants of Diatomic Molecules", in *NIST Chemistry WebBook*, NIST Standard Reference Database Number 69, P. J. Linstrom and W. G. Mallard (editors), National Institute of Standards and Technology. Address: <https://webbook.nist.gov/chemistry/>, doi: 10.18434/T4D303. For N2, N2+, H2, H2+, CO and HCl.
- P. H. Krupenie, *The Band Spectrum of Carbon Monoxide*, NSRDS-NBS 5, National Bureau of Standards, 1966, Table 1, page 38a. For CO+. doi: 10.6028/NBS.NSRDS.5.
- S. Engin and others, *Structural Dynamics* **6**, 054101 (2019), Table II, doi: 10.1063/1.5106431, and R. Botter and H. M. Rosenstock, *Journal of Research of the National Bureau of Standards* **73A**, 313 (1969), doi: 10.6028/jres.073A.027. For the first band of water.

The book references are `huberherzberg2026`, `linstrom2026`, `krupenie1966`, `engin2019` and `botter1969` in `refs/`.

## What the numbers are

Light knocks one electron out of a small molecule, and an ion is left. The files say how long the bond of this ion is, how stiff it is, and where the lines of its bands stand.

## Files

| File | What it holds |
| --- | --- |
| `extract/states.csv` | Eleven states: the height over the lowest state, the vibration and its first correction in 1/cm, and the length of the bond in pm |
| `extract/lines.csv` | The first four lines of the three bands of N2+ and of CO+, in eV, computed from the states |
| `extract/typed-states.csv` | The three states of CO+ as they were typed from the picture of the page |
| `extract/water-shares.csv` | Five lines of the first band of water: the steps of the stretching and of the bending, the place after the first line in meV, and the share of the band |

`fetch.py` reads the states from six pages of the WebBook, so nobody typed them. The WebBook has no table for CO+. Its three rows, and the five lines of water, were typed two times by the same AI agent. The lines are computed from the states and from two ionization energies, 15.581 eV for nitrogen and 14.0142 eV for carbon monoxide, which are on the pages "Gas phase ion energetics data" of the WebBook.

The table for CO+ is from 1966. Later work changed the last digits. No line of `lines.csv` moves by more than 0.01 eV through this.

## Uncertainty

- The WebBook gives ±0.008 eV for the ionization energy of nitrogen and ±0.0003 eV for that of carbon monoxide. The states of the ions have no errors on the page.
- The state A of N2+ and that of CO+ are each two states close together, about 0.01 eV apart. The table has their middle.
- The shares of water have the errors of the paper, 0.002 to 0.005. Lines with less than one part in a hundred were left out.
- `fetch.py --check` compares three computed places with measured light: the violet band of N2+ at 391.4 nm, and the ends of two rows of lines of CO at 133,432 and 158,664 per centimetre. They agree within 0.01 eV.

## Who has read the numbers

A program and an AI agent. No person has compared the numbers with the pages yet.
