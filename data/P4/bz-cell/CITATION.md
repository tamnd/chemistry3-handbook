# Citation

S. Agostini, D. M. Segura, V. Zarth, R. Lovchik, J. Perez-Mercader, A. W. Knoll, H. Wolf and P. Schwaller, "Experimental dataset for hypothesis-driven experimentation and bayesian optimization of the Belousov-Zhabotinsky reaction", Zenodo, version 2 (2026). doi:[10.5281/zenodo.24685778](https://doi.org/10.5281/zenodo.24685778).

The book reference is `agostini2026` in `refs/agostini2026.yaml`.

## What was measured

A computer writes down the voltage of an electrode in a stirred cell with a Belousov-Zhabotinsky reaction, about 145 times in a second, for 15 minutes. The five runs of this folder are the control runs of the record: one mixture, made again between June and September 2026. The voltage goes up and down with a period of 5 to 7 seconds.

This folder says nothing on how such a mixture is made, and that is on purpose. It has the time and the signal, and no more.

## Files

`fetch.py` makes both files from the archive, so nobody typed them.

`extract/signals.csv` has one line for each 0.2 s.

| Column | What it holds |
| --- | --- |
| `t_s` | The time in the middle of the step, from the first reading of the run |
| `run1_mV` to `run5_mV` | The mean voltage of the step against a reference electrode, for the five runs in the order of their dates |

`extract/peaks.csv` is the list of peaks that the program of the authors found.

| Column | What it holds |
| --- | --- |
| `run` | The number of the run, 1 to 5 |
| `t_s` | The time of the peak |
| `period_s` | The time since the peak before |

## Uncertainty

- The record gives no uncertainty for the voltage. It drifts by tens of millivolts in a run, so only the times of the rounds are used in the book.
- The list of peaks has holes at the start: for run 3 it begins at 81 s and for run 5 at 58 s, although the signal goes up and down before that. A count of rounds from this list is too low. Crossings of the mean of 14 s give 160, 162, 158, 164 and 141 rounds.
- The peaks of the list lie within 0.23 s of the highest step of `signals.csv`.
- The period is not constant in a run. It falls by about a fifth in the first ten minutes, and it grows again near the end.
- One mean over 0.2 s cuts the sharp rise of the signal. For the shape of one round take the raw file.
