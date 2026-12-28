# Citation

Rike Alena Pfeufer, *Pendant drop mesurements for water and decyl punicine in water* (the title is spelled so), data set, Rodare, 9 May 2023, <https://doi.org/10.14278/rodare.2303>, CC BY 4.0. Files `H2O_IFT2.txt` and `C10_pH5,5_IFT_1.txt`. The book reference is `pfeufer2023`. We found no paper to the data.

## What was measured

A drop of water hangs from a needle in air, and a camera takes a picture of it every few seconds. The program of the instrument fits the outline of the drop and gives its volume and the surface tension. One file is for water. The other is for water with 0.3 mmol/L of decyl punicine, a molecule with a long tail that goes to the surface.

## Files

| File | What it holds |
| --- | --- |
| `extract/water.csv` | all 273 pictures of the file for water: `picture`, the number in the file; `t_s`, the time from the first of them; `V_uL`, the volume; `error_um`, the mean distance of the fit from the outline; `gamma_mN_m`, the surface tension |
| `extract/soap.csv` | every tenth picture of the file for decyl punicine, with the same columns |

## Uncertainty

- The files do not say how warm the drops were. They give no uncertainty of the tension.
- The width at the needle is 2.11 mm in all rows, to two digits. A length error of 1 % makes an error of 2 % in the tension.
- In the file for water one drop grows to 13.8 microlitres and gives 54.6 mN/m. Seven pictures in a row then have volumes of more than 5 millilitres, which no needle can hold, so the fit had failed. After a gap of 26 s a drop of 22.3 microlitres stays for more than 1000 s and gives 74.8 mN/m. The file does not say why the two drops differ, and we do not know it.
- The outline of a drop that is much smaller than the capillary length is a ball, whatever the tension is. So the rows with a small volume say little about the tension.
