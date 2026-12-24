# Citation

W. M. Burton and L. D. Vorce, "The Atomic Weight of Magnesium as Determined by the Composition of its Oxide", *American Chemical Journal* **12**(4), 219-225 (April 1890), the table on page 224. The book reference is `burton1890`. The text is at <https://archive.org/details/per_american-chemical-journal_american-chemical-journal_1890-04_12_4>.

The same ten pairs stand in F. W. Clarke, *A Recalculation of the Atomic Weights*, new edition, Smithsonian Institution, Washington 1897, in the chapter on magnesium, <https://archive.org/details/recalculationofa00clarrich>. The book reference is `clarke1897`.

## What was measured

The authors distilled magnesium four times in a vacuum. They weighed a piece of about 0.3 g, turned it into its oxide by way of the nitrate, and weighed the oxide. The metal did not burn in a flame.

This is a data set to analyse. Nobody repeats the experiment at home.

## File

`extract/magnesium.csv` has ten rows.

| Column | What it holds |
| --- | --- |
| `run` | the number of the experiment |
| `magnesium_g` | the mass of the metal in g |
| `oxide_g` | the mass of the oxide in g |
| `clarke_percent` | the percent of magnesium in the oxide, as Clarke printed it |

`fetch.py` reads the pairs out of the text of both books and compares them with this file. All twenty masses agree in both. In the text of Clarke one figure 1 is misread as a caret; the paper has the 1.

## Uncertainty

- The ten percents lie between 60.27 and 60.30. With the masses of today, 24.31 and 16.00 g/mol, the oxide has 60.31 percent.
- Clarke printed 60.262 for the last run. The two masses give 60.277.
- Clarke writes that the oxide must have held a little gas. This makes the oxide too heavy and the share of magnesium too small, and it fits the difference of about 0.03 percent.
- No person has compared this file with the printed pages yet.
