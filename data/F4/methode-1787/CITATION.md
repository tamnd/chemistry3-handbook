# Citation

Louis-Bernard Guyton de Morveau, Antoine Laurent Lavoisier, Claude-Louis Berthollet and Antoine-François de Fourcroy, *Méthode de nomenclature chimique*, Cuchet, Paris, 1787, pages 114 to 142, read on 2026-12-23. The book reference is `guyton1787`, and the scan is at `https://archive.org/details/b2803806x`.

## File

`extract/pairs.csv` has forty of the several hundred lines of the list "Noms anciens, Noms nouveaux", in the order of the book.

| Column | What it holds |
| --- | --- |
| `number` | 1 to 40 |
| `page` | the page of the book |
| `old_name` | the old name, from the left side |
| `new_name` | the new name of 1787, from the right side |

The long s of the print is written as s, and the accents are those of the print. Where the list gives two forms of a new name for one line, as *sulfate magnésien* and *sulfate de magnésie*, the table has the first one.

## Two typings

Both typings were made from pictures of the pages, one after the other, by programs that read pictures. They are the same. `fetch.py` looks for each name in the text that the Internet Archive made from the scan. It finds 34 of the old names and 38 of the new ones there. The other eight are garbled in that text, and they rest on the pictures. No person has compared the table with the book yet.

## Uncertainty

- The forty pairs are a choice and no random sample. We took names that tell something, and we left out most of the lines where old and new name are alike. So the counts of a sorting hold for these forty, and not for the whole list.
- The drawer of a name is a judgement. Two readers will not sort all forty in the same way.
- A name of 1787 does not say how pure the substance was.
