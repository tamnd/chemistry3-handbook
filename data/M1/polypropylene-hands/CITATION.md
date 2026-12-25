# Citation

1. Rosa Barranco-García, Alberto García-Peñas, Enrique Blázquez-Blázquez, Jorge A. Ressia, Lidia M. Quinzani, Enrique M. Vallés, José M. Gómez-Elvira, Ernesto Pérez and María L. Cerrada, "Polypropylene Nanocomposites Attained by In Situ Polymerization Using SBA-15 Particles as Support for Metallocene Catalysts: Effect of Molecular Weight and Tacticity on Crystalline Details, Phase Transitions and Rheological Behavior", *Molecules* 2023, 28(11), 4261. doi:[10.3390/molecules28114261](https://doi.org/10.3390/molecules28114261). In the book `barranco2023`.
2. Renwei Xu, Peng Zhang, Hai Wang, Xu Chen, Jie Xiong, Jinpeng Su, Peng Chen and Zhicheng Zhang, "Structure and Properties of a Metallocene Polypropylene Resin with Low Melting Temperature for Melt Spinning Fiber Application", *Polymers* 2019, 11(4), 729. doi:[10.3390/polym11040729](https://doi.org/10.3390/polym11040729). In the book `xu2019`.
3. Xiong Wang, Dong Wu, Xuemei Mu, Wenqian Kang, Guangquan Li, Anping Huang and Yuan Xie, "Porous Organic Polymers-Supported Zeigler-Natta Catalysts for Preparing Highly Isotactic Polypropylene with Broad Molecular Weight Distribution", *Polymers* 2023, 15(3), 555. doi:[10.3390/polym15030555](https://doi.org/10.3390/polym15030555). In the book `wang2023`.

## What was measured

The authors dissolved samples of polypropylene and took the magnetic spectrum of their carbon atoms. The areas of the lines give the shares of pieces of three units (mm, mr, rr) and of five units with all methyl groups on one side (mmmm). The melting point is the top of a peak in a curve of heat flow.

## Files

| File | What it holds |
| --- | --- |
| `extract/triads.csv` | nine samples of the first paper: Tables 1, 2 and 3. `family` is L or H, for the two catalysts of the paper (short and long chains). `filler` is the share of silica in the sample in percent of the mass. `dispersity` is empty where the paper has none. The four shares are in percent, `melting` is in °C |
| `extract/others.csv` | three samples of the second paper and five of the third. `catalyst` is "one site" for a metallocene and "surface" for a solid catalyst of the older kind. `mmmm` is in percent and empty where the paper has none |

## Two typings

`extract/` and `typed-again/` were typed from the text of the pages, by a program that reads text, and `fetch.py` compared both with the tables of the pages. No person has compared the tables with the source yet.

## Uncertainty

- No paper gives an uncertainty for a share. The shares mm, mr and rr of one sample add to between 99.2 and 100.0, so an error of a few tenths is likely.
- The melting points of the three papers were not measured in the same way. In the first paper it is the first melting of a pressed film, in the second the melting of a powder.
