# Citation

H. W. Sullivan, M. Cervenka, B. L. Shanks and M. P. Hoepfner, "Physics-Informed Gaussian Process Inference of Liquid Structure from Scattering Data", *Journal of Physical Chemistry B* 129, 11802 to 11815, 2025, doi [10.1021/acs.jpcb.5c05024](https://doi.org/10.1021/acs.jpcb.5c05024). The numbers are the file `Results/Sullivan_PhysGP_Ar_results.txt` of the repository <https://github.com/hoepfnergroup/LiquidStructureGP-Sullivan>, state `3a5df64` of 14 July 2025. The book reference is `sullivan2025` in `refs/`. We read the parts of the paper on argon, in the free copy at osti.gov.

The measurement is older. J. L. Yarnell, M. J. Katz, R. G. Wenzel and S. H. Koenig sent neutrons through liquid argon at 85 K and published in 1973, doi 10.1103/PhysRevA.7.2130. Sullivan and others took the structure factor from that paper, put back the noise that had been taken out, and computed the pair distribution function again by their own method, with an error for each distance.

## Files

| File | What it holds |
| --- | --- |
| `extract/g.csv` | `r_nm`, `g`, `two_standard_deviations`: the pair distribution function up to 2.5 nm |
| `extract/s.csv` | `Q_per_nm`, `S`, `two_standard_deviations`: the structure factor up to 125 per nm |

We changed the ångström to the nanometre, added one to the numbers of the structure factor (the source has S - 1), and rounded to five decimals. The numbers of the old paper itself are not here.

## Uncertainty

- Two standard deviations stand beside each number. At the first peak, 3.13 at 0.364 nm, they are 0.04. They are errors of the method, for an assumed noise of the readings.
- Our own sum over `s.csv` misses `g.csv` by up to 0.17, on the steep side of the first peak. The number of neighbours up to the first valley at 0.519 nm is 12.1.
- The density is 21.25 atoms in 1 nm³, as the paper gives it. The WebBook of NIST has 21.25 as well.
