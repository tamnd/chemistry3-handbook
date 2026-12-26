# Citation

National Bureau of Standards, *Standards for Checking the Calibration of Spectrophotometers (200 to 1000 mµ)*, Letter Circular 1017, Washington, January 1955, Tables 4, 5 and 6 on pages 13, 14 and 16. The book reference is `nbs1955`. The file is https://nvlpubs.nist.gov/nistpubs/Legacy/LC/nbslettercircular1017.pdf, read on 2026-12-24.

## Files

- `extract/absorbance.csv`: absorbance and transmittance of three solutions in a layer of 1 cm at 25 °C.
- `extract/solutions.csv`: the amount of the ion in one litre, computed by us from the mass on the page, the formula of the salt and the purity that the page gives. The recipes of the solutions are not here.

| Column | What it holds |
| --- | --- |
| `page` | the page of the circular |
| `solution` | `copper`: copper(II) with water; `cobalt`: cobalt(II) with water; `chromate`: the ion CrO₄²⁻ |
| `wavelength_nm` | the wavelength; the circular writes mµ, which is the same as nm |
| `lamp` | `Hg` or `He` when the light came from a line of a mercury or helium lamp; the circular calls these rows the most reliable |
| `absorbance` | the page writes "absorbancy", A |
| `transmittance` | the page writes "transmittancy", T |

## How the numbers were typed

They were typed from the page images, with the scan text beside them. The page prints both A and T, and T is 10 to the power −A. `fetch.py --check` computes T from each typed A. It agrees with the typed T within the last printed digit in all rows. A wrong digit in one of the two columns would show there, but only if it is larger than the rounding. No person has compared the table with the pages yet.

## Uncertainty

- The circular gives 0.001 in A for the eight lamp rows of copper and cobalt.
- The cobalt salt had one nickel atom for 200 cobalt atoms.
- Copper has its largest value beyond the end of the table: at 750 nm it still rises.
- Beer's law holds for both metal solutions over a wide range, the circular says on page 15.
