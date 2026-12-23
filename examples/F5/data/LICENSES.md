# The small data files of the programs of F5

Each file here was made for this book. Its first line begins with `# invented` (a person made the numbers up, with a known fault or none) or with `# computed` (a program made them, and the row names the program and its seed). No file here was measured. Measured data stand in `data/`, each set with its own source, licence and checksum, and the programs read them from there.

The licence of all files in this table is CC BY 4.0, as for the text of the book (`LICENSE`).

`SHA256SUMS` has the checksum of each file. The test in `examples/F5/data_test.go` fails when a file has no row here, no checksum, another checksum, or a first line without one of the two words.

| File | Chapter | Made by | What is in it |
| --- | --- | --- | --- |
| `01-ten-labels.txt` | 1 | invented | ten formulas as typed on labels, one on each line; the 4th has a zero for the letter O and the 8th has a bracket that is never closed |
| `08-four.txt` | 8 | invented | four steps of A, B, C, D and E for a problem; no fault |
| `08-lost.txt` | 8 | invented | the four steps of the decay of dinitrogen pentoxide, with constants rounded from Chapter 6 of volume P4; the last step makes one NO2 and must make two, so nitrogen gets lost |
| `08-robertson.txt` | 8 | invented | the three steps of A, B and C of Table E of the plan of this volume; the constants are those of a known test for programs, and no reaction has them |
| `08-swing.txt` | 8 | invented | three steps in which X and Y swing, for a problem; no fault |
| `08-tanks.txt` | 8 | invented | three decays one after the other, for a problem; no fault |
