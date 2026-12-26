---
title: Tables
---

These are the numbers that come back in more than one chapter. Each table names its source and the place that explains it. If another book gives you another number, look first at its unit, and then at its zero.

## A. Water and steam {#sec:t1-table-steam}

Water at the edge between liquid and steam (@sec:enf-steam-table). The enthalpy $h$ and the latent heat are in kJ/kg, and liquid water at 0 °C has nearly zero. Our program computed the numbers with the formulas of [@iapws2012].

| $T$, °C | Pressure of the steam, kPa | $h$ of the liquid | Latent heat | $h$ of the steam |
| ---: | ---: | ---: | ---: | ---: |
| 15 | 1.7 | 63.0 | 2465.4 | 2528.4 |
| 20 | 2.3 | 83.9 | 2453.5 | 2537.5 |
| 40 | 7.4 | 167.5 | 2406.0 | 2573.5 |
| 60 | 19.9 | 251.2 | 2357.7 | 2608.8 |
| 80 | 47.4 | 334.9 | 2308.1 | 2643.0 |
| 100 | 101.4 | 419.1 | 2256.5 | 2675.6 |
| 120 | 198.7 | 503.8 | 2202.1 | 2705.9 |
| 150 | 476.1 | 632.3 | 2113.7 | 2745.9 |
| 180 | 1003 | 763.2 | 2014.0 | 2777.2 |

Below 100 °C an account needs the pressure of the vapour in smaller steps (@sec:vap-pressure-table). It is from the same formulas.

| Temperature, °C | $p^*$, kPa | Temperature, °C | $p^*$, kPa |
| ---: | ---: | ---: | ---: |
| 0 | 0.61 | 40 | 7.38 |
| 5 | 0.87 | 50 | 12.35 |
| 10 | 1.23 | 60 | 19.95 |
| 15 | 1.71 | 70 | 31.20 |
| 20 | 2.34 | 80 | 47.41 |
| 25 | 3.17 | 90 | 70.18 |
| 30 | 4.25 | 100 | 101.4 |
| 35 | 5.63 | 120 | 198.7 |

## B. Dry air {#sec:t1-table-air}

One mole of dry air has 28.97 g. The shares by moles are from [@nasaearthfacts2026], and @sec:ucf-change-a-table turns them into shares by mass. Damp air has some water in it too, so look at @sec:t1-table-steam for the most that it can hold.

| Gas | In 100 mol, mol | Molar mass, g/mol | Mass, g | Share by mass, percent |
| --- | ---: | ---: | ---: | ---: |
| \ce{N2} | 78.08 | 28.014 | 2187.3 | 75.5 |
| \ce{O2} | 20.95 | 31.998 | 670.4 | 23.1 |
| \ce{Ar} | 0.93 | 39.95 | 37.2 | 1.3 |
| \ce{CO2} | 0.04 | 44.009 | 1.8 | 0.1 |
| *sum* | 100.00 | | 2896.6 | 100.0 |

## C. Heat of reactions and of hot gases {#sec:t1-table-heats}

Heats of formation at 25 °C, from [@linstrom2026]. The elements in their usual form have zero (@sec:enr-sea-level).

| Substance | $\ce{CH4}$ | $\ce{CO2}$ | $\ce{H2O}$, gas | $\ce{NH3}$ |
| ------------------ | ---: | ---: | ---: | ---: |
| kJ/mol | −74.87 | −393.52 | −241.83 | −45.90 |

Then the heat that warms one mole of a hot gas, computed from [@nistheats2026].

| Warming of one mole from 25 °C, kJ | 100 °C | 150 °C | 200 °C | 500 °C | 1000 °C | 1500 °C | 2000 °C |
| ------------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| carbon dioxide | 2.91 | 4.97 | 7.12 | 21.4 | 48.6 | 77.8 | 108.0 |
| water, vapour | 2.53 | 4.25 | 5.98 | 17.0 | 37.7 | 61.4 | 87.0 |
| oxygen | 2.22 | 3.73 | 5.25 | 14.9 | 32.4 | 50.7 | 69.6 |
| nitrogen | 2.19 | 3.65 | 5.12 | 14.2 | 30.6 | 48.0 | 66.0 |

## D. Real gases and liquid gas {#sec:t1-table-gases}

The factor $Z$ at 25 °C says how far a gas is from $pV = nRT$ [@nistgasesz2026] (@sec:vap-meet-z).

| Whole pressure, bar | Methane | Nitrogen | Hydrogen |
| ---: | ---: | ---: | ---: |
| 1 | 0.998 | 1.000 | 1.001 |
| 10 | 0.983 | 0.998 | 1.006 |
| 50 | 0.918 | 0.996 | 1.030 |
| 100 | 0.852 | 1.004 | 1.060 |
| 200 | 0.824 | 1.056 | 1.123 |
| 300 | 0.913 | 1.142 | 1.188 |

The vapour pressures of the gases in a camping cartridge are from [@nistvapour2026] (@sec:fls-who-leaves).

| Temperature, °C | Propane $p^*$, bar | Isobutane $p^*$, bar | Butane $p^*$, bar |
| ---: | ---: | ---: | ---: |
| −20 | 2.45 | 0.725 | 0.452 |
| −10 | 3.45 | 1.08 | 0.696 |
| 0 | 4.74 | 1.57 | 1.03 |
| 10 | 6.37 | 2.21 | 1.48 |
| 20 | 8.36 | 3.02 | 2.08 |
| 30 | 10.8 | 4.05 | 2.83 |
| 40 | 13.7 | 5.31 | 3.78 |

## E. The loop of ammonia {#sec:t1-table-loop}

A model for each 100 mol of fresh gas with 1 % of argon. In one pass a fixed part of the gas reacts, and the table shows what the size of the purge does (@sec:rec-six-plants).

| Argon in the purge, percent | Purge, mol | Ammonia, mol | Recycle, mol | Used by the plant, percent | Argon before the reactor, percent |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 50 | 25.0 | 154 | 50.5 | 1.6 |
| 5 | 20 | 40.0 | 317 | 80.8 | 4.0 |
| 10 | 10 | 45.0 | 390 | 90.9 | 8.2 |
| 15 | 6.67 | 46.7 | 433 | 94.3 | 12.4 |
| 20 | 5.0 | 47.5 | 470 | 96.0 | 16.7 |
| 25 | 4.0 | 48.0 | 508 | 97.0 | 21.1 |

## F. Air for a flame {#sec:t1-table-flue}

Methane burns completely with dry air. From the oxygen in the dry gas of the chimney you find the air that was too much (@sec:rxb-backwards).

| Oxygen in the dry gas, % | 0 | 2 | 3 | 4 | 6 | 8 |
| ------------------ | ---: | ---: | ---: | ---: | ---: | ---: |
| excess air, % | 0 | 9.4 | 14.9 | 21.1 | 35.8 | 55.1 |

## G. The syrup {#sec:t1-table-syrup}

The evaporator of the sugar mill, for one hour. The numbers are those of our model (@sec:mbl-syrup, @sec:enf-evaporator).

| Stream | Mass, kg | Sugar, percent | Temperature, °C |
| ------------------ | ---: | ---: | ---: |
| juice in | 1000 | 15.0 | 80 |
| syrup out | 230.8 | 65.0 | 100 |
| steam out | 769.2 | 0 | 100 |

The juice needs 3.8 kJ for each kilogram and kelvin.
