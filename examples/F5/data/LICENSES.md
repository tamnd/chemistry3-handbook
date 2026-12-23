# The small data files of the programs of F5

Each file here was made for this book. Its first line begins with `# invented` (a person made the numbers up, with a known fault or none) or with `# computed` (a program made them, and the row names the program and its seed). No file here was measured. Measured data stand in `data/`, each set with its own source, licence and checksum, and the programs read them from there.

The licence of all files in this table is CC BY 4.0, as for the text of the book (`LICENSE`).

`SHA256SUMS` has the checksum of each file. The test in `examples/F5/data_test.go` fails when a file has no row here, no checksum, another checksum, or a first line without one of the two words.

| File | Chapter | Made by | What is in it |
| --- | --- | --- | --- |
| `01-ten-labels.txt` | 1 | invented | ten formulas as typed on labels, one on each line; the 4th has a zero for the letter O and the 8th has a bracket that is never closed |
| `11-fifty-lines.txt` | 11 | invented | fifty molecules as SMILES, each with its name and the formula that it should have; one line has a digit without a partner, and one line has an atom too few |
