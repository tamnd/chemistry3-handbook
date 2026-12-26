# Citation

E. K. Plyler, A. Danti, L. R. Blaine and E. D. Tidwell, *Vibration-Rotation Structure in Absorption Bands for the Calibration of Spectrometers from 2 to 16 Microns*, National Bureau of Standards Monograph 16, Washington (1960), Table 9 and Figure 9 on page 12. doi:[10.6028/NBS.MONO.16](https://doi.org/10.6028/NBS.MONO.16). The scan is free to read at the [publication server of NIST](https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph16.pdf).

Republished courtesy of the National Institute of Standards and Technology. The record in this folder was traced from the printed figure by us, so it is derived from the work and is not a copy of it.

The book reference is `plyler1960` in `refs/plyler1960.yaml`. The data set `nbs-gas-bands-1960` has other gases of the same report.

## What was measured

Infrared light goes through a tube with hydrogen chloride and then to a grating, which sorts it by wavenumber. A pen draws the light that is left while the grating turns. The gas takes light at its own places, and the pen draws a gap there.

This is a data set to analyse. Hydrogen chloride eats at the eyes and the lungs, and nobody repeats the measurement for this book. The state of the gas in the tube stands in the report and is left out here.

## Files

| File | What it holds |
| --- | --- |
| `extract/lines.csv` | Table 9: 19 lines of hydrogen chloride with chlorine 35 and 19 with chlorine 37 |
| `extract/record.csv` | Figure 9: the drawn curve of the whole band |

**The table.** `number` is the serial number of the report, from the lowest line to the highest. `observed` is the wavenumber in a vacuum from the measurement with high resolution, and `calculated` is the place that the authors calculated from the constants they fitted. The report also has places from a measurement with low resolution and from another laboratory. They are not in the file.

**The record.** Each row is a narrow piece of the drawn curve. `top` and `bottom` are the highest and the lowest ink of the piece, from 0 at the highest point of the curve to 100 at its lowest. More absorption is lower. **The report prints no scale for the heights, so the numbers tell which gap is deeper and nothing about how much light is lost.** The print runs from high to low wavenumbers, and the file runs from low to high.

## How the record was traced

A program read the page image at 400 dots per inch and took the connected ink of the curve. The numbers and letters of the print do not touch it. The drawing was laid over the page image and looked at. The scale of wavenumbers is a smooth curve through the deepest points of 36 lines of the table. The printed marks at 2700, 2800, 2900 and 3000 are up to 4 cm⁻¹ away from this scale, so we trust the lines more. Above 3045 cm⁻¹ and below 2676 cm⁻¹ no line of the table holds the scale, and it goes on straight. The lines 0 of the table lie outside of the record.

## Two typings

The table was typed from the page image by a program that reads images. The text layer of the scan is the second typing; its decimal points are lost in two places. The two are the same in each number. No person has compared them with the report yet.

## Uncertainty

The authors give about 0.02 cm⁻¹ for the lines with high resolution. A place read from the record is good to about 0.4 cm⁻¹ between 2676 and 3045 cm⁻¹, and outside of that perhaps to a few cm⁻¹. The strongest gaps of the record are nearly full, so their depth is not a measure of their strength.

## What else is in the record

The report says that weak lines of the water in the air begin at the high end of the record. Above 3045 cm⁻¹ the pairs of hydrogen chloride go on, and some of the small gaps there are water.
