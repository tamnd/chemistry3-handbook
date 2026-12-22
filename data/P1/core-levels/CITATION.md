# Citation

Gwyn P. Williams, "Electron Binding Energies", *X-Ray Data Booklet*, Section 1.1, Table 1-1, Center for X-ray Optics and Advanced Light Source, Lawrence Berkeley National Laboratory. Address: <https://xdb.lbl.gov/Section1/Sec_1-1.html>.

The book reference is `williams2000` in `refs/williams2000.yaml`. The booklet names its own sources: J. A. Bearden and A. F. Burr, *Reviews of Modern Physics* **39**, 125 (1967); M. Cardona and L. Ley (editors), *Photoemission in Solids I* (Springer, 1978); and J. C. Fuggle and N. Mårtensson, *Journal of Electron Spectroscopy and Related Phenomena* **21**, 275 (1980). We did not read these three.

## What the numbers are

The energy that frees an electron from an inner level, for the elements 1 to 20 in the form in which they occur: a metal, a crystal or a gas.

## Files

`extract/core-levels.csv` has the rows of Table 1-1 up to calcium. `fetch.py` reads it from the page, so nobody typed it. The marks behind the numbers, which name one of the three papers, are left out.

| Column | What it holds |
| --- | --- |
| `Z`, `symbol` | The number and the symbol of the element |
| `1s_eV`, `2s_eV`, `3s_eV` | The depth of the level, in eV |
| `2p1_eV`, `2p3_eV`, `3p1_eV`, `3p3_eV` | A p level is two peaks close together, p 1/2 and p 3/2 |

`nan` is an empty cell of the table: there is no such electron, or it belongs to the whole solid and has no sharp level.

## Uncertainty

- The table gives no errors. Its last digits differ from element to element, from 1 eV to 0.01 eV.
- The zero is not the same for all. For the noble gases and the molecules H2, N2, O2, F2 and Cl2 it is the free electron. For a metal it is the energy up to which the electrons of the metal fill, and for a semiconductor the top of the band of its bonds. So the depth of a level in a solid is smaller than in a single atom. For the 1s electrons of lithium it is 54.7 eV here and 64.4 eV for a free atom.
- `fetch.py --check` compares the last level of neon and of argon with the ionization energy from spectra. They agree within 0.1 eV. The root of the energy from 2p to 1s grows by nearly the same step for each proton, as Moseley's law asks.
