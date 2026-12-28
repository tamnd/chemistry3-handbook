# Citation

Pasupati Mukerjee and Karol J. Mysels, *Critical Micelle Concentrations of Aqueous Surfactant Systems*, National Standard Reference Data Series NSRDS-NBS 36, National Bureau of Standards, Washington 1971. doi:[10.6028/NBS.NSRDS.36](https://doi.org/10.6028/NBS.NSRDS.36).

The book reference is `mukerjee1971` in `refs/mukerjee1971.yaml`.

## What was measured

A surfactant is dissolved in water, and more is added. Above one concentration its molecules gather in balls (micelles). The authors collected almost 5000 values from 333 references and marked those that they trusted most.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/cmc.csv` | 51 to 61 | One row for each value: the number of carbon atoms in the chain, the head (`sulfate` is a sodium alkyl 1-sulfate, `soap` a sodium salt of a fatty acid, whose chain is counted with the carbon of the head), the temperature in °C, the critical micelle concentration in mol/L, the molar mass of the table, the evaluation of the authors, and the printed page. All are for water with nothing added |
| `extract/surface-tension.csv` | 14 | The circles of Figure 6: the surface tension of highly purified sodium dodecyl sulfate in mN/m (the figure has dyne/cm, which is the same number) against its concentration in mmol/L |

The page of the PDF is the printed page plus 10. The evaluation 1 is "highly reliable (to 1.5%)" with a second laboratory that agrees, and 3 "should be good to 10 percent" (Section 2 of the introduction).

## Two typings and one reading

`cmc.csv` was typed two times, once from the text of the PDF and once from the page images. `typed-again/` has the second typing, and the two are the same in each number. Both typists were programs that read images. On 28 December 2026 a second reader, also a program, compared each number of `cmc.csv` with images of the printed pages at a higher magnification and found them the same. No person has done so. Of the points of `surface-tension.csv` this reader measured seven again on the image; they agree within the size of a circle.

`surface-tension.csv` was read one time from an enlarged page image, with a line through the marks of each axis. The words under the figure do not give the temperature. The table has values of the same paper at 25 °C.

## Uncertainty

- The value for sodium dodecyl sulfate at 25 °C, 8.2 mmol/L, has the best mark of the authors. The other accepted values at this temperature lie between 8.06 and 8.4 mmol/L.
- For the chain of 16 at 40 °C page 54 has two values, 0.52 and 0.58 mmol/L, from two laboratories. The table has the first one.
- The two chains with an odd number of carbons are at 21 °C and not at 40 °C. Between 25 °C and 40 °C the value of the chain of 12 changes by 5 percent, so the slope of the row is not hurt.
- A point of Figure 6 is good to about 0.1 mN/m and 2 percent of the concentration: that is the size of a circle.
