# Citation

Made for Chemistry 3.0, Q2, Chapter 9, in December 2026. No other source has these numbers, and *nothing here is measured*.

`raw/run.py` holds the whole method in one page and makes all tables again in about one minute.

- **The balls.** 108 balls with the mass of argon in a box with a side of 1.7193 nm, so 21.25 balls in 1 nm³. This is the density of liquid argon at 85 K in `data/P6/liquid-argon-85k`, which is from `sullivan2025`, <https://doi.org/10.1021/acs.jpcb.5c05024>. The sides of the box lead back into each other, and each ball meets the nearest copy of each other ball.
- **The pair.** The smooth pair curve of P6, Chapter 10, with the zero at 0.3486 nm and the depth of 118 K times $k$. It was fitted to the second virial coefficient of the gas in the NIST Chemistry WebBook, <https://webbook.nist.gov/chemistry/fluid/>. It is cut at 0.8 nm, and a small straight term makes the energy and the force zero there.
- **The start.** The places of a crystal, three by three by three cells with four balls each. The speeds come from random numbers with a seed. Their mean is taken away, and they are scaled to 400 K.
- **The first run.** 1000 steps of 10 fs with the rule of Verlet, and nobody touches the balls. This is `first-run.csv`.
- **The quiet run.** After the first run the speeds are set back to 85 K every 0.5 ps, for 10 ps. Then the balls move alone for 20 ps. These 20 ps are the quiet run. It was made with two seeds.
- **Other steps.** From the start of the quiet run, 10 ps with nine steps from 1.25 to 100 fs, and 1 ps with a simpler rule.

## Files

| File | What it holds |
| --- | --- |
| `extract/first-run.csv` | the first run with the seed 1, every 0.1 ps: energy of the pairs, of the motion and the sum for the box, the temperature, and the order (1 on the places of the crystal, near 0 when the places are anywhere) |
| `extract/places.csv` | the places of the 108 balls at seven moments of the first run and at five moments of the quiet run |
| `extract/quiet.csv` | temperature and energy of the pairs in the two quiet runs, every 0.05 ps |
| `extract/quiet-runs.csv` | the means of the two runs and their spread |
| `extract/paths.csv` | the way of ball 0 in the two quiet runs, seen from one side |
| `extract/shells.csv` | how many pairs are in each shell of 0.01 nm, in 201 moments of each quiet run together |
| `extract/speeds.csv` | how many balls have a speed in each range, at the push and in 40 moments of the quiet run |
| `extract/steps.csv` | the error of the total energy for each ball: its spread over 10 ps for the rule of Verlet, and its growth over 1 ps for the simple rule |
| `extract/traces.csv` | the total energy for each ball against time, less its value at the start |
| `extract/there-and-back.csv` | all speeds are turned round after some time, and the balls go back: how far they are from the start then |
| `extract/pushes.csv` | seven pushes with three seeds each: the order and the temperature from 8 to 10 ps |

## Uncertainty

- `fetch.py --check` computes the energy again from the places and from the shells, with other code. The Go program `examples/Q2/balls` does the first run on its own.
- 108 balls are few, and 20 ps are short. The two quiet runs differ by 1.4 K and by 0.07 kJ/mol for each ball, more than chance within one run would give. The start still decides.
- After some picoseconds the last digit of a processor is enough to give other paths. So another computer gives the same means, and not the same places.
- The model is not argon. Its first peak is at 0.37 to 0.38 nm, and the measured one is at 0.364 nm.
