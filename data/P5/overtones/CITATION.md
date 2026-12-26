# Citation

ExoMol, University College London: *The Li2015 dataset for 12C-16O*, <https://www.exomol.com/data/molecules/CO/12C-16O/Li2015/>, and *The HITRAN-HCl dataset for 1H-35Cl*, <https://www.exomol.com/data/molecules/HCl/1H-35Cl/HITRAN-HCl/>. The book references are `exomolco` and `exomolhcl`. The site names the paper behind each list: for carbon monoxide G. Li and others, *Astrophysical Journal Supplement Series* **216**, 15 (2015), doi:10.1088/0067-0049/216/1/15, and for hydrogen chloride I. E. Gordon and others, *Journal of Quantitative Spectroscopy and Radiative Transfer* **203**, 3 (2017), doi:10.1016/j.jqsrt.2017.06.038. We read the lists and not the two papers.

## What the numbers are

For each step of the shaking, from the lowest state up: the place of the band and its area for one molecule at 298 K. The area is the sum over all lines that start in the lowest shaking state.

## Files

| File | What it holds |
| --- | --- |
| `extract/overtones.csv` | The molecule, the kind of the push of light (`dipole` or `quadrupole`), the number of steps, the energy of the state without turning in 1/cm above the lowest one, and the area in cm for one molecule |

## Uncertainty

- The areas are not measured band by band. They are sums over lists of lines, and the site gives no error for a single band.
- `fetch.py DIR` loads the lists again and makes the sums again. All areas come back within half a percent.
- The list of hydrogen chloride has only a few lines for five steps, and so our table stops at four.
- Chapter 4 prints the dipoles of the first four shaking states of both gases. They are not in the table. They come from the same two lists: for each state we took the line from one step of turning to none inside that state, with its rate $A$ and its place $\tilde\nu$, and solved $A = 3.136 \times 10^{-7}\, \tilde\nu^3 \mu^2 / 3$ for the dipole $\mu$ in debye. The rate is in 1/s and the place in 1/cm.
- We did not look up which lines of the lists were measured and which were calculated. The weakest bands may come from a calculation only.
