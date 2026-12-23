# Citation

US Geological Survey, *Mineral Commodity Summaries 2025* (January 2025), the sheets for aluminum, antimony, bauxite and alumina, fluorspar, gallium, helium, indium, iodine, lithium, phosphate rock, potash, sulfur and tin. The page of each sheet is <https://pubs.usgs.gov/periodicals/mcs2025/>, with a file name such as `mcs2025-lithium.pdf`. For `lithium-and-phosphate.csv` also the sheets for lithium and phosphate rock of the editions of 2020 and 2022, below <https://pubs.usgs.gov/periodicals/mcs2020/> and <https://pubs.usgs.gov/periodicals/mcs2022/>. All were read on 2026-12-23.

The book references are in `refs/`: `usgs2025` for aluminium, and `usgsantimony2025`, `usgsbauxite2025`, `usgsfluorspar2025`, `usgsgallium2025`, `usgshelium2025`, `usgsindium2025`, `usgsiodine2025`, `usgslithium2025`, `usgsphosphate2025`, `usgspotash2025`, `usgssulfur2025`, `usgstin2025`, `usgslithium2020`, `usgslithium2022`, `usgsphosphate2020` and `usgsphosphate2022`.

## What it is

- `extract/producers.csv`: how much each country produced in 2024, for twelve materials with an element of the main groups.
- `extract/totals.csv`: the world total that the sheet prints, with its unit.
- `extract/lithium-and-phosphate.csv`: production and reserves of the world in three editions of the sheets.

`fetch.py` also computes the share of the largest country and the sum of the squares of all shares.

## What to know before you use it

- All numbers for 2024 are estimates. The sheets were printed in January 2025, before the year was counted.
- The sheets for lithium, iodine and fluorspar leave the United States out. For lithium and iodine the number is withheld (W), to protect single companies. For fluorspar it is not available (NA), and little was produced. The shares are then shares of the rest.
- The sheet for helium has two rows for the United States, 68 from natural gas and 13 from a store. They are added here.
- The totals are rounded. The rows of antimony add up to 4 percent more than the printed total, and the rows of the others agree with it within 3 percent.
- "Other countries" is one row in the sheet. For the sum of squares it counts as nothing, so the true sum is a little higher.
- A country in this table is the place of the mine or the plant. It is not the owner, and not the place where the metal is refined.

## Uncertainty

- The sheets give no error for a number. Many rows have only one or two figures that count.
- Reserves are what could be taken out with a profit at the time of the sheet. They change with the price and with new work in the field, also when nobody digs.

## Who has read the numbers

`fetch.py` compares each number with the text of the sheets. No person has done it yet.
