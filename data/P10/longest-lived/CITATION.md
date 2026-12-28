# Citation

International Atomic Energy Agency, Nuclear Data Section, *Live Chart of Nuclides*, data service, <https://www-nds.iaea.org/relnsd/vcharthtml/api_v0_guide.html>. Read on 2026-12-28. In the book: `iaealivechart2026`.

## Files

| File | What it holds |
| --- | --- |
| `extract/longest.csv` | for each element from 90 to 118 the ground state with the longest half-life that the service gives, in its own unit and in seconds, and the date that the service puts on its row |
| `extract/flerovium.csv` | the seven isotopes of flerovium with their half-lives and the uncertainty in the last digits |
| `extract/far-end.csv` | all known isotopes of the elements from 100 to 118, with the half-life in seconds. A few have no half-life |
| `extract/outline.csv` | for each element from 1 to 118 the smallest and the largest number of neutrons in the service, for the small picture of the whole chart |

## Uncertainty

- From element 104 on many half-lives rest on a few atoms. The range of flerovium-290 goes from 10 to 110 s.
- Only ground states are in the table. Some nuclei have an excited state that lives longer.
- "Longest" means the longest that is known. A new isotope can change a row.
