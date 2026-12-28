---
title: Tables
---

Eight tables that several chapters share. The numbers are those of the chapters, and each table says where it comes from. A cell from a record has as many digits as the record prints. That is not always how well it is known.

## A. Cells {#sec:m2-table-cells}

The last two columns are densities in g/cm³. The first of them is computed from the cell and the molar mass (@eq:cub-density). The second one is measured. Its numbers are from the pages of a handbook of minerals, which @sec:from-the-cell-to-the-scale names.

| Solid | Record | Cell, pm | $Z_\mathrm{f}$ | From the cell | Measured |
| :------------ | :------- | :--------------------- | ---: | ----------: | --------: |
| NaCl | 9003308 | 564.01 | 4 | 2.164 | 2.168 |
| KCl | 9003112 | 628.79 | 4 | 1.992 | 1.993 |
| CsCl | 9008789 | 412.3 | 1 | 3.989 | |
| CaF₂ | 2300449 | 546.32 | 4 | 3.180 | |
| ZnS, sphalerite | 9000107 | 540.93 | 4 | 4.089 | |
| TiO₂, rutile | 9004141 | 459.3; 295.9 | 2 | 4.249 | 4.23 |
| SiO₂, quartz | 1526860 | 490.19; 539.88 | 3 | 2.664 | |
| Fe₃O₄ | 9000926 | 839.58 | 8 | 5.197 | 5.175 |
| Cu | 5000216 | 361.5 | 4 | 8.935 | 8.95 |
| Si | 9011998 | 543.09 | 8 | 2.329 | |
| C, diamond | 9011997 | 356.70 | 8 | 3.516 | 3.511 |
| sucrose | 3500015 | 778.9; 874.3; 1088.3; 102.76° | 2 | 1.573 | |

## B. Balls and holes {#sec:m2-table-packing}

All of these follow from geometry (@sec:ccp-equally-dense, @der:hol-sizes).

| Arrangement | Neighbours | Filled share |
| :------------------------ | --: | --: |
| simple cube | 6 | 0.5236 |
| body-centred cube | 8 | 0.6802 |
| cubic, hexagonal and every other close packing | 12 | 0.7405 |
| diamond | 4 | 0.3401 |

The largest guest is the radius of the ball that just fits, as a share of the radius $r$ of the big balls.

| Hole | Balls around | Largest guest | Holes for each ball |
| :-------------------- | -----------: | ------------: | :--------------------- |
| in a flat triangle | 3 | 0.155 | |
| small, tetrahedral | 4 | 0.225 | 2 |
| large, octahedral | 6 | 0.414 | 1 |
| middle of a cube | 8 | 0.732 | 1, in the simple cube |

## C. Radii of ions {#sec:m2-table-radii}

In pm, with the number of neighbours in brackets. The values are Shannon's, as two open tables print them [@shannonpymatgen2023; @shannoncompiled2026]. We did not open the paper of 1976.

| Charge | Ions |
| :---- | :------------------------------------------------------------ |
| +1 | Li 59 (4), 76 (6); Na 102 (6); K 138 (6); Rb 152 (6); Cs 167 (6); Ag 100 (4), 115 (6) |
| +2 | Mg 57 (4), 72 (6), 89 (8); Ca 100 (6), 112 (8), 134 (12); Sr 118 (6), 144 (12); Ba 161 (12); Zn 60 (4), 74 (6); Cd 78 (4), 95 (6) |
| +4 | Si 40 (6); Ge 53 (6); Ti 60.5 (6); Sn 69 (6); Zr 72 (6); Ce 87 (6) |
| −2 | O 136 (3), 138 (4), 140 (6), 142 (8); S 184 (6) |
| −1 | F 130 (3), 131 (4), 133 (6); Cl 181 (6); Br 196 (6); I 220 (6) |

A sum of two radii misses the measured distance by about one percent when the ions are small and hard. In silver iodide it misses by 12 percent, and that is a sign of shared electrons (@lab:hol-radii-or-not).

## D. Gaps and colours {#sec:m2-table-gaps}

Near room temperature [@strehlow1973]. The edge is $1240/E_\mathrm{g}$ (@eq:mse-edge).

| Solid | Gap, eV | Edge, nm | Looks |
| :---------------- | --: | --: | :-------------------- |
| Ge | 0.665 | 1865 | grey, shiny |
| Si | 1.12 | 1107 | grey, shiny |
| CdSe | 1.72 | 721 | at the edge of red |
| GaP | 2.22 | 559 | orange |
| ZnTe | 2.25 | 551 | red |
| CdS | 2.42 | 512 | yellow |
| ZnSe | 2.67 | 464 | yellow |
| GaN | 3.39 | 366 | colourless |
| ZnS, zinc blende | 3.54 | 350 | white |
| C, diamond | 5.47 | 227 | colourless |
| NaCl | 8.97 | 138 | colourless |

## E. Salt in numbers {#sec:m2-table-salt}

What the chapters found about one solid.

