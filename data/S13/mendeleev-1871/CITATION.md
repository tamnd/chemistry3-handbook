# Citation

| File | What it holds | Source |
| --- | --- | --- |
| `extract/table-1869.csv` | The 63 elements and the four places with a question mark of the printed table, with their masses. `column` counts the columns of the page from the left, `printed` is the sign on the page and `symbol` the one of today. `doubt` says where a question mark stands | `mendeleev1869`: *Опытъ системы элементовъ*, 1869, a facsimile at <https://commons.wikimedia.org/wiki/File:Mendeleev%27s_1869_periodic_table.png> |
| `extract/forecasts.csv` | Eight numbers that Mendeleev foretold, and what was found | `mendeleev1897`: *The Principles of Chemistry*, volume II, 1897, the pages in the table, <https://archive.org/details/principleschemi01lawsgoog> |
| `extract/finds.csv` | The year of the find of gallium, scandium and germanium | the same book, pages 90, 94 and 124 |
| `extract/known.csv` | How many elements were known in four years | one source for each year, as below |

## Two typings

- The table of 1869 was typed two times from the picture, once down the columns and once along the lines. A program put the second typing into the order of the first one. They are the same.
- The forecasts were read two times from pictures of the pages. The five of germanium also stand in the figure program `figs/P1/p1-07-mendeleev-gap.py`, which another writer made from the same pages. They are the same.
- One reader made both typings, so this check is weaker than two separate readers. No person has compared the tables with the pages yet.

## Where the picture is hard to read

- The digit after the comma of platinum is smudged. We read 197,4.
- `Rn` and `Pl` are the signs of the page for ruthenium and palladium, `Ur` is uranium and `Yt` yttrium. The second letter of the sign for osmium is only a spot.
- `Di` is didymium. It counts as one of the 63, but it was a mixture of two elements, praseodymium and neodymium. So it has no symbol of today.

## Counting the known elements

- 1789: Lavoisier's table of simple substances (`lavoisier1790`) has 33 lines. We count the 23 that are elements today: oxygen, nitrogen (azote), hydrogen, sulfur, phosphorus, carbon and seventeen metals. Light and heat, three radicals that nobody had seen and five earths are not among them.
- 1869: the signs on the printed table.
- 1897: "about seventy elements" in volume I (`mendeleev1897a`, pages 20 and 23).
- 2026: the table of standard atomic weights (`ciaaw2026`) has 118.

The count depends on who counts. Another table of 1869 may have one more or one less.

## Uncertainty

- Mendeleev calls his numbers "nearly" or "about" and gives no limits. The number of digits is his only sign of how sure he was.
- The numbers that were found have no uncertainty in the book. The atomic weight of scandium, 44.03, is from 1888.
- The book gives one more number for scandium, the density of the oxide. The scan reads as 8.5, and scandium oxide has 3.86 in the edition of 1905. We take it for a misprint and leave the number out.
- The book is a translation of 1897 of what he had written in 1871. We did not read the paper of 1871.
