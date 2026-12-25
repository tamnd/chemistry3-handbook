# Citation

W. J. Schwerdtfeger, "Polarization Measurements as Related to Corrosion of Underground Steel Piling", *Journal of Research of the National Bureau of Standards, C. Engineering and Instrumentation* 75C, No. 2 (April to June 1971), 107 to 121, Paper 75C2-320. The book reference is `schwerdtfeger1971`.

The scan is at <https://archive.org/details/jresv75Cn2p107>, read on 2026-12-24.

## What it is

Pieces of black iron pipe lay at four sites in the valley of the lower Mississippi from the spring of 1960 on. Each had 464.5 cm² (0.5 square foot) of iron in the soil. Every few months somebody changed the current through a wire and read the potential. The two bends of the curve gave the current of corrosion. Later the pipes came out and were weighed.

## Files

| File | What it holds |
| --- | --- |
| `extract/readings.csv` | Tables 1 to 4: the 80 readings of the four pipes that stayed for seven years. `E_V_vs_CuCuSO4` is against a half cell of copper and copper sulfate; `Ip_mA` and `Iq_mA` are the currents at the two bends; `Iq_times_Ip` is what the table has in place of a current when the bend was not reached, as a multiple of `Ip`, where `>>` stands for much larger; `i0_mA` is the current of corrosion of the whole pipe; `mass_calculated_g` is the sum of the paper up to this day |
| `extract/pipes.csv` | the sixteen pipes with their days, the computed mass and the weighed mass |

F is Berwick Lock, E is Bonnet Carre, D is Grenada Dam, C is Sardis Dam. The mass follows from 25 mg of iron for each milliampere and day.

## Where the pages differ from themselves

- F8 on 1966-01-11 has the day 2180 in print. The dates give 2107. The file has the printed number, and the book uses 2107.
- C8 on 1966-05-10 and 1966-11-11 has `i0_mA` as .01 in print, and its two currents give .02. The file has the printed number.
- E8 on day 308 has 10 g in print, and the sum of the row gives 16.
- Some days differ by one to three from the dates.

## Typing

A program typed the tables from pictures of the pages, and compared them with the letters that the scan carries. `fetch.py --check` computes each current and each sum again. No person has compared the tables with the pages yet.

## Uncertainty

- The paper gives no error for a single reading. The computed masses are 1.1 to 1.7 times the weighed ones, on the mean of a site.
- The current is known only on the days of a visit, and the sum draws a straight line between two visits.
- The sum takes two electrons for each atom of iron.
