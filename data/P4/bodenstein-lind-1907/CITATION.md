# Citation

M. Bodenstein and S. C. Lind, "Geschwindigkeit der Bildung des Bromwasserstoffs aus seinen Elementen", *Zeitschrift für physikalische Chemie* 57 (1907), 168 to 192, https://doi.org/10.1515/zpch-1907-5711. The book reference is `bodenstein1907`.

The scan of the volume is at https://archive.org/details/sim_zeitschrift_physikalische_chemie_1907_57, read on 2026-12-23.

## What it is

Hydrogen and bromine make hydrogen bromide in the dark, at constant temperature. The two authors stopped each run after a time and measured how much had reacted. This folder has all readings at 301.3 °C, the runs with hydrogen bromide or iodine added, and the constants at four temperatures. It has numbers only, and nothing about the way of the experiment.

## Files

| File | What it holds |
| --- | --- |
| `extract/series-301.csv` | Table 8 of pages 181 and 182: the eight series at 301.3 °C, 64 readings. `a` and `b` are hydrogen and bromine at the start, `x` is what has reacted of each, `k` is the constant that the paper computed from the reading |
| `extract/bromide-first.csv` | Table 7 of page 179: five runs of 25 minutes, three of them with hydrogen bromide from the start |
| `extract/constants.csv` | Table 8 and Table 14 (page 190): the mean of `k` at four temperatures |
| `extract/iodine.csv` | Table 10 of page 187: six runs with iodine, and the time `t_free_min` that the same amount would need without it |
| `extract/foreign-gases.csv` | Table 13 of page 188: which gases slowed the reaction. The words are our translation |

The unit of all amounts is one mole in 22.42 L, and the time is in minutes. The law of the paper is dx/dt = k (a − x) (b − x)^½ / (m + x/(b − x)) with m = 5.00.

## Where the pages differ from each other

- Series 14 has a = b = 0.2250 in Table 8 and in the text of page 178, and 0.2400 in Table 5 on page 177. With 0.2400 we get the seven printed values of `k` again within 0.001. With 0.2250 they come out as 0.095 to 0.133. So the files have 0.2400.
- Table 14 has 224.7° for the lowest temperature, and Tables 8 and 15 have 225.7°. The difference of the temperatures in Table 14 fits 225.7, and the file has it.
- Table 4 (page 176) prints series 1 to 4 a first time. It has 0.0713 for the third reading of series 2 and 35.5 minutes for the second of series 4. Table 8 has 0.0714 and 35.3, and the file has these.
- The mean of the printed `k` of series 1 is 0.0856, and the page prints 0.0851.

## Two typings

`extract/` was typed by rows from the page images. `typed-again/` was typed by columns, as whole numbers. The two are the same in each cell. One program made both, and it knew the first typing, so this check is weaker than two separate readers. The program also computes `k` again from each of the 64 readings, and the largest distance from the printed value is 0.0033, at the last reading of series 1. No person has compared the tables with the pages yet.

## Uncertainty

- The paper gives no uncertainty. Two equal runs of Table 7 differ by 0.0003 in `x`.
- The law of the paper follows the 64 readings with a typical distance of 0.0026 in `x`.
- Table 7 prints no temperature. Its runs without bromide have 0.119 after 25 minutes, and series 13 at 301.3 °C, with the same start, has 0.1028. So these runs do not belong to the series, and only the comparison inside the table counts.
- Table 7 does not say if its column HBr counts molecules or pairs. The text of the paper counts pairs (2 HBr) elsewhere.
