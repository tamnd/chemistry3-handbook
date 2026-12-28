# Citation

International Atomic Energy Agency, Nuclear Data Section, *Live Chart of Nuclides*, data service, <https://www-nds.iaea.org/relnsd/vcharthtml/api_v0_guide.html>. Rows of 37 ground states and of one level, read on 2026-12-28. In the references of the book it is `iaealivechart2026`.

Laboratoire National Henri Becquerel, *Table of Radionuclides*, file of molybdenum-99, <https://www.lnhb.fr/home/nuclear-data/nuclear-data-table/>. One number, the share of 0.876 of the decays that lead to technetium-99m. In the references of the book it is `lnhb`.

## Files

| File | What it holds |
| --- | --- |
| `extract/nuclides.csv` | the neutron and 36 nuclides: protons, neutrons, energy of the level, spin, half-life, first way of decay with its share, share in the natural element, atomic mass; and technetium-99m as a level. The text of each cell is that of the service. |
| `extract/day.csv` | computed: mother and daughter for 24 hours after a wash, in percent of the molybdenum at the start |
| `extract/week.csv` | computed: five mornings with a wash at eight each day, and the logbook in which one wash comes six hours late. The logbook is invented. |
| `extract/energies.csv` | computed: the energy of nine sums of the chapter from the masses, in MeV |

The ways of decay have the short names of the service: A alpha, B- beta, 2B- two beta particles, EC capture of an electron, B+ positron, IT gamma or an electron of the shell. The atomic mass is in millionths of the atomic mass unit. For technetium-99m the mass of the ground state stands there. A spin in brackets is not certain.

The service answers with the values of its day. Whoever runs `--get` later may get other last digits.

## Uncertainty

The column `unc` has the uncertainty of the half-life in its last digits, as the service prints it: `65.924` with `6` means 65.924 ± 0.006 hours. The share 0.876 is known less well than the two half-lives, and its uncertainty stands in the file of the Laboratoire National Henri Becquerel. The energies are known to a thousandth of a MeV or better.
