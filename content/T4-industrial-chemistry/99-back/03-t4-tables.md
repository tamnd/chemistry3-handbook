---
title: Tables
---

Nine tables that several chapters share. One program computes Tables A, B, C, D, G and H from the heats of formation and the entropies of one collection [@wagman1968]. In Table A the heat and the entropy of a reaction are fixed. In B, D and H the heat capacities of 25 °C are added, and in C and G heat capacities that change with the temperature, from the pages of the NIST Chemistry WebBook [@nistheats2026; @nistmethane2026; @nistcarbonmonoxide2026; @linstrom2026]. The gases are ideal in all of them, and no catalyst and no clock is in them. They say how far a reaction *can* go. A plant stops earlier.

## A. Nine reactions and where they turn {#sec:t4-table-turning}

At 25 °C and 1 bar, for the equation as it is written, all substances as gases. $T_1$ is $\Delta H^\circ/\Delta S^\circ$, the temperature at which $K = 1$ (@prop:rfm-turning).

| Reaction | $\Delta H^\circ$, kJ/mol | $\Delta S^\circ$, J/(K mol) | $T_1$, K | $T_1$, °C | Chapter |
| :--- | --: | --: | --: | --: | --: |
| $\ce{1/2 N2 + 3/2 H2 <=> NH3}$ | −46.1 | −99.4 | 464 | 191 | 4 |
| $\ce{CH4 + H2O <=> CO + 3H2}$ | +206.1 | +214.6 | 960 | 687 | 3 |
| $\ce{CO + H2O <=> CO2 + H2}$ | −41.2 | −42.1 | 979 | 705 | 3 |
| $\ce{2NO + O2 <=> 2NO2}$ | −114.1 | −146.5 | 779 | 506 | 5 |
| $\ce{SO2 + 1/2 O2 <=> SO3}$ | −98.9 | −94.0 | 1052 | 779 | 6 |
| $\ce{C2H6 <=> C2H4 + H2}$ | +136.9 | +120.6 | 1135 | 862 | 9 |
| $\ce{C2H4 <=> C2H2 + H2}$ | +174.5 | +112.1 | 1557 | 1284 | 9 |
| $\ce{CO + 2H2 <=> CH3OH}$ | −90.1 | −219.2 | 411 | 138 | 12 |
| $\ce{CO2 + 3H2 <=> CH3OH + H2O}$ | −49.0 | −177.2 | 276 | 3 | 12 |

A minus sign in the second column says that the reaction gives heat, and then it goes far *below* $T_1$. With a plus sign it goes far *above* it. The heat and the entropy are kept fixed here. With heat capacities that change with the temperature, all these places move. We have computed three of them: reforming reaches $K = 1$ at 619 °C, ethane at 794 °C, and the shift at 822 °C.

## B. Ammonia at equilibrium {#sec:t4-table-ammonia}

Percent of the molecules that are ammonia, from one part of nitrogen and three of hydrogen. Pressures in atm on the left, and in bar in the last two columns.

| °C | 10 atm | 30 atm | 50 atm | 100 atm | 200 bar | 300 bar |
| --: | --: | --: | --: | --: | --: | --: |
| 350 | 7.4 | 17.6 | 24.5 | 35.7 | 47.3 | 54.0 |
| 400 | 3.7 | 9.7 | 14.5 | 23.3 | 34.1 | 41.0 |
| 450 | 1.9 | 5.4 | 8.4 | 14.6 | 23.3 | 29.5 |
| 500 | 1.1 | 3.1 | 5.0 | 9.1 | 15.5 | 20.5 |
| 600 | 0.4 | 1.1 | 1.9 | 3.6 | 6.7 | 9.5 |

Measured in 1923, at 10, 30, 50 and 100 atm [@larson1923]: 3.85, 10.09, 15.11 and 24.91 at 400 °C; 2.04, 5.80, 9.17 and 16.35 at 450 °C; 1.20, 3.48, 5.58 and 10.40 at 500 °C. The model is a little too low everywhere, and Chapter 4 says why (@sec:hab-1923-compare).

## C. Synthesis gas from methane and steam {#sec:t4-table-synthesis-gas}

Share of the methane that has reacted at equilibrium. S/C is the number of steam molecules for each carbon atom. The last column has the constant of the shift.

| °C | 25 bar, S/C 2 | 25 bar, S/C 3 | 25 bar, S/C 4 | 1 bar, S/C 3 | $K$ of the shift |
| --: | --: | --: | --: | --: | --: |
| 750 | 0.45 | 0.56 | 0.65 | 0.99 | 1.3 |
| 800 | 0.57 | 0.69 | 0.77 | 1.00 | 1.1 |
| 850 | 0.69 | 0.80 | 0.87 | 1.00 | 0.91 |
| 900 | 0.80 | 0.89 | 0.94 | 1.00 | 0.78 |

