# Citation

John D. Hem, *Study and Interpretation of the Chemical Characteristics of Natural Water*, third edition, U.S. Geological Survey Water-Supply Paper 2254 (1985), Table 3, page 9. <https://pubs.usgs.gov/publication/wsp2254>

The book reference is `hem1985` in `refs/hem1985.yaml`.

## What it is

Four analyses of river water, which the report collected from other works:

| Name in the files | Water | Source that the report names |
| --- | --- | --- |
| `amazon` | One sample from the Amazon at Obidos, Brazil, 16 July 1963, at high water | Oltman 1968 |
| `mississippi` | The Mississippi at Luling Ferry, Louisiana, mean of daily samples from 1 October 1964 to 30 September 1965 | Water-Supply Paper 1964 |
| `world-1963` | An estimate of the mean river of the world | Livingstone 1963 |
| `world-1979` | A later estimate of the same | Meybeck 1979 |

We read the report and not these four sources.

## Files

`extract/rivers.csv` has nine ions for each water, in mg/L and in meq/L, which is mmol of charge in one litre. `extract/other.csv` has the silica, the dissolved solids, the conductance and the pH. `nan` stands for a place that is empty in the table: nobody gave a value there. It does not mean zero. The table also has aluminium, iron, hardness, colour, oxygen and temperature for some of the waters, and these are not in the files.

A program that reads images typed the numbers from the page, and compared them with the text layer of the scan. No person has compared them yet. There is no second typing, because the table checks itself: each ion stands there twice, in mg/L and in meq/L, and `fetch.py` computes one from the other.

## Uncertainty

- The report gives no uncertainty for one value. It says on page 165 that ordinary methods rarely give better than two places, and that the third figure is usually in doubt.
- On page 164 it says that in careful work the sums of plus and minus differ by not more than 1 or 2 percent of the total of the two, for waters with 250 to 1000 mg/L. In thinner waters the difference can be larger.
- The gaps are, as parts of the total: Amazon -6.8 percent, Mississippi +0.2 percent, and -0.3 and +0.7 percent for the two means of the world.
- In the Amazon sample the place of potassium is empty. The table does not say why.
- Many analyses before about 1960 did not measure sodium. They took it from the gap (page 164). Such an analysis closes always, and the balance does not test it.
- The sulfate of `world-1963` has 11 mg/L and 0.239 meq/L, and these do not fit: 0.239 meq/L is 11.5 mg/L. Both stay as they are printed.
- The dissolved solids of the two means are computed sums. Those of the two rivers need not be, and for the Mississippi the sum of the table is 9 percent less.
