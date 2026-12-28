# Citation

- FPbase, the open data base of fluorescent proteins, https://www.fpbase.org, read on 2026-12-28. The curves come from its page for spectra, https://www.fpbase.org/spectra/. The book reference is `fpbasespectra2026`.
- The names of the proteins are EGFP, mTurquoise2 and mVenus. Their yields, lifetimes and absorption coefficients are in the folder `glowing-proteins`.

## Files

`extract/curves.csv` has two curves for each protein in steps of 1 nm. The side `in` is the *excitation spectrum*: how strong the glow is when light of this wavelength goes in. The side `out` is the spectrum of the glow. The highest point of each curve is 1.

## Uncertainty

- The site gives no uncertainty for the curves, and it does not say who measured them or with which instrument.
- The site offers a curve named absorption for mTurquoise2, and its numbers are the same as those of the excitation. So this folder has excitation spectra only. For a protein whose glow does not depend on the way up, the two have the same shape. Nobody has checked this here.
- The tops of the curves are not at the wavelengths that the site names in its table. EGFP has 489 and 511 nm in the curve and 488 and 507 nm in the table. For mTurquoise2 this is 435 and 475 against 434 and 474, and for mVenus 515 and 529 against 515 and 527. The top of a glow is flat, so a few nanometres are easily lost.
- The curves of the glow are given as heights for each nanometre. The site does not say if a height counts photons or energy. The chapter takes them as photons. For the rates of Section 4 the other choice changes the result by about one percent.
- The numbers are rounded to four places after the point.
