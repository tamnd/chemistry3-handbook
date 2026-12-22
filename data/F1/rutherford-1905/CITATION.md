# Citation

E. Rutherford, *Radio-activity*, second edition (Cambridge University Press, 1905): the table of page 302 (section 179) and the table of page 353 (section 207).

The tables were read in the scan of the Internet Archive, <https://archive.org/details/radioactivity00ruth>, on the pictures of the pages 302 and 353.

The book reference is `rutherford1905` in `refs/`.

## What was measured

Thorium compounds give off a radioactive gas, the emanation. A rod that has been in this gas is radioactive afterwards, because an invisible deposit is on it. The table of page 302 follows a brass rod after a long time in the gas. The table of page 353 follows the activity after a short time in the gas, 10 minutes. By page 304 and figure 65 of the book, that curve was measured on a brass rod by Miss Brooks.

This is a data set to analyse. Do not do the experiment: thorium, its gas and the deposit are radioactive.

## Files

| File | What it holds |
| --- | --- |
| `extract/long.csv` | The 9 readings after the long exposure. `t_h`: hours. `current`: the current in the test vessel, with 100 at the start |
| `extract/short.csv` | The 6 readings after the short exposure. `t_min`: minutes. `share`: the activity as a share of its highest value |

## Uncertainty

- The book gives no error. The shares have two decimals, so rounding alone is up to 0.005.
- The table of the short exposure does not say from which moment its minutes count. In figure 65 of the book the axis begins with the exposure, and the rod leaves the gas a little later. The formula of the book counts as if the whole deposit had come at the time zero.
- The book gives the two half-lives as 11 hours and 55 minutes. A line through the logarithms of all nine readings of the long exposure gives 10.5 hours. This number is computed here. It is not in the book.
- The two substances are lead-212 and bismuth-212. Their evaluated half-lives of today are 10.63 h and 60.54 min (`lnhb`).
- The equation above the table of page 353 has its two exponentials in the wrong order, so it gives negative values. The column of the table has the right sign.
