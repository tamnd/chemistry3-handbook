# Citation

Pengli Liu, Xiaoming Lu, Ningyang Li, Zhenjia Zheng, Xuguang Qiao, "Characterization, variables, and antioxidant activity of the Maillard reaction in a fructose-histidine model system", *Molecules* 24 (2019) 56, published on 24 December 2018, https://doi.org/10.3390/molecules24010056. The book reference is `liu2018browning`. The numbers come from the picture of Figure 8 in the open copy at PubMed Central, https://pmc.ncbi.nlm.nih.gov/articles/PMC6337542/, read on 2026-12-23.

## Files

- `extract/browning.csv`: Figure 8, the white bars. The absorbance at 420 nm of a solution of fructose and histidine after it was kept hot, for eight values of the pH at the start. The last column is half the length of the thin line on each bar. The paper gives this line as the standard deviation of three experiments. The book uses this file.
- `extract/browning-second-reading.csv`: the same eight bars, measured a second time with another rule.

## Two readings

The paper prints no table of these numbers, so they were measured on the picture. `browning.csv` came from the dark pixels of the upper line of each bar. `browning-second-reading.csv` came from a second measurement with another rule: the centre of the grey of the same line, to a part of a pixel. The scale has 112.2 pixels for 0.5. The two readings differ by 0.003 at most, and `fetch.py --check` fails when they differ by more than 0.004. Programs made both, on the same picture. No person has measured the picture yet. `fetch.py` gets it, so that a person can do it.

## Uncertainty

- Reading from the picture: about 0.003, for the thin lines also.
- The standard deviation of the experiments is larger, from 0.004 at pH 3 to 0.065 at pH 10.
- The same mixture stands in other rows of Figure 8 with other values: 0.29, 1.16 and 0.41 for one and the same recipe. The paper does not say why. So the values of one row can be compared with each other, and not with another row.
- The pH was set only at the start. It falls while the mixture gets brown.
