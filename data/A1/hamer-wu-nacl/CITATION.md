# Citation

Walter J. Hamer and Yung-Chi Wu, "Osmotic Coefficients and Mean Activity Coefficients of Uni-univalent Electrolytes in Water at 25 °C", *Journal of Physical and Chemical Reference Data* 1(4), 1047-1099 (1972), <https://doi.org/10.1063/1.3253108>. The reference of the book is `hamer1972`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/nacl.csv` | Table 16, page 1067 | sodium chloride, 30 molalities from 0.001 to 6.144 mol/kg |
| `extract/hcl.csv` | Table 4, page 1060 | hydrochloric acid, 39 molalities |
| `extract/kno3.csv` | Table 34, page 1076 | potassium nitrate, 24 molalities |

The columns are the molality in mol for each kilogram of water, and the mean activity coefficient gamma on the scale of molality at 25 °C. The last row of sodium chloride is the saturated solution.

## Two typings

The file of the paper is a picture without text. It is `hamerwu.pdf` in `SHA256SUMS`, with 54 pages and 4,510,413 bytes, and it is not in this folder. The numbers were typed from pictures of the three pages, and a second time without a look at the first; `typed-again/` has this second typing. The same reader, a computer program, did both. No person has compared the tables with the pages yet.

There is a third test. The paper gives the equation behind each table: log10 gamma = -A sqrt(m)/(1 + B sqrt(m)) + beta m + C m^2 + D m^3 and so on, with A = 0.5108. `fetch.py` computes each value again from it. The largest distance is 0.52 of the last printed digit, so each typed number is the rounded number of the equation.

## Uncertainty

These are smoothed values: the authors fitted one curve to the measurements of many laboratories, by vapour pressures, freezing points and cells. The scatter of the single measurements is not in this folder.
