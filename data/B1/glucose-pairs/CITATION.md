# Citation

The eleven ways to link two rings of D-glucose, and where each pair is found. The facts come from eight pages of the English Wikipedia, read on 2026-12-24: [Trehalose](https://en.wikipedia.org/wiki/Trehalose), [Kojibiose](https://en.wikipedia.org/wiki/Kojibiose), [Sophorose](https://en.wikipedia.org/wiki/Sophorose), [Nigerose](https://en.wikipedia.org/wiki/Nigerose), [Laminaribiose](https://en.wikipedia.org/wiki/Laminaribiose), [Maltose](https://en.wikipedia.org/wiki/Maltose), [Cellobiose](https://en.wikipedia.org/wiki/Cellobiose) and [Gentiobiose](https://en.wikipedia.org/wiki/Gentiobiose). The book references are `wikipediatrehalose2026` and so on. We did not read the papers that the pages name.

## Files

- `extract/pairs.csv`: one row for each pair. The columns are the name, the direction at carbon 1 of the first ring, the place of that carbon atom, the direction at the second ring if the link takes its carbon 1 too, the place at the second ring, whether the pair has an open end, whether the page says that it is found in a living thing or in what comes from one, where, and the page.
- `fetch.py` counts all ways again and compares them with the table. With a folder it reads the pages again and looks for one word in each.

## Uncertainty

- The list of the ways is a count and not a measurement. It is complete for rings of six atoms, if the two directions at an open end are not counted as two.
- "Not found" means that the page on trehalose says so. A later paper can have another answer.
- Five of the pairs come out when somebody cuts a longer chain, or are a part of a larger molecule. The table does not say if the free pair exists in the living thing.
- The page on laminaribiose does not give the link in words. It stands in the structure on that page, and in the name of the long chain laminarin.
- The pages change. The sums in `SHA256SUMS` belong to the pages as they were on 2026-12-24.
