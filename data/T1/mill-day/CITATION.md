# Citation

**Made up.** No mill has these streams. They are round numbers of the authors of the book, chosen so that a reader can calculate with them. Cite the set as "our own round numbers, Chemistry 3.0, data set mill-day". Do not use it as evidence about a real mill.

We looked for a report under an open licence with all measured streams of a mill and found none. The first part of the lab `lab:mbl-mill` has seven numbers of a real mill, and they are cited there (book reference `ha2016`, <http://www.arpnjournals.org/jeas/research_papers/rp_2016/jeas_1116_5284.pdf>). They are not in this set.

## What it is

The 17 streams of the sugar mill of Chapters 1 and 3 of T1, for 100 tonnes of cane, each in tonnes of water, sugar, fibre and other things. `extract/mill-day.csv` has one row for each stream, with the numbers of the drawing. In the lab two of the streams are covered.

`fetch.py --check` closes the water, the sugar, the fibre and the rest round each of the eight units and round the whole mill.

## Uncertainty

There is none in the numbers, because nobody measured them: they close to the last digit. The lab asks what happens if each stream is wrong by 1 percent. Then the molasses, found as a difference, is 4 t, give or take 1.25 t. The 1 percent is chosen too.
