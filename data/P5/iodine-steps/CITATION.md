# Citation

- A. Saiz-Lopez, R. W. Saunders, D. M. Joseph, S. H. Ashworth, J. M. C. Plane, *Absolute absorption cross-section and photolysis rate of I2*, Atmospheric Chemistry and Physics 4, 2004, 1443 to 1450, https://doi.org/10.5194/acp-4-1443-2004. The book reference is `saizlopez2004`.
- The numbers come from the copy in *The MPI-Mainz UV/VIS Spectral Atlas of Gaseous Molecules* by H. Keller-Rudek, G. K. Moortgat, R. Sander and R. Sörensen, state of 24 June 2013, https://doi.org/10.5281/zenodo.6951. The book reference is `kellerrudek2013`.
- The constants that number the bands are from the WebBook of NIST, `huberherzberg2026`.

All were read on 2026-12-25.

## Files

- `extract/spectrum.csv`: wavelength in nm and cross section in cm² for one molecule, from 400 to 700 nm, as in the file of the atlas. The gas was iodine vapour at 295 K in 760 Torr of air, seen with a resolution of 4 cm⁻¹.
- `extract/bands.csv`: 33 bands from the lowest state (upper number 18 to 50) and 11 bands from the state $v$ = 1 (upper number 18 to 28), each with the wavelength and the height of its maximum, and with the origin computed from the constants.

- `extract/computed-curves.csv`, `extract/computed-clouds.csv`, `extract/computed-weights.csv`: the two valleys, five clouds of the bond, and the weights of the bands from the eight lowest states. They are not measured. The program `figs/P5/_p5_iodine_compute.py` makes them from the constants of `huberherzberg2026`.

## How the bands were taken

A program looks for each maximum in the spectrum and gives it the number whose computed origin is next to it. In the mean a maximum stands 3.4 cm⁻¹ below its origin, and all of them are between 7 below and 1 above. The smallest distance of two origins is 31 cm⁻¹, so no band can get a wrong number in this way.

## Uncertainty

- The paper gives 0.50 × 10⁻¹⁸ cm² for the largest cross section, 4.24 × 10⁻¹⁸ cm². That is 12 percent.
- The table has steps of 0.1 nm. At 540 nm this is 3.4 cm⁻¹, so one difference of two neighbours has an error of a few cm⁻¹.
- The file does not say if the wavelengths are those in air or in a vacuum. In air all wavenumbers get smaller by about 5 cm⁻¹. The steps do not change, and the energy of the bond changes by 0.06 kJ/mol.
- The computed weights take the strength of the jump as the same for all distances of the nuclei. Between 505 and 575 nm the spectrum made from them differs from the measured one by 9 percent (standard deviation). Below 490 nm it is too small, because other upper states take light there.
