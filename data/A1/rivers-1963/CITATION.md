# Citation

Daniel A. Livingstone, *Chemical Composition of Rivers and Lakes*, Chapter G of *Data of Geochemistry*, sixth edition, U.S. Geological Survey Professional Paper 440-G (1963), Tables 14, 15, 16, 18, 23, 36, 37, 38, 39, 47, 48, 49, 51, 54, 55, 58, 63, 73 and 74. <https://pubs.usgs.gov/publication/pp440G>

The book reference is `livingstone1963` in `refs/livingstone1963.yaml`.

## What it is

Forty river waters from six continents, one analysis for each. The report collected them from many authors. We read the report and not these authors. We chose large rivers and a few small ones, so that soft and hard waters, and waters with much salt, are all there. It is not a random choice, and a mean over the forty rows is not the mean river of the world.

## File

`extract/rivers.csv` has one row for each water:

- `river` and `place`, with the names as the report has them. Some places have another name today: Breslau is Wrocław, Tetschen is Děčín, Culm is Chełmno, and Chiengsan is Chiang Saen.
- `continent`, `table` and `column`, so that each row can be found again.
- Eight ions. The tables head their numbers "parts per million" or, in Tables 39 and 51, milligrams per litre. For these waters the two differ by less than the last figure, and the book takes all of them as mg/L.
- `Na+ and K+`, for a table that gives one number for both.

`nan` stands for a place that is empty in the table. It does not mean zero. A 0 stands where the table has 0 or "Nil". The tables also have carbonate, fluoride, iron, aluminium, silica and the dissolved solids for some waters, and these are not in the file. Where the report writes in a note that carbonate is counted in, we did not take the row.

A program that reads images typed the numbers from the pages, and read enlarged pictures of the tables a second time. Then each number was looked for in the text layer of the scan, and the few that do not stand there were read in the enlarged picture once more. No person has compared the numbers yet.

## Uncertainty

- The report gives no uncertainty for one value. Most rows are one bottle, or the mean of one year.
- `fetch.py` computes the sum of the plus charges and the sum of the minus charges of each row. The gap between them, as a part of both together, is 1 percent or less for 22 rows and more than 5 percent for 7 rows. The largest are the Oder near Breslau with +26 percent and the Nile below Cairo with +18 percent. We keep these rows as they are printed.
- A row that closes is not always a good row. A sodium that was computed from the gap, and not measured, closes a row always. The head of Table 63 (Angola, with our row of the Bengo) says that the agreement of the two sums "suggests that the sodium figures have been obtained by calculation". For the eight rows with one number for sodium and potassium it may be the same, but the report does not say so.
- The analyses are old. The Rhine at Basel is from 1837 and the Vistula at Culm from 1863. No row says what is in the river today.
