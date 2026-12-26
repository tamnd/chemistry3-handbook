# Citation

Made for Chemistry 3.0, P6, Chapter 11, in December 2026. No other source has these numbers, and *nothing here is measured*. The densities of the liquid are from the NIST Chemistry WebBook, <https://webbook.nist.gov/chemistry/fluid/>.

`raw/count.c` holds the whole method in one page. Its head says how to start it, and the head of `fetch.py` has the calls.

- **Atoms.** 500 atoms of argon in a box whose sides lead back into each other. Each pair has the smooth pair curve of P6, Chapter 10, with the zero at 0.3486 nm and the depth of 118 K times $k$. This curve was fitted to the second virial coefficient of the gas (`data/P6/argon-second-virial`), so nothing of a liquid was put in. The atoms move by the laws of mechanics in steps of 0.008 ps, and now and then an atom gets a new speed that belongs to the temperature. The energies and distances of every tenth step are kept.
- **Densities.** The liquid from 100 to 140 K has the density of liquid argon beside its vapour in the NIST Chemistry WebBook (`nistgas2026`). At 85 K it has 21.25 atoms in 1 nm³, as in `data/P6/liquid-argon-85k`. The places at the start are those of a crystal. At 85 K this crystal did not melt by itself, so this run has its first 5000 steps at 300 K and is cooled then. The crystal at 50 K has 25.0 atoms in 1 nm³ and the gas at 150 K has 0.2: our own choice.
- **Beads.** Round beads of 6 mm in one layer. A program moves one bead after another by a random step of up to 3 mm in each direction, and takes the step back if two beads overlap. Five trays of 120 by 120 mm have walls and 200 beads. Three trays have sides that lead back into each other: 60 and 200 beads on 120 by 120 mm, and 300 beads on 113 by 113 mm.

## Files

| File | What it holds |
| --- | --- |
| `extract/argon.csv` | the eight states: temperature, density, seed, energy of the pairs for each atom over $k$ |
| `extract/argon-g.csv` | $g(r)$ of the eight states in shells of 0.01 nm, by the middle of the shell |
| `extract/argon-places.csv` | the places of the 500 atoms at the end, for the crystal, the liquid at 100 K and the gas |
| `extract/beads-g.csv` | $g(r)$ of the three trays without walls, in rings of 0.25 mm |
| `extract/beads-places.csv` | one picture of each tray, and five of the tray with walls (`walls-1` to `walls-5`) |

## Uncertainty

- `fetch.py --check` computes the energy a second time from $g(r)$, and for three states a third time from the places. The first two agree within 0.3 %.
- The model is not argon. At 85 K its first peak stands at 0.376 nm, and the measured one at 0.364 nm. Its energy is −756 K for each atom, and the table of NIST gives −700 K. At 100 K it is −698 K against −632 K. A pair curve that was fitted to a gas is not the full truth for a liquid.
- The pair energy is cut at 1.4 nm (or at half of the box) for the forces. The energy has a term for the rest.
- 500 atoms are few. At 85 K a second run with another seed gave −756.1 K in place of −755.7 K, with the same curve. The other states have one run each.
