# Citation

C. J. Benmore, L. C. Gallington and E. Soignard, *Intermediate range order in supercooled water*, data set, figshare, version 1, 4 March 2019, doi [10.6084/m9.figshare.7798250](https://doi.org/10.6084/m9.figshare.7798250). It belongs to the paper of the same title and authors in *Molecular Physics* 117 (18), 2470 to 2476, 2019, doi 10.1080/00268976.2019.1567853. The book reference is `benmorewater2019` in `refs/`. We read the data files and the abstract, and not the paper.

These are measured values. The authors sent X-rays of the Advanced Photon Source through water and supercooled water, and made the curve of the distances from the curve of the angles.

## Files

| File | What it holds |
| --- | --- |
| `extract/g-oo.csv` | `r_nm` and one column for each temperature, from `244.2K` to `292.8K`: the pair distribution function of the oxygen atoms, from 0.2 to 1.2 nm in steps of 0.002 nm |
| `extract/s-oo.csv` | `Q_per_nm` and the same columns: the structure factor of the oxygen atoms, from 4.25 to 202.5 per nm in steps of 0.25 per nm |
| `extract/density.csv` | `T_K` and `molecules_per_nm3`: the number of molecules in one volume that the authors used |

We changed the ångström to the nanometre, put the temperatures in order, rounded to four decimals, and left out the distances under 0.2 nm and over 1.2 nm. Under 0.24 nm the curve of the source swings below and above zero. No two oxygen atoms are so close; the swing comes from the limited range of angles.

## Uncertainty

- The files give no error for a single number.
- Our program counts the neighbours up to 0.33 nm and gets 4.3 to 4.4 at all 14 temperatures. The number depends on where one stops: up to the first valley it is 5.1 at 292.8 K and 4.4 to 4.5 in the coldest water.
- Our own way from `s-oo.csv` to the first peak ends the sum softly. The peak comes out at the same distance and is up to a quarter lower. So the place of the peak is safe, and its height depends on the treatment.
- The oxygen atoms are not measured directly. X-rays see all electrons, also those near the hydrogen atoms, and the authors took that part away.
