# Citation

Yunwei Zhang, Qiaochu Tang, Yao Zhang, Jiabin Wang, Ulrich Stimming and Alpha A. Lee, "Identifying degradation patterns of lithium ion batteries from impedance spectroscopy using machine learning", Zenodo (2020), doi:10.5281/zenodo.3633835. The book reference is `zhang2020`.

The record was read on 2026-12-24 at <https://zenodo.org/records/3633835>, and the paper with the same title at <https://www.nature.com/articles/s41467-020-15235-7>.

## What it is

The impedance and the charge of small lithium-ion cells that were charged and emptied until they were old. The cells hold 45 mAh, with a cobalt oxide on one side and graphite on the other. They were charged with 45 mA up to 4.2 V and emptied with 90 mA down to 3 V. We use one cell, `35C01`, which was kept at 35 °C, and the spectra that were taken after a full charge and 15 minutes of rest (state V of the paper).

## Files

| File | What it holds |
| --- | --- |
| `extract/spectra-35C01.csv` | the number of the cycle, the frequency in hertz, the real part and the imaginary part of the impedance in ohm, for the cycles 1, 110, 219 and 327 |
| `extract/charge-35C01.csv` | the number of the cycle, the charge that went in and the charge that came out, in milliampere hours |

The imaginary part has its own sign: it is negative where the current is ahead of the voltage. The book plots it with the other sign, upward.

## Uncertainty

- The files give no error for a reading. The other cells at 35 °C grew old at other speeds.
- The two files count in different ways: the charge has 327 cycles from 0 to 326, and the spectra have 327 numbers from 1 to 327. We put the first to the first and the last to the last, and write both from 1. The paper says that a spectrum was taken in each cycle with an even number, so the numbers may not count all cycles of the cell.
