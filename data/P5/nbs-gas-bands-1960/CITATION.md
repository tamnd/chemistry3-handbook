# Citation

E. K. Plyler, A. Danti, L. R. Blaine and E. D. Tidwell, *Vibration-Rotation Structure in Absorption Bands for the Calibration of Spectrometers from 2 to 16 Microns*, National Bureau of Standards Monograph 16, Washington (1960). doi:[10.6028/NBS.MONO.16](https://doi.org/10.6028/NBS.MONO.16). The scan is free to read at the [publication server of NIST](https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph16.pdf).

Republished courtesy of the National Institute of Standards and Technology. The records in this folder were traced from the printed figures by us, so they are derived from the work and are not a copy of it.

The book reference is `plyler1960` in `refs/plyler1960.yaml`.

## What was measured

Infrared light goes through a tube with a gas and then to a grating, which sorts it by wavenumber. A pen draws the light that is left while the grating turns. Each gas takes light at its own places, and the pen draws a gap there. The authors measured the places of the gaps against the known lines of lamps, so that other laboratories could check their own machines with a gas.

This is a data set to analyse. The gases are poisonous, or burn, or both, and nobody repeats the measurement for this book. The state of the gas in the tube stands in the report and is left out here.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/co-lines.csv` | 9, Table 6 | 48 lines of carbon monoxide |
| `extract/c2h2-lines.csv` | 4, Table 2 | 36 lines of ethyne (acetylene) |
| `extract/nh3-lines.csv` | 5, Table 3 | 50 lines of ammonia |
| `extract/ch4-lines.csv` | 5, Table 4 | 19 lines of methane |
| `extract/co2-lines.csv` | 11, Table 7-B | 37 lines of carbon dioxide near 2349 cm⁻¹, the calculated values of the table |
| `extract/hbr-lines.csv` | 11, Table 8 | 24 pairs of lines of hydrogen bromide |
| `extract/n2o-lines.csv` | 18, Table 15 | 23 lines of dinitrogen oxide |
| `extract/h2o-lines.csv` | 15, Table 12-A | 24 lines of the air of a room, 23 of water and one of carbon dioxide |
| `extract/co-record.csv` | 8, figure for Table 6 | the drawn curve of carbon monoxide in four strips |
| `extract/co2-record.csv` | 4, Figure 1 | the drawn curve of the carbon dioxide of the air |
| `extract/c2h2-record.csv` | 5, Figure 2 | the drawn curve of ethyne |
| `extract/nh3-record.csv` | 6, figure for Table 3 | the drawn curve of ammonia in three strips |
| `extract/ch4-record.csv` | 6, figure for Table 4 | the drawn curve of methane |
| `extract/hbr-record.csv` | 10, Figure 8-A | the drawn curve of hydrogen bromide, with some hydrogen chloride and with carbon dioxide |
| `extract/hbr-hcl-record.csv` | 10, Figure 8-B | a short piece with hydrogen bromide and hydrogen chloride, drawn wider |
| `extract/n2o-record.csv` | 18, Figure 15 | the drawn curve of dinitrogen oxide |
| `extract/h2o-record.csv` | 15, Figure 12-A | the drawn curve of the air of a room in two strips |

**The tables.** `observed_cm-1` is the wavenumber in a vacuum that the laboratory measured. In the table of carbon monoxide the letter and the number are the name of the line, and `calculated_cm-1` is the value that Rank and co-workers calculated, as the table prints it. Lines that the table leaves empty are not in the file. For R22 and R23 the table has a second, newer value, 2221.750 and 2224.712, and the lines R24 to R28 have only the newer one. `note` holds the words of the table: "poorer" for a value in brackets, "blend" where two or more lines run together, "poor" and "peak". In the table of water it says "average" for two lines that run together, "complex", "carbon dioxide" for the line 10-A, and "high resolution" for the line 22, which has a value only in the other column of the table. In the table of hydrogen bromide `h81br_cm-1` and `h79br_cm-1` are the two lines of the pair, and `observed_cm-1` is the average that the table prints. The table of dinitrogen oxide has no line for each number; the lines between them stand in the record.

**The records.** Each row is a narrow piece of the drawn curve. `strip` is the number of the strip on the page. `top` and `bottom` are the highest and the lowest ink of the piece, from 0 at the highest point of the strip to 100 at its lowest. More absorption is lower. **The report prints no scale for the heights, so the numbers tell which gap is deeper on one strip and nothing about how much light is lost.** At the ends two strips can show the same lines.

## How the records were traced

A program read the page images at 350 dots per inch and took the dark pieces that belong to the curve. Labels and numbers that touch the curve were cut off by hand-set boxes, and the drawing was laid over the page image and looked at. The scale of wavenumbers comes from the printed marks and from the lines of the table: a smooth curve goes through them, and where there are lines they have the greater weight. The deepest points of the lines then agree with the table within 0.1 cm⁻¹ for carbon monoxide in most places, and within 0.3 cm⁻¹ for the other gases. The printed marks themselves are up to 1.5 cm⁻¹ away from this scale, and up to 4 cm⁻¹ at the high end of the third strip of ammonia. So we trust the lines more than the marks. At the end of the fourth strip of carbon monoxide the table has no lines, and two weak lines there, P29 and P31, got their places from the smooth curve through the 48 lines. For carbon dioxide there is no table, so its scale comes from the marks alone.

Hydrogen bromide, dinitrogen oxide and water were traced later (27 December 2026) by a second program of the same kind. Its scales go through 20, 22 and 21 lines of the tables, and the scale of `hbr-hcl-record.csv` through 12 lines of hydrogen bromide and 6 of hydrogen chloride (the set `hcl-band-1960`). The deepest points agree with the tables within 0.05 cm⁻¹ for dinitrogen oxide and for the wide piece, within 0.3 cm⁻¹ for hydrogen bromide, and within 0.45 cm⁻¹ for water. The lines of water stand so close that near 3740 cm⁻¹ a few narrow pieces of the curve are lost.

The curve of carbon dioxide has a small gap in the print near 698 cm⁻¹.

## Two typings

The tables were typed two times from the page images by one program that reads images, and the two are the same in each number. No person has compared them with the report yet.

## Uncertainty

The authors give about 0.02 to 0.03 cm⁻¹ for good lines. The tables compare their values with those of other laboratories, and they often agree better than that. A value read from a record of this folder is good to about 0.3 cm⁻¹.

## What else is in the records

- The strips of carbon monoxide also show weaker lines of molecules with a heavier carbon or oxygen atom, and the first strip shows carbon dioxide of the air at its left end.
- The record of ethyne shows lines of carbon dioxide below 700 cm⁻¹ and near 720 cm⁻¹.
- The record of hydrogen bromide shows lines of hydrogen chloride above 2740 cm⁻¹ and the edge of the band of carbon dioxide below 2390 cm⁻¹. The report says that the hydrogen chloride was in the sample as an impurity.
- The record of water was made through seven metres of the air of the laboratory. The line 10-A is carbon dioxide.
- The record of dinitrogen oxide shows a second band that starts from the bend, near 2577 cm⁻¹.
- The record of methane shows some lines of water, from the air in the machine.
- In the first strip of ammonia the curve jumps near 804 cm⁻¹. The jump is in the print.
