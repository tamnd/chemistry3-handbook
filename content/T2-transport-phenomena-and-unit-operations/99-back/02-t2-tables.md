---
title: Tables
---

These are the numbers that come back in more than one chapter. Each table names its source and the place that explains it. If another book gives you another number, look first at its unit, and then at its temperature.

## A. Three fluids {#sec:t2-table-fluids}

Water, air and a syrup with 60 percent of sugar, at 20 °C and 1 bar. All chapters compute with these rounded numbers. The notes of Chapters 2 and 3 say where they come from. $\mathrm{Pr}$ is explained in @sec:cnv-races.

| Fluid | Density, kg/m³ | $\eta$, mPa s | $c_p$, kJ/(kg K) | $\lambda$, W/(m K) | $\mathrm{Pr}$ |
| ---------------- | ---: | ---: | ---: | ---: | ---: |
| water | 998 | 1.00 | 4.18 | 0.60 | 7.0 |
| air | 1.20 | 0.018 | 1.006 | 0.026 | 0.71 |
| syrup | 1286 | 58.5 | | | |

The viscosity falls when a liquid gets warm (@sec:vsc-warm). The numbers are in mPa s, for water from [@iapws2011] and for the syrup from [@nbs440]. An older set from the same laboratory has 56.5 for the syrup at 20 °C, and the 58.5 above lies between the two.

| Temperature, °C | 0 | 10 | 20 | 30 | 40 |
| ------------------------ | ---: | ---: | ---: | ---: | ---: |
| water | 1.79 | 1.31 | 1.00 | 0.80 | 0.65 |
| syrup, 60 percent of sugar | 237 | 112 | 58.9 | 34.1 | 21.2 |

## B. How well a thing conducts heat {#sec:t2-table-solids}

The thermal conductivity $\lambda$ (@sec:cdc-conductivity) and the thermal diffusivity $a$ (@def:cdc-thermal-diffusivity), near 20 °C. The first says how much heat goes through a wall, and the second how fast a wall gets warm. Both are rounded from collections [@wikipediathermalconductivities2026; @wikipediathermaldiffusivity2026]. An empty place means that this book did not need the number. The two collections did not measure the same samples. So the air has 19 here, while Table C has 21, which comes from the numbers of Table A.

| Material | $\lambda$, W/(m K) | $a$, 10⁻⁶ m²/s |
| ------------------------ | ---: | ---: |
| still air | 0.026 | 19 |
| mineral wool | 0.04 | |
| dry cloth | 0.05 | |
| wood, across the grain | 0.15 | 0.08 |
| still water | 0.60 | 0.14 |
| brick | 0.7 | 0.5 |
| window glass | 1.0 | 0.34 |
| stainless steel | 16 | 4 |
| aluminium | 235 | 97 |
| copper | 400 | |

## C. The clock {#sec:t2-table-clock}

How long molecules need for a way $L$ when nothing carries them, from $t_L = L^2/2D$ (@sec:stw-clock). At 25 °C sugar in water has $D$ = 5.2 × 10⁻¹⁰ m²/s [@bionumbers2026], and water vapour in air has 2.5 × 10⁻⁵ m²/s [@marreromason1972].

| Way | Sugar in water | Vapour in air |
| ------------------------ | ---: | ---: |
| 1 µm, a bacterium | 1 ms | 20 ns |
| 10 µm, a cell | 0.1 s | 2 µs |
| 0.1 mm, a sheet of paper | 10 s | 0.2 ms |
| 1 mm, a grain of sugar | 16 min | 0.02 s |
| 1 cm, a finger | 27 h | 2 s |
| 10 cm, a cup | 111 days | 200 s |
| 1 m, a tank | 30 years | 5.6 h |

The same clock runs for heat and for momentum. You put another number in the place of $D$ (@sec:mfx-three-cards). The numbers are in 10⁻⁶ m²/s, at 20 °C.

| What spreads | The number | In air | In water |
| ------------------ | ---------------- | ---: | ---: |
| momentum | $\eta/\rho$ | 15 | 1.0 |
| heat | $a = \lambda/\rho c_p$ | 21 | 0.14 |
| molecules | $D$ | 24, water vapour | 0.002, oxygen |

## D. Flow in a pipe {#sec:t2-table-pipe}

| Reynolds number of a pipe | The flow | What to use |
| ------------------------ | -------------------------------- | ---------------------------- |
| below about 2100 | laminar | $f = 64/\mathrm{Re}$ |
| 2100 to 4000 | now the one, now the other | no safe number |
| above about 4000 | turbulent | the chart (@sec:pum-chart) |
| above 10,000 | turbulent, for heat | $\mathrm{Nu} = 0.023\,\mathrm{Re}^{0.8}\,\mathrm{Pr}^{1/3}$ (@eq:cnv-pipe) |

