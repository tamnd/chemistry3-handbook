# Citation

Pasupati Mukerjee and Karol J. Mysels, *Critical Micelle Concentrations of Aqueous Surfactant Systems*, National Standard Reference Data Series NSRDS-NBS 36, National Bureau of Standards, Washington 1971. doi:[10.6028/NBS.NSRDS.36](https://doi.org/10.6028/NBS.NSRDS.36).

The book reference is `mukerjee1971` in `refs/mukerjee1971.yaml`. The same source has the rows of `data/E1/sds-cmc`, which are not repeated here.

## What was measured

The amount at which the molecules of a surfactant begin to gather in balls (micelles), in water, as other laboratories published it and the two authors collected it. The three tables here show what moves this amount.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/temperature.csv` | 51 | Sodium dodecyl 1-sulfate in water with nothing added, from 10 to 65 °C, all from one laboratory (reference 61007 of the source, B. D. Flockhart, by conductance) |
| `extract/salt.csv` | 70, 71 | The same substance at 25 °C with sodium chloride in the water. `method` is `current` for a graph of the conductance and `dye` for a dye that dissolves in the balls (references 55005, 65018 and 66036) |
| `extract/no-charge.csv` | 54, 55, 58 | Two families whose heads have no charge, at 25 °C, from the surface tension: alkyl β-D-glucosides (reference 61008) and alkyl ethers with a head of six oxyethylene links (reference 64003) |

The page of the PDF is the printed page plus 10. The unit is mol/L. The source gives some values in grams in 100 mL and then in mol/L, and the second form is used here.

## Two typings

Each table was typed two times, once from the text of the PDF and once from the page images. `typed-again/` has the second typing, and the two are the same in each number. Both typists were programs that read images. On 28 December 2026 a second reader, also a program, compared each number of the three tables with images of the printed pages at a higher magnification and found them the same. No person has done so.

## Uncertainty

- The authors of the source mark the values of the temperature row up to 55 °C as good to 1.5 percent (at 50 °C they saw a discrepancy with another laboratory), the one at 60 °C as of the same quality but without a second laboratory, and the one at 65 °C as good to 10 percent.
- Three of the values with salt, those at 0.03 mol/L, have the best mark, "highly reliable". The others with salt and those of the heads without charge have the mark "should be good to 10 percent" or no mark. The value at 0.3 mol/L of salt has one digit and is not used in a fit.
- Values of other methods and laboratories with salt lie up to 15 percent apart, some more.
