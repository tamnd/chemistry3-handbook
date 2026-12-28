# Citation

Two tables for Chapter 11 of B3: the places of four words of six letters in the DNA of the virus lambda, and the number of places of all 64 words of six letters that read the same on both strands, in three texts.

1. European Nucleotide Archive, entry J02459.1, *Escherichia phage Lambda, complete genome*, 48,502 letters, <https://www.ebi.ac.uk/ena/browser/api/fasta/J02459.1>, read on 2026-12-28. The book reference is `enalambda2026`.
2. European Nucleotide Archive, entry U00096.3, *Escherichia coli str. K-12 substr. MG1655, complete genome*, 4,641,652 letters, <https://www.ebi.ac.uk/ena/browser/api/fasta/U00096.3>, read on 2026-12-28. The book reference is `enaecoli2026`. The paper on this genome is `blattner1997`, doi:10.1126/science.277.5331.1453. Its text of 1997 was a little shorter, for the entry has been corrected since.
3. The gene of human insulin, `data/B3/insulin-gene`.

## Files

- `extract/places.csv`: one row for each place in lambda. The columns are the word and the number of its first letter, counted from 1, on the strand that the archive prints.
- `extract/counts.csv`: one row for each of the 64 words. The columns are the word and the number of its places in lambda, in *E. coli* and in the gene of insulin.
- `fetch.py` checks the two tables. With a folder it gets the two genomes again and counts again. The genomes are not in the repository.

## How we counted

We looked for the word on one strand only. It reads the same on the other one, so each place is a place of both. Places that overlap are counted one by one. The genome of *E. coli* is a ring, and the text goes on from the last letter to the first. Lambda is a thread.

## What it does not say

- The tables say where the letters stand, and not where an enzyme cuts. A place with a methyl group is not cut, and the archive does not list methyl groups.
- They are two reference texts. Other bacteria of the same species and other phages have other letters.

## Uncertainty

A count in a given text has no error. The text may have one: neither entry gives a rate of errors, and we give none. A single wrong letter changes the count of a word by one, as a rule. By chance alone a word with an expected number $N$ of places scatters by about $\sqrt{N}$, that is by 3 to 4 for lambda and by 34 for *E. coli*.
