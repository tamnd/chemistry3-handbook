# Citation

International Atomic Energy Agency, Nuclear Data Section, *Live Chart of Nuclides*, data service, <https://www-nds.iaea.org/relnsd/vcharthtml/api_v0_guide.html>. Rows of ground states and of two levels, read on 2026-12-28. In the references of the book it is `iaealivechart2026`.

## Files

| File | What it holds |
| --- | --- |
| `extract/nuclides.csv` | 28 nuclides and lead-206: protons, neutrons, energy of the level, half-life, ways of decay with their shares, share in the natural element, atomic mass. The text of each cell is that of the service. |
| `extract/computed.csv` | computed by `fetch.py`: decay constant, mean life, decays per second in one gram, atoms behind 1 Bq |

The ways of decay have the short names of the service: A alpha, B- beta, EC capture of an electron, B+ positron, IT gamma or an electron of the shell, SF splitting. The atomic mass is in millionths of the atomic mass unit. For the two excited nuclei the mass of the ground state stands there, and `computed.csv` adds the energy of the level.

The service gives the half-life also in seconds. For the years it takes 31,556,926 s, and we take 365.25 days, which is 31,557,600 s. The difference is two in a hundred thousand.

The service answers with the values of its day. Whoever runs `--get` later may get other last digits.

## Uncertainty

The column `unc` has the uncertainty of the half-life in its last digits, as the service prints it: `3.8222` with `9` means 3.8222 ± 0.0009 days, and `5700` with `30` means 5700 ± 30 years. The half-life of flerovium-289 comes from a few atoms and has an uncertainty of about a third. The computed columns have the same relative uncertainty as the half-life, because the masses are known much better.
