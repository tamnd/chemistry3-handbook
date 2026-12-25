# The small data files of the programs of F5

Each file here was made for this book. Its first line begins with `# invented` (a person made the numbers up, with a known fault or none) or with `# computed` (a program made them, and the row names the program and its seed). No file here was measured. Measured data stand in `data/`, each set with its own source, licence and checksum, and the programs read them from there.

The licence of all files in this table is CC BY-NC-SA 4.0, as for the text of the book (`LICENSE`).

`SHA256SUMS` has the checksum of each file. The test in `examples/F5/data_test.go` fails when a file has no row here, no checksum, another checksum, or a first line without one of the two words.

| File | Chapter | Made by | What is in it |
| --- | --- | --- | --- |
| `01-ten-labels.txt` | 1 | invented | ten formulas as typed on labels, one on each line; the 4th has a zero for the letter O and the 8th has a bracket that is never closed |
| `03-ten-lines.csv` | 3 | invented | ten readings of a cup that cools; line 6 of the file has 49.4 for 44.9, line 8 has a decimal comma, and line 11 has the time 7 for the second time |
| `03-gap.csv` | 3 | invented | five solutions, and the third has an empty field; the mean of the other four is 0.50 |
| `03-comma.csv` | 3 | invented | three readings with a decimal comma and with ; between the fields |
| `03-blanks.txt` | 3 | invented | three rows with blanks between the fields; in line 4 one field is empty, and nobody can see from the blanks which one |
| `03-slipped.csv` | 3 | invented | nine temperatures that stand one line too low beside their times; the heater went on at 3.0 min |
| `03-sample-first.csv` | 3 | computed | 0.62 exp(-((x-520)/45)^2) + 0.31 exp(-((x-610)/30)^2) + 0.04 at x = 420 to 700 nm in steps of 20 nm, with three decimals |
| `03-sample-second.csv` | 3 | computed | each number of `03-sample-first.csv` times 0.5 and plus 0.020, with three decimals |
| `05-cup.csv` | 5 | computed | a cup in a room of 21 °C: 21 + u/(1 - u/60) + 3 exp(-t/1.5) with u = 16.1 exp(-0.014 t), t in minutes, with one decimal; nobody measured it |
| `05-run-26.csv` | 5 | computed | a copy of the 16 readings of run 26 in `data/P2/daniels-johnston-1921`; the last line of that file has the word `inf` and is left out, no number is changed |
| `07-three-lines.csv` | 7 | computed | the record of an interferometer that never existed: 1,024 readings, each four waves of 632.8 nm further on, from three lines and noise. `make_record` in `figs/F5/_f5_07.py` made it, with the seed 7. Where the lines are stands in the lab of the chapter |
| `08-four.txt` | 8 | invented | four steps of A, B, C, D and E for a problem; no fault |
| `08-lost.txt` | 8 | invented | the four steps of the decay of dinitrogen pentoxide, with constants rounded from Chapter 6 of volume P4; the last step makes one NO2 and must make two, so nitrogen gets lost |
| `08-robertson.txt` | 8 | invented | the three steps of A, B and C of Table E of the plan of this volume; the constants are those of a known test for programs, and no reaction has them |
| `08-swing.txt` | 8 | invented | three steps in which X and Y swing, for a problem; no fault |
| `08-tanks.txt` | 8 | invented | three decays one after the other, for a problem; no fault |
| `11-fifty-lines.txt` | 11 | invented | fifty molecules as SMILES, each with its name and the formula that it should have; one line has a digit without a partner, and one line has an atom too few |
| `12-chloride.csv` | 12 | invented | the chloride in 50 water samples, one row for each sample, no fault |
| `12-warmth.csv` | 12 | invented | the temperature of the same 50 samples; the numbers of the samples 7, 23 and 41 were typed in another way (`W-7`, `W23`, `w-41`) |
| `13-made.txt` | 13 | computed | the SHA-256 checksums of the five files that `cmd/13-rebuild` makes from `data/P4/frere-enzyme` with the seed 1921 |
