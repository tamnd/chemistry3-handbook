# Citation

| File | What | Source |
| --- | --- | --- |
| `extract/land-and-crop.csv` | land under indigo in acres and crop of dye in hundredweight for all India, 1894-95 to 1925-26 | `indiacrops1913` for the first 18 seasons, <https://archive.org/details/india.history.resource.108513>; `indiacrops1925` for the later ones, <https://archive.org/details/india.history.resource.108515> |
| `extract/provinces.csv` | the same for four provinces, 1894-95 to 1911-12 | `indiacrops1913` |
| `extract/other-sources.csv` | the report of the commission of 1900 and the Board of Trade, as Raphael Meldola, William Tilden and others quote them | `gardner1915`, with the page, <https://archive.org/details/britishcoaltarin00gardrich> |

One hundredweight (cwt) is 112 lb or 50.8 kg. One acre is 0.4047 ha.

## How it was made

- The numbers were typed from the text of the scans and compared with the pictures of the pages. The sentence on the war is in `india.history.resource.108514`.
- In each of the 18 seasons the four provinces add up to the printed total of India, to the last acre and the last hundredweight. `fetch.py --check` does this sum.

## Uncertainty

- The tables are estimates of officers in the districts and not a measurement of each field. From 1904-05 on they are rounded to hundreds.
- Later editions correct the last seasons. For 1912-13 the first edition has 214,500 acres and a later one 216,800. For 1915-16 it was 314,000 and then 353,100. We give the latest number that we saw.
- The numbers of the commission and of the Board of Trade were read in Gardner's book and not in the reports themselves. Pages 319 and 323 of the book were read only as the text of the scan.
- The crop is the blue as it was sold. How much pure indigo it held, the tables do not say.
- One reader made the tables. No person has compared them with the pages yet.