| Quantity | Value | Where |
| :-------------------------------- | :-------------------- | :-------------------- |
| edge of the cell, 25 °C | 564.01 pm | @sec:from-the-cell-to-the-scale |
| sodium to chloride | 282.0 pm | @sec:places-as-shares |
| line 200 for rays of 154.06 pm | 31.70° | @sec:pdr-where-n-went |
| pull of the charges | −861 kJ/mol | @sec:hld-balance |
| push, pull of the clouds, motion | +108, −24, +6 kJ/mol | @sec:hld-balance |
| sum, and the ladder of heats | −772 and −787 kJ/mol | @sec:hld-balance |
| gap | 8.97 eV | @sec:m2-table-gaps |
| one pair of empty places | 2.12 eV or 205 kJ/mol | @eq:vac-share |

| Temperature | Share of empty sodium places in pure salt |
| :-------------------- | :-------------------- |
| 298 K | $2.6 \times 10^{-17}$ |
| 500 K | $4.6 \times 10^{-10}$ |
| 800 K | $4.7 \times 10^{-6}$ |
| 1000 K | $1.0 \times 10^{-4}$ |
| 1074 K, salt melts | $2.4 \times 10^{-4}$ |

The shares are computed with the entropy of the neighbours. A crystal from a shop has far more empty places in the cold, because of its foreign ions (@sec:vac-two-slopes).

## F. Perovskites and spinels {#sec:m2-table-frames}

| Solid | Record | Cell, pm | What to remember |
| :---------------- | :------- | :------------------------ | :-------------------------------- |
| ReO₃ | 1010031 | 373.4 | the frame alone |
| SrTiO₃ | 9006864 | 390.53 | links of 180°, $t_\mathrm{G} = 1.002$ |
| CaTiO₃ | 1567488 | 537.89; 543.61; 763.88 | links of 156°, $t_\mathrm{G} = 0.966$ |
| BaTiO₃ | 1513252 | 399.05; 404.12 | titanium off its middle, $t_\mathrm{G} = 1.062$ |
| MgAl₂O₄ | 9002044 | 808.36 | 191.4 pm in the small place, 193.1 pm in the large one |
| Fe₃O₄ | 9000926 | 839.58 | 188.6 and 206.0 pm; the small place holds $\ce{Fe^3+}$ only |

Above its Curie temperature a spinel no longer pulls like a magnet. These four numbers are from a table in an encyclopedia [@wikipediacurietemperature2026].

| Spinel | Curie temperature, K |
| :---------------- | --: |
| Fe₃O₄, NiFe₂O₄ | 858 |
| CuFe₂O₄ | 728 |
| MgFe₂O₄ | 713 |
| MnFe₂O₄ | 573 |

## G. Solids that change {#sec:m2-table-changes}

| Solid | From, on warming | To | Near, °C | What it does |
| :------------- | :-------------- | :------------- | --------: | :---------------------------- |
| quartz | low form | high form | 573 | a turn; 0.45 percent longer at the change |
| tin | grey | white | 13 | a break; grey tin needs 26 percent more room |
| zirconia | monoclinic | tetragonal | 1170 | a shift; the cold form needs 5 percent more room |
| zirconia | tetragonal | cubic | 2370 | a small shift |
| barium titanate | tetragonal | cubic | 120 | titanium goes to the middle, on average |
| sulfur | orthorhombic | monoclinic | 95.5 | the rings of eight stay whole and stack in another way |
| silica | quartz | tridymite | 870 | a break, and it waits very long |

The sources and the exact words are in @sec:flp-two-solids and in the sections of Chapter 14 on each solid. The numbers for one solid can differ by some tens of degrees from book to book, because impure samples and slow changes shift them.

## H. Ions that walk {#sec:m2-table-walk}

The hill is the energy that an ion needs for one hop. The number of hops is computed for 300 K, with $10^{13}$ tries in a second (@eq:hop-rate).

| Solid | Who walks | Hill, eV | Hops in 1 s | From |
| :------------------- | :------------------ | --------: | -----------: | :------------------------ |
| salt | an empty sodium place | 0.80 | 0.36 | [@dreyfus1962] |
| zirconia, between two Zr | an empty oxide place | 0.71 | 12 | computed [@good2011] |
| beta-alumina | $\ce{Na+}$ | 0.16 | 2 × 10¹⁰ | [@fielder1974] |
| a rubidium silver iodide | $\ce{Ag+}$ | 0.11 | 1.4 × 10¹¹ | [@arzigian1980] |

| Solid or liquid | At | Conductivity, S/m |
| :------------------------------ | :------------- | ------------------: |
| salt with few foreign ions, computed | 1000 K | 0.016 |
| zirconia with yttrium, computed | 1000 K | 0.5 |
| beta-alumina, along its layers | 25 °C | 2 |
| sea water | in a room | 5 |
| silver iodide, hot form | 420 K | 100 |
| silver, the metal | 20 °C | 6.3 × 10⁷ |

A hill and a conductivity are two things. In salt few places are empty, and so it conducts badly even when each empty place hops often. The sources of the second table are at @fig:hop-ruler.
