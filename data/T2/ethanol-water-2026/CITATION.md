# Citation

Pedro Susial Badajoz, Isabel Garcia Montesdeoca and Dunia E. Santiago, *A Novel Equipment for VLE Studies: Ethanol and Water System at Moderate Pressures and Data Verification with a Direct Point-to-Point Test*, ACS Omega 2026, 11 (32), 48295. DOI 10.1021/acsomega.6c04827. Read on 26 December 2026 in the copy of PubMed Central. <https://pmc.ncbi.nlm.nih.gov/articles/PMC13491997/>

The book reference is `susialbadajoz2026` in `refs/susialbadajoz2026.yaml`.

## What the numbers are

`extract/at-101-kpa.csv` has the 43 points at 101 kPa. `T_K` is the boiling temperature in kelvin, `x1` is the mole fraction of ethanol in the liquid, and `y1` the mole fraction of ethanol in the vapour.

## Uncertainty

The authors give the expanded uncertainties with a coverage factor of 2: 1 kPa for the pressure, 0.2 K for the temperature, and 0.003 for each of the two mole fractions. They place the azeotrope at 0.899 and 351.3 K.

At the upper end the difference of `x1` and `y1` is as small as these 0.003. So one row alone does not say on which side of the diagonal a point near 0.90 lies. The whole run of points does.
