# Citation

Michael A. Danzer, Christian Plank and Tom Rüther, "Impedance data for various electrochemical and electrical systems", version 1.0.0, Zenodo (2024), doi:10.5281/zenodo.10794584. The book reference is `danzer2024`.

The record was read on 2026-12-24 at <https://zenodo.org/records/10794584>.

## What it is

The impedance of a double-layer capacitor of the company Maxwell with 3400 F and 2.85 V on its label, at 30 °C. The record says that a Zahner Zennium Pro sent a wave of voltage of 10 mV. The file has 29 frequencies from 978.53 Hz to 0.1 Hz.

## Files

| File | What it holds |
| --- | --- |
| `extract/capacitor.csv` | the columns `f`, `z_real` and `z_imag` of `dlc.json`: frequency in hertz, and the real part and the imaginary part of the impedance in ohm |

The imaginary part has its own sign: it is negative where the current is ahead of the voltage. The book plots it with the other sign, upward.

## Uncertainty

- The record gives no error for a reading.
- The points above 37 Hz have more of the leads in them than of the capacitor. Above this frequency they look like a coil of 46 billionths of a henry, and a share of this coil is still in the points below it. So the farads that one reads at 10 to 20 Hz are too many.
- The label of 3400 F is for a slow direct current, and no wave of the file is as slow as that.
