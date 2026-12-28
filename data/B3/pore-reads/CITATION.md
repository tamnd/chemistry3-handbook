# Citation

- *The reads.* "Test run sequencing of Lambda phage control", run SRR12602365 of the Sequence Read Archive, project PRJNA661968, first public on 8 September 2020: 52,295 reads with 123,697,724 letters, read with nanopores on a GridION. The book reference is `ena2020lambda`.
- *The text.* The genome of the phage lambda, entry J02459.1 of GenBank and ENA, 48,502 letters. The book reference is `enalambda2026`.
- *The program that laid the reads beside the text.* minimap2 2.26: H. Li, "Minimap2: pairwise alignment for nucleotide sequences", *Bioinformatics* 2018, 34(18), 3094-3100. doi:[10.1093/bioinformatics/bty191](https://doi.org/10.1093/bioinformatics/bty191).

## Files

We took the first 4000 reads of the run in the order of the file. Of these, 3992 fit somewhere in the text, and each one counts at its best place only.

- `extract/reads.csv`: for each read its number in the run, its strand, the first and the last letter of the text that it covers, and how many letters are right, wrong, missing and additional.
- `extract/runs.csv`: the text cut into runs of the same letter. For each length of a run: the number of places, the letters looked at, and how many of them were missing or wrong.
- `extract/stretch.csv`: what the first twelve reads that cross the letters 24,862 to 24,901 say there. A hyphen is a missing letter, a small letter is an additional one. Reads of the other strand are written as their partner. Nobody chose these reads: they are the first twelve of the file.
- `extract/eight.csv`: the letters 24,878 to 24,885 are eight times A. The table has the number of A that each read gave, for all reads that cross the place.

The phage lambda infects bacteria and nothing else.

## Uncertainty

The entry does not say which program turned the current into letters, nor which kind of pore was used. Other pores and later programs make fewer errors, so these numbers describe this run and not the method. A part of the differences can be true ones: the DNA of the control need not be the entry letter by letter. A missing letter in a run of the same letter has no place of its own, and the program writes it at one end of the run. The same is true for a wrong letter beside a missing one: another program can call the same pair two other things. The unread shares of `fetch.py --check` are means over groups of reads as they came, and a group with a long read differs much from the next one.