The friction factor of a smooth pipe falls slowly, and that of a rough one stops at a lowest value (@sec:pum-rough-wall).

| $\mathrm{Re}$ | 10⁴ | 10⁵ | 10⁶ | 10⁷ |
| ------------------------ | ---: | ---: | ---: | ---: |
| $f$ of a smooth pipe | 0.0309 | 0.0180 | 0.0116 | 0.0081 |

| Wall | Bumps $k_\mathrm{s}$, mm [@epanet2020] | Lowest $f$ in a pipe of 100 mm |
| ------------------------ | ---: | ---: |
| plastic, drawn tube | 0.0015 | 0.009 |
| steel | 0.046 | 0.016 |
| iron with a coat of zinc | 0.15 | 0.022 |
| cast iron | 0.26 | 0.025 |
| concrete | 0.3 to 3 | 0.026 to 0.057 |

## E. Heat through a wall {#sec:t2-table-heat}

What one side gives, and what a whole wall lets through. The air of a room is our round number. The other three values of $h$ are of @sec:cnv-four-values and @sec:cnv-correlation, and the overall coefficients $U$ are of @sec:hxr-ladder. They are examples. Another speed gives another number.

| One side | $h$, W/(m² K) |
| ------------------------------------------------ | ---: |
| air of a room at a wall | 10 |
| air in a pipe of 25 mm, $\mathrm{Re}$ = 20,000 | 58 |
| water at rest at a warm pipe | 570 |
| water in the same pipe at 0.8 m/s | 2900 |

| Both sides | $U$, W/(m² K) |
| ------------------------------------------------ | ---: |
| air and air | 8 |
| water and air | 11 |
| water and water, slow | 400 |
| milk and milk between thin plates | 5000 |

## F. What a column costs {#sec:t2-table-column}

The column of the book: half and half at the feed, 95 percent at the top, 5 percent at the bottom, $\alpha$ = 2.5. All numbers are computed (@sec:dst-between).

| Reflux ratio $R$, where the least is 1.10 | 1.15 | 1.5 | 2 | 3 | 5 | all goes back |
| -------------------------------- | ---: | ---: | ---: | ---: | ---: | ---: |
| stages | 20.2 | 12.7 | 10.4 | 8.8 | 7.8 | 6.4 |

What makes it dear is the difference between the two substances, more than the purity (@sec:dst-close). The heat is for one mole of feed, at one and a half times the least reflux ratio.

| Relative volatility $\alpha$ | 1.05 | 1.2 | 1.5 | 2.5 | 5 |
| -------------------------------- | ---: | ---: | ---: | ---: | ---: |
| fewest stages | 121 | 32 | 14.5 | 6.4 | 3.7 |
| least reflux ratio | 36 | 8.9 | 3.5 | 1.10 | 0.35 |
| heat, kJ/mol | 880 | 230 | 100 | 42 | 24 |

## G. How well water holds a gas {#sec:t2-table-gases}

The ratio $s$ is the concentration in the water divided by the one in the air beside it, at 25 °C and at rest [@sander2023]. The last column says how much of the whole resistance is in the film of the water in one wash tower (@sec:abx-ten-gases-answer).

| Gas | $s$ | Share of the water film, percent |
| ------------------------ | ---: | ---: |
| nitrogen | 0.016 | 99.99 |
| oxygen | 0.032 | 99.98 |
| carbon dioxide | 0.84 | 99.6 |
| sulfur dioxide | 32 | 86 |
| ammonia | 1460 | 12 |

## H. The least work and the real work {#sec:t2-table-work}

What a separation needs at least, and what machines take (@sec:mbr-price-beside-least). The number for the sea is from [@gude2020], and those for carbon dioxide are from [@lizhang2024]. The column is our own model.

| Separation | At least | A machine takes |
| ------------------------------ | ---: | ------------------------------------ |
| 1 m³ of fresh water, half of the sea water taken | 1.0 kWh | 3 kWh electricity |
| 1 t of carbon dioxide from the gas of a chimney | 44 kWh | 150 to 200 kWh electricity and 600 to 620 kWh heat |
| 1 t of carbon dioxide from the air, with a bed | 126 kWh | 218 to 694 kWh electricity and 1400 to 2780 kWh heat |
| 1 mol of a mixture, half and half, in a column | 1.23 kJ | 42 kJ heat |

Heat and electricity are two different things, so do not add them.
