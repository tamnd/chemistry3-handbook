# Citation

K. P. Huber and G. Herzberg (data prepared by J. W. Gallagher and R. D. Johnson III), "Constants of Diatomic Molecules", in *NIST Chemistry WebBook*, NIST Standard Reference Database Number 69, P. J. Linstrom and W. G. Mallard (editors), National Institute of Standards and Technology. Address: <https://webbook.nist.gov/chemistry/>, doi: 10.18434/T4D303.

The book references are `huberherzberg2026` and `linstrom2026` in `refs/`.

## What the numbers are

One electron leaves a molecule of nitrogen or oxygen. The seven lines say how much energy this takes, and how long the bond is in the ion that is left.

## Files

| File | What it holds |
| --- | --- |
| `extract/states.csv` | Nine states as the pages give them: the height over the lowest state, the vibration and its first correction in 1/cm, and the length of the bond in pm |
| `extract/lines.csv` | The seven lines *a* to *g* of the lab: the molecule, the state of the ion, the energy in eV, the length in pm |

`fetch.py` reads `states.csv` from four pages, so nobody typed it. It computes the energies in `lines.csv` from the states and from the two ionization energies, 15.581 eV for nitrogen and 12.0697 eV for oxygen. These two were typed from the pages "Gas phase ion energetics data" of the same collection. The marks behind the numbers, which name notes of the page, are left out.

The lab has two more numbers, for methane. They are not in this folder: 13.6 eV is the vertical value in the WebBook, and 22.9 eV is from `grell2020`.

## Uncertainty

- The WebBook gives ±0.008 eV for the ionization energy of nitrogen and ±0.0002 eV for that of oxygen. The states of the ions have no errors on the page.
- The energy is the one between the lowest vibrations. In a spectrum the tallest peak of a band can lie higher, by some tenths of an electronvolt or more.
- The lengths are those at the bottom of the energy curve.
- `fetch.py --check` compares differences of the energies with four measured lines of light. They agree within 0.01 eV.