In the cool boxes behind the furnace the shift goes far: $K$ is 21.1 at 350 °C and 236 at 200 °C.

## D. Sulfur dioxide and air {#sec:t4-table-trioxide}

Share of the sulfur dioxide that is trioxide at equilibrium, at 1 bar, from a gas with 10 percent of $\ce{SO2}$ and 11 percent of oxygen.

| °C | 400 | 450 | 500 | 550 | 600 | 650 | 700 |
| :--- | --: | --: | --: | --: | --: | --: | --: |
| share as $\ce{SO3}$ | 0.992 | 0.974 | 0.928 | 0.838 | 0.699 | 0.534 | 0.377 |

## E. What the world makes in a year {#sec:t4-table-world}

| Product | Million tonnes | Year | Source |
| :--- | --: | --: | :--- |
| lime | 424 | 2023 | [@usgslime2025] |
| sulfuric acid | 260 | 2022 | [@wikipediasulfuricacid2026] |
| ammonia | 240 | 2023 | [@wikipediaammoniaproduction2026] |
| phosphate rock | 240 | 2024 | [@usgsphosphate2025] |
| ethene | 233.9 | 2025 | [@wikipediaethylene2026] |
| chlorine | 112 | 2025 | [@wikipediachlorine2026] |
| hydrogen | over 100 | 2025 | [@wikipediahydrogenproduction2026] |
| methanol, used | 97 | 2024 | [@methanex2024] |
| sulfur | 85 | 2024 | [@usgssulfur2025] |
| soda ash | 73 | 2024 | [@usgssodaash2025] |
| potash, counted as $\ce{K2O}$ | 48 | 2024 | [@usgspotash2025] |
| PET | 31 | 2025 | [@wikipediapetplastic2026] |
| phenol, by the cumene process | 10.8 | 2022 | [@wikipediacumeneprocess2026] |
| ethanal | 0.44 | 2013 | [@wikipediaacetaldehyde2026] |

Take these numbers as rough ones. Another count has 185 million tonnes of ammonia [@schueth2026] and 162 million tonnes of ethene for 2020 [@meng2023]. The hydrogen for ammonia is inside the line for hydrogen, and the ammonia for nitric acid is inside the line for ammonia. So nobody should add the column up.

## F. One tonne {#sec:t4-table-one-tonne}

This table has a page of its own, @sec:t4-boxes.

## G. Ethane in the hot tube {#sec:t4-table-ethane}

Share of the ethane that is ethene at equilibrium at 2 bar, with no steam, half a mole or one mole of steam for each mole of ethane. The last column has the rate constant of Chapter 9 for the first step of the way (@sec:crk-clock).

| °C | no steam | 0.5 steam | 1 steam | $k$, 1/s |
| --: | --: | --: | --: | --: |
| 700 | 0.31 | 0.35 | 0.39 | 0.113 |
| 750 | 0.45 | 0.50 | 0.54 | 0.585 |
| 800 | 0.59 | 0.65 | 0.68 | 2.59 |
| 850 | 0.73 | 0.77 | 0.80 | 10.1 |
| 900 | 0.83 | 0.86 | 0.88 | 34.9 |

## H. Methanol by two ways {#sec:t4-table-methanol}

Share of the carbon that is methanol at equilibrium, from $\ce{CO + 2H2}$ and from $\ce{CO2 + 3H2}$.

| °C | bar | from CO | from CO₂ |
| --: | --: | --: | --: |
| 200 | 50 | 0.80 | 0.33 |
| 250 | 50 | 0.52 | 0.21 |
| 250 | 100 | 0.71 | 0.32 |
| 300 | 50 | 0.19 | 0.13 |
| 350 | 300 | 0.49 | 0.32 |

## I. What real plants need {#sec:t4-table-plants}

| Product | What | Range or value | Source |
| :--- | :--- | --: | :--- |
| ammonia | energy for a tonne | 27 to 36 GJ | [@schueth2026] |
| ammonia, a good plant of 1991 | energy for a tonne | 28 GJ | [@appl1997] |
| hydrogen from methane | carbon dioxide for a tonne | 6.6 to 9.3 t | [@wikipediahydrogenproduction2026] |
| hydrogen from water | electricity for a tonne | about 50 MWh | see @sec:rfm-water |
| ethene | carbon dioxide for a tonne | 1 to 1.6 t | [@wikipediasteamcracking2026] |
| caustic soda | electricity for a tonne | about 2500 kWh | [@wikipediachloralkali2026] |

The 28 GJ of the second line are all methane in our accounts, and then 1.54 t of carbon dioxide belong to one tonne of ammonia (@sec:hab-energy).
