# Citation

M. Stravs, E. Schymanski and H. Singer, Department of Environmental Chemistry, Eawag, Dübendorf, Switzerland. MassBank records MSBNK-Eawag-EA030303, MSBNK-Eawag-EA030305 and MSBNK-Eawag-EA030307, "Caffeine; LC-ESI-ITFT; MS2". From the repository [MassBank-data](https://github.com/MassBank/MassBank-data), state `a35b0885ace0b48a497650695c31893d10a3b032`, folder `Eawag`.

The collection is described by H. Horai and others, *Journal of Mass Spectrometry* **45**, 703 (2010), doi:[10.1002/jms.1777](https://doi.org/10.1002/jms.1777). The book reference is `horai2010` in `refs/horai2010.yaml`.

## What was measured

Caffeine, C8H10N4O2, in three mass spectra from one instrument. Each time the ion [M+H]+ with $m/z$ 195.0877 was picked out and broken by collisions. Only one setting differs between the three records: the collision energy, 30, 60 and 90 percent of the nominal scale of the instrument.

| File | Collision energy | Peaks | Largest peak |
| --- | --: | --: | --: |
| `extract/MSBNK-Eawag-EA030303.txt` | 30 % | 2 | 195.0879 |
| `extract/MSBNK-Eawag-EA030305.txt` | 60 % | 10 | 138.0662 |
| `extract/MSBNK-Eawag-EA030307.txt` | 90 % | 13 | 138.066 |

The files are kept as they were, byte for byte. In the list of peaks the three columns are the place $m/z$, the signal of the detector, and the signal in relation to the largest one, which is written as 999.

This is a data set to read, and not a recipe.

## What the records say of themselves

"COMMENT: CONFIDENCE standard compound": the substance was a known sample. The peaks were cleaned and their places corrected by a program, which each record names. So these are not raw data, and the records say so.

## Uncertainty

- The places of the peaks have four digits after the point. Each record gives beside each peak the mass of a formula and the distance from it. In the record of 60 percent the largest distance is 1.71 parts in a million.
- The signals have no uncertainty in the records.
- The collision energy is a "nominal" one: the number that was set, and not one that was measured.
