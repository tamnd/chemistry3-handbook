# Citation

Matthias Fischer, Caroline Schmidt, Christopher Zurek, Stefan Palkovits and Regina Palkovits, "Automated analysis of HPLC chromatograms obtained during the dehydration of N-Acetylglucosamine into 3-Acetamido-5-acetylfurane using Python", Zenodo, version 1, 8 November 2023. doi:[10.5281/zenodo.10082436](https://doi.org/10.5281/zenodo.10082436).

The book reference is `fischer2023` in `refs/fischer2023.yaml`.

## What was measured

A liquid carries a dissolved sample through a column, and a detector at its end reads how much light of 210 nm the liquid takes away. The authors followed a reaction in which a sugar with nitrogen, N-acetylglucosamine, loses water and becomes a furan. The five records here are not from the reaction. They are the solutions with which the authors calibrated: four with the furan, and one with the sugar in the same solvent.

This is a data set to analyse. The names of the substances are names in a table, and nothing here says how a sample is made.

## Files

| File | Name in the archive | What it is |
| --- | --- | --- |
| `extract/standard-1.00.csv` | `files_short_210/MF-CS-Pr-1.txt` | the furan, 1 mg/mL |
| `extract/standard-0.50.csv` | `files_short_210/MF-CS-Pr-2.txt` | the furan, 0.5 mg/mL |
| `extract/standard-0.25.csv` | `files_short_210/MF-CS-Pr-3.txt` | the furan, 0.25 mg/mL |
| `extract/standard-0.10.csv` | `files_short_210/MF-CS-Pr-4.txt` | the furan, 0.1 mg/mL |
| `extract/blank.csv` | `files_short_210/MF-CS-Pro-5.txt` | the sugar, 1 mg/mL in the same solvent, and no furan |

Each file has two columns: the time in minutes and the signal as a whole number. There are 1408 readings, one every 0.64 s, up to 15 minutes.

## What was changed

The files of the archive have a decimal comma and a tab. Here they have a decimal point and a comma, and a line with the names of the columns. No number was changed, and no reading was left out. `fetch.py` does this and compares.

## What to know before you use it

- The signal has no unit in these files. Another file of the archive calls the unit mAU, thousandths of an absorbance. But then the highest signal, 3.8 million, would be an absorbance of 3800, and this cannot be. So this book calls the numbers counts.
- The solvent gives a signal so large from about 2.2 to 2.9 min that the top is flat: the detector is full there. The furan comes at 4.93 min, on the long tail of the solvent.
- The authors did not take the areas from these files with a straight floor. They fitted a bell with a tail to the signal at 250 nm.
- We took the concentrations from the list of samples in the archive.

## Uncertainty

- The files and the page of the record give no uncertainty.
- From 12 to 15 min the record has no peak. There the signal jumps from one reading to the next with a standard deviation of about 11 counts, when the slow slope is taken away. The peak of the weakest standard is about ten thousand times higher, so the noise is not the problem of these records.
- The floor is the problem. The area of the weakest standard is more than half as large again with a floor at zero as with a straight floor (Section 6.7 of the book).
- There is one record for each concentration. So nobody can say from these files how well a second injection repeats the first.
- With a straight floor from 4.7 to 5.2 min, the four areas for each mg/mL lie within about 4 percent of their mean. This holds the errors of the weighing, of the thinning and of the injection together.

## Checksums

`SHA256SUMS` has the checksums of the extract, and of the five records of the archive as they came on 24 December 2026. The archive is 233.3 MB, with the MD5 sum 89639fdf24f33899942e3a706f3f190f on the page of the record. `fetch.py` reads only parts of it, so we did not check this sum.
