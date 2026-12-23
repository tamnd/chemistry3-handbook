# Citation

T. L. Myers, R. G. Tonkyn, T. O. Danby, M. S. Taubman, B. E. Bernacki, J. C. Birnbaum, S. W. Sharpe and T. J. Johnson, "Accurate Measurement of the Optical Constants n and k for a Series of 57 Inorganic and Organic Liquids for Optical Modeling and Detection", Applied Spectroscopy 72, 535 to 550 (2018), <https://doi.org/10.1177/0003702817742848>. The reference of the book is `myers2018`.

The numbers come from the database refractiveindex.info, commit `e6d15e364f70de1cad8a96a20f75689f2fba8b21` of <https://github.com/polyanskiy/refractiveindex.info-database>, taken on 23 December 2026.

## Files

`extract/films.csv` has one row for each second whole wavenumber (in 1/cm), and one column for each liquid with its extinction coefficient k at 26 degrees Celsius. The point of the source that lies nearest is taken, never farther than 1 per centimetre away.

| Column | Liquid | Folder of the database |
| --- | --- | --- |
| `k_ethanol` | ethanol | `C2H6O - ethanol` |
| `k_propan_2_ol` | propan-2-ol | `C3H8O - propanol` |
| `k_octane` | octane | `C8H18 - octane` |
| `k_acetonitrile` | ethanenitrile (acetonitrile) | `C2H3N - acetonitrile` |
| `k_styrene` | ethenylbenzene (styrene) | `C8H8 - styrene` |

The book computes from k the light that a film of the thickness d lets through: T = exp(-4 pi k d v), with the wavenumber v. The light that the surfaces throw back is left out. So a curve of the book is computed from measured numbers, and it is not the picture of one measurement.

## Uncertainty

The files give no uncertainty, and of the paper we read only the abstract. The file of propan-2-ol has the name "propanol" and says "Isopropanol" in its comment, and its bands at 1162, 1130, 953 and 817 per centimetre agree with a second set of the database (Sani). The file of octane says "Isopropanol" in its comment too. That is a mistake of the database, because the curve has no band of O-H and has the bands of a long chain at 2925, 1468, 1378 and 722 per centimetre.
