# Citation

I. H. Malitson, "Interspecimen comparison of the refractive index of fused silica", *Journal of the Optical Society of America* 55, 1205-1208 (1965). doi:[10.1364/JOSA.55.001205](https://doi.org/10.1364/JOSA.55.001205). We did not open this paper. The six constants come from the file `main/SiO2/nk/Malitson.yml` of the refractiveindex.info database: M. N. Polyanskiy, "Refractiveindex.info database of optical constants", *Scientific Data* 11, 94 (2024). doi:[10.1038/s41597-023-02898-2](https://doi.org/10.1038/s41597-023-02898-2).

The book references are `malitson1965` and `polyanskiy2024`.

## What was measured

The index of fused silica at 20 °C. The file says that the formula was reported for wavelengths from 0.21 to 3.71 µm. It also says that C. Z. Tan, *Journal of Non-Crystalline Solids* 223, 158-163 (1998), found it valid up to 6.7 µm. We did not open that paper either.

## Files

| File | Column | What it holds |
| --- | --- | --- |
| `constants.csv` | `term`, `B`, `C_um` | the six constants; C is a wavelength in µm |
| `five-colours.csv` | `colour`, `lambda_um` | five wavelengths that we chose, from violet to red |
| | `term1`, `term2`, `term3`, `n` | the three terms and the index, computed by us with four decimals |
| | `R_percent` | the share of light that one face against air throws back, computed by us |

The formula is n² - 1 = sum of B λ² / (λ² - C²).

## Uncertainty

- The file of the collection gives no uncertainty. The constants are printed with six or seven digits, and the lab uses four decimals of the index.
- The formula is a fit. It must not be used outside the measured range: at 9.9 µm it has a place without limit.
- The numbers belong to fused silica and not to window glass.
