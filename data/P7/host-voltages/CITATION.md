# Citation

Eibar Flores, Sridevi Krishnamurthi, Killian Stokes-Rodriguez, Julie Cathrine Guldahl, Charifa Hakim and Simon Clark, "Half-Cell Open-Circuit Voltage of Several Lithium-Ion Battery Active Materials Measured under Various Electrochemical Protocols", Zenodo (2026), version 2, doi:10.5281/zenodo.19677094. The book reference is `flores2026`.

The record was read on 2026-12-24 at <https://zenodo.org/records/19677094>.

## What it is

The voltage of three materials that take in lithium, each against lithium metal in a small closed cell (R2032): graphite, iron phosphate (LFP) and an oxide of nickel, manganese and cobalt in equal parts (NMC111). The cells went through five slow cycles at room temperature. The current was one fiftieth of the charge per hour, with eight hours of rest at each end. The two tables hold the third cycle, and the charge of all five.

## Files

| File | What it holds |
| --- | --- |
| `extract/curves.csv` | the material; the way, `in` for lithium into the material and `out` for lithium out of it; the share of the charge of this way; the charge in milliampere hours; the voltage against lithium metal in volt |
| `extract/return-of-charge.csv` | the material, the number of the cycle, the charge that went in and the charge that came out, in milliampere hours |

The share counts from the start of the way to its end. It is not the share of all places for lithium in the material.

## Uncertainty

- The record gives no error for a reading. We used one cell of each material.
- The current is small but not zero. The voltage on the way in lies lower than on the way out, for iron phosphate by about 0.04 V in the middle.
- The first reading of each way stands close after the rest, and the voltage still moves quickly there.
