# Citation

Nguyen Nguyen Duc, *Spectral calibrated spectra by SpectrumMate*, Zenodo, 10 January 2025, version 1, doi:[10.5281/zenodo.14625451](https://doi.org/10.5281/zenodo.14625451), the file `MercuryLampGrating1200Slit25.dat`. Read on 25 December 2026.

The instrument is described in H. Phan-Thanh, N. Nguyen-Duc, T. Le-Quang, T. C. Hinse and Q. Nguyen-Luong, *SPECTRUMMATE: A Low-cost Spectrometer for Small Telescopes*, arXiv 2511.14094, 18 November 2025, <https://arxiv.org/abs/2511.14094>.

The book references are `nguyenlamp2025` and `phanthanh2025` in `refs/`.

## What it is

The spectrum of a fluorescent lamp, taken in Hanoi with a grating of 1,200 lines in a millimetre and a slit of 25 micrometres. The gas of the lamp has mercury in it, and its white coat gives a broad band under the lines.

## Files

| File | What it holds |
| --- | --- |
| `raw/MercuryLampGrating1200Slit25.dat` | the file of the record, unchanged: 11,441 rows with a wavelength in ångströms (ten of them are 1 nm) and a brightness without a unit, from 409.6 to 646.7 nm |
| `extract/read-lines.csv` | our own reading of four lines: the top, the two places at half height, the middle between them and the width, in nm |

The two rules for reading are in `fetch.py`. The *top* is the highest of the means over eleven neighbours. The *middle* lies halfway between the two places where the curve crosses half of its height. The height is counted from the lowest value within 1.5 nm of the line.

## Uncertainty

- The record gives no uncertainty for the wavelengths or for the brightness.
- One step of the file is 0.019 to 0.026 nm.
- The authors made the wavelengths by hand, by comparing the lines of the sun with an atlas. They say that the wavelengths are those in air.
- The file was put together from several pictures of about 37 nm each. The authors say that a small step near 475 nm comes from this.
- The two rules differ by up to 0.22 nm for the green line, because this line is not the same on its two sides.
- The authors found a spectral resolution of 0.22 nm in one single picture. The two yellow lines of this file are twice as wide at half height. We do not know why.
