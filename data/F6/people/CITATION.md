# Citation

The people of the volume F6, *History of Chemistry to 1945*, <https://github.com/tamnd/chemistry3-handbook>. The writer of each chapter made the table of that chapter by hand. Each row names its sources with the short names of the list of references of the book, `refs/*.yaml`, or with a DOI.

## Files

- `extract/NN-name-of-the-chapter.csv`: one row for each person whom the chapter names, and for people without a name whose work it tells of. Chapter 14 counts these rows.
- `name`, `years`, `place`: as the sources have them. "Not looked up" and "not printed" say that the chapter prints no years and that nobody looked for them.
- `what`: what the person did in this chapter, in a few words.
- `source1`, `source2`, `remark`: two sources, and what is not sure. A row with fewer than two sources says so in its remark.

## Uncertainty

- The tables hold the people whom we chose to write about. They do not show who did chemistry in these years.
- Many people left no name. A row such as "those who carried the ice" stands for a group whose number we do not know, so a count of the rows is not a count of people.
- Some years differ from source to source. The remark says so where we saw it.
