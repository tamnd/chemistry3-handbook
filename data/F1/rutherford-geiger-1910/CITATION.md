# Citation

The counts of alpha particles of Rutherford and Geiger. Read on 2026-12-23 in the scan of the paper at McGill University.

- E. Rutherford and H. Geiger, with a note by H. Bateman, "The probability variations in the distribution of α particles", *Philosophical Magazine*, series 6, 20, 698 to 707 (1910), doi:10.1080/14786441008636955, reference `rutherford1910`. Scan: https://jhanley.biostat.mcgill.ca/Rutherford/RutherfordGeigerBateman1910.pdf

## Files

`extract/intervals.csv` is the table of page 701. It has one row for each number of flashes in an interval of 7.5 s.

| Column | What it holds |
| --- | --- |
| `flashes` | the number of flashes in one interval |
| `part_1` to `part_4` | how many intervals had this number, in the four parts of the tape |
| `sum` | the same for all 2608 intervals, as printed |
| `theory_printed` | the "theoretical values" as printed |

`extract/five-minutes.csv` has the example of page 700: the counts of eight intervals in a row, for five minutes, and the printed total of each minute.

## How the reading was checked

`fetch.py --check` adds up the table. The four parts add up to the printed sum in each row. The numbers of intervals (792, 596, 632, 588 and 2608) and of flashes (3179, 2334, 2373, 2211 and 10,097) are those that the paper prints. No person has compared the files with the scan yet.

## Two marks

- The fourth of the five minutes adds up to 29, and the paper prints 31. One of its numbers must be a misprint. We do not know which one, so the figures of the book leave this minute out.
- The last theoretical values are printed as 1, 4 and 1 for 12, 13 and 14 flashes. Computed from the mean they are 1.3, 0.4 and 0.1. Perhaps the points before the 4 and the 1 were lost in print. The book computes its own values.

## Uncertainty

The counts are whole numbers of flashes that a person saw and marked by hand. The authors name one main source of error, that some flashes were missed. They do not say how many.
