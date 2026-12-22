# Citation

Jean-Claude Bradley, Antony Williams and Andrew Lang, *Jean-Claude Bradley Open Melting Point Dataset*, figshare, 2014, <https://doi.org/10.6084/m9.figshare.1031637.v2>. The book reference is `bradley2014`.

National Library of Medicine, *PubChem*, pages of aspirin, benzoic acid, salicylic acid, sucrose and urea, opened on 23 December 2026. The book reference is `pubchem2026`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/values.csv` | both | 75 printed melting points of six solids, each with its source, and the row of the collection or the address of the page |
| `extract/count.csv` | the open collection | how many of its substances melt in each step of 2 °C, by the median of the values of a substance |

`low_c` and `high_c` are equal when the source prints one number. A value in °F was changed to °C, and the column `words` keeps what the page says. `through` is the collection or the page in which we read the value, and `source` is where it says that it comes from.

## What is left out

The collection has 28 645 rows. The authors marked 377 of them as bad, and these are not counted. The rest belongs to 20 016 substances.

## Uncertainty

- The values of one solid are not independent. Many lists copy older lists. Thirteen of the 18 values for aspirin are 135 °C, and at least two of these name the same book, the Merck Index. So the spread of the values says less than 18 separate measurements would say.
- No source says how fast the solid was heated, with one exception: "rapid heating" for aspirin.
- The collection holds substances that somebody wanted to know, many of them from the search for medicines. Its count is not a count of all substances.
- `fetch.py` compares the extract with the workbook. The rows of PubChem were read by a program from its pages and are not compared again, because pages change.
