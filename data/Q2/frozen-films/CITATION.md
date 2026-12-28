# Citation

The curves were measured in the Cosmic Ice Laboratory of NASA's Goddard Space Flight Center and stand as workbooks on its page <https://science.gsfc.nasa.gov/691/cosmicice/spectra.html> and <https://science.gsfc.nasa.gov/691/cosmicice/constants.html>, taken on 28 December 2026. The page asks for the words "Hudson et al." and for its address.

- ethanol, propene and acetic acid: R. L. Hudson and P. A. Gerakines, "Molecular identifications in experiments with astronomical ice analogues: new data, old strategies, and the N2 + acetone system", Monthly Notices of the Royal Astronomical Society 485, 861 to 871 (2019), <https://doi.org/10.1093/mnras/stz254>. The workbook of this article has eight compounds.
- methanol: the same workbook; it names R. Luna, G. Molpeceres, J. Ortigoso, M. A. Satorre, M. Domingo and B. Maté, "Densities, infrared band strengths, and optical constants of solid methanol", Astronomy & Astrophysics 617, A116 (2018), <https://doi.org/10.1051/0004-6361/201833463> as the origin of the curve.
- acetone: R. L. Hudson, P. A. Gerakines and R. F. Ferrante, Spectrochimica Acta A 193, 33 to 39 (2018), <https://doi.org/10.1016/j.saa.2017.11.055>.
- dimethyl ether: R. L. Hudson, Y. Y. Yarnall and F. M. Coleman, Spectrochimica Acta A 233, 118217 (2020), <https://doi.org/10.1016/j.saa.2020.118217>.

We read the workbooks and the page. We did not open the papers.

## Files

`extract/films.csv` has one row for each fourth whole wavenumber from 3500 to 600 per centimetre, and one column for each compound. A number is the absorbance (base ten) of one micrometre of the film. It is the mean over the points of the workbook that lie within 2 per centimetre of the wavenumber of the row.

| Column | Film | What the workbook holds |
| --- | --- | --- |
| `ethanol` | 1.6 micrometres at 9 K | the measured absorbance |
| `dimethyl-ether` | glassy, 10 K | the optical constant k, computed from measured films |
| `acetone` | glassy, 10 K | the optical constant k, computed from measured films |
| `methanol` | 0.8 micrometres at 10 K | the measured absorbance |
| `propene` | 1.5 micrometres at 9 K | the measured absorbance |
| `acetic-acid` | 2.1 micrometres at 13 K | the measured absorbance |

A measured absorbance is divided by the thickness. From a constant k at the wavenumber v (per centimetre) the absorbance of one micrometre is 4 pi k v 0.0001 / 2.302585. Light that the surfaces throw back is left out of this formula and is still in the four measured curves, so the heights of the two kinds of curve compare only roughly.

## Uncertainty

The workbooks give no uncertainty. A few numbers are a little below zero, down to -0.019, which shows the size of the error of the base line; we did not change them. A weak band near 2340 per centimetre in the curve of dimethyl ether is at the place of carbon dioxide. A film near 10 K is a solid. Its bands are not those of the gas: the band of the O-H bond is broad and lies some hundreds per centimetre lower.
