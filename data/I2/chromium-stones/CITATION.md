# Citation

G. R. Rossman, *Mineral Spectroscopy Server*, California Institute of Technology, http://minerals.gps.caltech.edu, https://doi.org/10.7907/jywr-qq57, read on 2026-12-24. The book reference is `rossman2025`. The nine files are under http://minerals.gps.caltech.edu/FILES/Visible/ and their names stand in `SHA256SUMS`, with `_` in place of `/`.

## File

`extract/spectra.csv` has the rows of the nine files between 379 and 781 nm, without a change, but with the wavelength in two and the absorbance in four decimal places.

| Column | What it holds |
| --- | --- |
| `stone` | see the next table |
| `wavelength_nm` | the wavelength in nm |
| `absorbance` | the decimal logarithm of "light in" over "light out", for the thickness of the slice |

| Name | Stone, as the server gives it | Thickness | Light |
| --- | --- | --- | --- |
| `ruby` | ruby GRR 1843, Chanthaburi, Thailand | 0.787 mm | swings across the axis c |
| `ruby-27`, `ruby-300`, `ruby-600` | the same crystal, another measurement, at 27, 300 and 600 °C | 0.758 mm | across c |
| `emerald-a` | emerald GRR 3570, Afghanistan | 0.859 mm | across c |
| `emerald-c` | the same crystal | 0.859 mm | along c |
| `spinel` | red spinel JQ 13, Ceylon (Sri Lanka) | 1.52 mm | a cubic crystal, so there is only one direction |
| `chrysoberyl-a` | chrysoberyl GRR 874, Lake Manyara, Tanzania; the server calls this direction yellow | 0.717 mm | along a |
| `chrysoberyl-b` | the same crystal; the server calls this direction blue | 0.717 mm | along b |

## Uncertainty

- The server gives no error for the numbers.
- A polished slice sends some light back at its two faces, and this loss is in the absorbance. Only the spinel is corrected for it. When the book computes a colour, it takes the smallest absorbance between 380 and 780 nm away first, and it says so. This hides a loss that is the same everywhere, and it would also hide a real absorption that is the same everywhere.
- Natural stones hold other ions too. Iron takes some light in the violet. The server gives no analysis with these files.
- The first measurement of the ruby and the one at 27 °C agree in the place of their green bands within 2 nm.
- The highest point of a broad band is known to a few nm only.
