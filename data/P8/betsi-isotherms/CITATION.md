# Citation

*BETSI*, the program and the example data of the Adsorption and Advanced Materials Lab, University of Cambridge, commit `e68e3de`, <https://github.com/nakulrampal/betsi-gui/tree/e68e3def588ef46116ce32677cdf51401f261701>, read on 2026-12-28. The book reference is `betsi2026` in `refs/betsi2026.yaml`.

The files are those of the folder `betsi/data`. The program belongs to the study of Osterrieth and others 2022, <https://doi.org/10.1002/adma.202201502>, in which 61 laboratories got the same isotherms (`osterrieth2022`).

## What it holds

`extract/isotherms.csv` has 1422 points of nitrogen on 19 solids: relative pressure and uptake in cm³ of gas at standard temperature and pressure for one gram. One mmol is 22.414 cm³. The numbers are those of the files, without a change.

`extract/areas.csv` is Table 1 of the study (CC BY 4.0): for each of the 18 solids the area that the program chooses, the range of the areas that pass its rules, and the mean, the range and the spread of the areas that 61 laboratories found from the same points. The numbers were taken from the text of the PDF at White Rose Research Online. For NU-1104 the text gives the ends of the range too: 1757 and 9341 m²/g.

## Uncertainty

- The files give no uncertainty.
- The files do not say from which paper each isotherm comes.
- Two files are of ZIF-8 (`ZIF-8` and `EXP_ZIF-8powder`), so there are 19 files for 18 solids.
- The study says that the isotherms were scaled by arbitrary factors before the laboratories got them, so an area of this table is that of the points and not that of a real sample.
