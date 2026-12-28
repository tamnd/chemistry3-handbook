# Citation

1. Bin Li, Huashu Li, Zhuo Chen, Hongfan Hu, Yi Zhou, Guoliang Mao and Shixuan Xin, "The Effects of Preparation Methods and Internal Electron Donors on Ziegler-Natta Catalyst Performance and Polypropylene Properties", *Polymers* 2026, 18(10), 1214. doi:[10.3390/polym18101214](https://doi.org/10.3390/polym18101214). In the book `li2026pentads`.
2. Laura Boggioni, Massimiliano Cornelio, Simona Losio, Abbas Razavi and Incoronata Tritto, "Propene Polymerization with C1-Symmetric Fluorenyl-Metallocene Catalysts", *Polymers* 2017, 9(11), 581. doi:[10.3390/polym9110581](https://doi.org/10.3390/polym9110581). In the book `boggioni2017`.

`extract/computed.csv` has no source outside this book. `fetch.py --write` computes it from the two rules of Chapter 12 of Volume I3.

## What was measured

The authors of both papers dissolved polypropylene and took the magnetic spectrum of its carbon atoms. The area of a line gives the share of one pentad, a piece of five units. The mean mass of the chains and its spread come from columns that sort the chains by size.

## Files

| File | What it holds |
| --- | --- |
| `extract/computed.csv` | four chains of the lab, each marked "computed": A follows the site with 0.92, B the chain end with 0.90, C the chain end with 0.15, and D is a coin. Shares in percent, rounded to a tenth |
| `extract/measured-surface.csv` | Table 3 of the first paper: eight samples from solid catalysts of titanium, after boiling heptane had taken away what dissolves. Shares in percent. The paper has no column for *mmrm* and *rmrr* |
| `extract/measured-one-site.csv` | columns of Tables 1 and 2 of the second paper: eleven samples from three metallocenes. `temperature` in °C, `mass` is the mean mass Mw in kg/mol, `dispersity` is Mw/Mn, and four shares are in percent |

## Typed and compared

The two measured files were typed from the pages, and `fetch.py` compared each number with the tables of the pages. No person has compared them.

## Uncertainty

- No paper gives an uncertainty for a share.
- The eight shares of one sample in the first paper add to between 98.4 and 99.4, so 0.6 to 1.6 percent of the units are in windows that it does not list, or are lost in the measurement.
- In the second paper the three catalysts were not used under the same pressure, so a change from row to row has more than one cause.
