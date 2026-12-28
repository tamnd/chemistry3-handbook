# Citation

"Greenhouse gas reporting: conversion factors", the flat files of four editions, by the government of the United Kingdom (Department for Energy Security and Net Zero, and its forerunner for the edition of 2020). We downloaded the files on 2026-12-27.

| Edition | Page | Hash of the file (SHA-256) |
| --- | --- | --- |
| 2020 | <https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2020> | `c47a39ecac3e7876b80d99e59b05b402bba068277d849ab53c522a3196d38146` |
| 2024 | <https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2024> | `1b063892ad1f00c5bc73029c016e54bc4c3050a71219202b545f8aea2f9f75c4` |
| 2025 | <https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2025> | `8bfdb45b81ec4a88e3bdf4584637330f62e6bd09ce1940e654c5d7b7f736de94` |
| 2026, revised | <https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2026> | `a9a455ab396dae226d510c7be6233748416d490c41a5d20f3dc7a0c45feecd5e` |

The meaning of the rows comes from the "2025 Government Greenhouse Gas Conversion Factors for Company Reporting: Methodology paper". The book references are `ukfactors2025`, `ukfactors2026` and `ukmethod2025` in `refs/`.

## Files

| File | What it holds |
| --- | --- |
| `extract/factors-2025.csv` | 36 rows of the edition of 2025. `id`: the ID of the source. `name` and `counted`: our short words. `unit`: what one is counted. `kg_co2e`: kilograms of carbon dioxide equivalent for one unit. `words_of_the_source`: the row in the words of the source. The source gives materials for one tonne, and we print them for one kilogram |
| `extract/editions.csv` | eight factors in the four editions, in the same units |

`fetch.py` makes both tables from the four files, compares them, and computes the numbers of T3 Chapter 10 again.

## What the factors count

Factors for new materials run from the raw material to the shop. The use of the thing and its end are not in them. Carbon dioxide from plants that grew and rotted or burned is left out. The factors for burning and for recycling count only the way to the plant, so they cannot say which end of a thing is the better one. The factor of electricity is the average of the stations; the loss on the grid and the making of the fuel stand in rows of their own.

The lorry is not in `editions.csv`. The edition of 2026 counts cooled lorries in another row, so the two rows do not mean the same.

## Uncertainty

The source gives no error for a factor. It says that the factors are estimates for the case that nobody has better data. Many of its own sources are not open. The factor for clothing is the same number in all four editions, and it goes back to one study of 2009.

An AI agent of this project made the two tables with the program. No person has compared them with the source.
