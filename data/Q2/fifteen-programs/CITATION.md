# Citation

- K. Lejaeghere and others, DeltaCodesDFT, the file `history.tar.gz`, <https://github.com/molmod/DeltaCodesDFT>, commit f9b6693763dea92d43ee48f172c02bc506876f06 of 28 April 2020, taken on 28 December 2026. Its README asks everybody who uses it to cite the next article.
- K. Lejaeghere, V. Van Speybroeck, G. Van Oost and S. Cottenier, "Error estimates for solid-state density-functional theory predictions: an overview by means of the ground-state elemental crystals", *Critical Reviews in Solid State and Materials Sciences* 2014, 39, 1, <https://doi.org/10.1080/10408436.2013.772503>, read as the free copy <https://arxiv.org/abs/1204.2733>.
- K. Lejaeghere and others, "Reproducibility in density functional theory calculations of solids", *Science* 2016, 351, aad3000, <https://doi.org/10.1126/science.aad3000>. We have read the abstract only.

## What it holds

Fifteen programs computed the energy curves of up to 71 crystals of one element with the same functional, PBE. The source gives each curve by three numbers: the volume for each atom at the lowest place, the stiffness there, and how the stiffness changes with the pressure.

- `extract/entries.csv`: all 57 entries, that is, a program with a version and a set of potentials or functions, and how far each one is from the first entry of WIEN2k.
- `extract/pairs.csv`: how far the first entries of two programs are apart, for all 105 pairs.
- `extract/measured.csv`: how far the first entry of each program is from the measured crystals.
- `extract/curves.csv`: the three numbers of six crystals for each program and for the measurement.

"How far apart" is the root of the mean square of the gap between two curves, from 6 percent below to 6 percent above the mean of the two volumes, with both curves at zero at their lowest place. It is a mean over all crystals that both entries have. With the volume of WIEN2k as the centre, as in the article of 2014, `fetch.py --take` gives its two printed values again, 1.9 and 3.3 meV for each atom.

## Uncertainty

- The programs did not all send the same number of crystals. DACAPO has 51 and BigDFT 57.
- The first entry of a file is the newest one in the repository. It need not be the one that the article of 2016 used, and our means need not be equal to the ones printed there.
- The measured curves have the shake of the atoms and the warmth taken off by the authors of 2014. The source gives no uncertainty for them.
