# Citation

This signal is computed. It is not a measurement. The formula is in `fetch.py`, and Chemistry 3.0 wrote it.

The numbers that go into it come from the Biological Magnetic Resonance Data Bank, entry bmse000297, "Ethanol", DOI <https://doi.org/10.13018/BMSE000297>: the shifts 3.645 and 1.175 ppm of the two groups, the frequency of the spectrometer (400.13 MHz) and the fixed frequency (4.700 ppm). The peaks of the entry lie 7.1 to 7.2 Hz apart inside a group, and the program uses 7.1 Hz. The book reference is `bmse000297` in `refs/`.

The measured record of the entry is not in this repository, because we found no licence for it.

## The model

Seven tones turn and fade with the time constant 0.5 s, which is a choice of this book. The CH₂ has four tones around −422.1 Hz with the weights 1, 3, 3 and 1, together 2. The CH₃ has three tones around −1,410.5 Hz with the weights 1, 2 and 1, together 3. All of them start in phase. There is no noise.

## Files

| File | What it holds |
| --- | --- |
| `extract/eight-readings.csv` | The 8 readings of the lab, one every 885 µs. `n`: the number of the reading. `t_us`: the time in µs. `length` and `angle_deg`: the arrow |
| `extract/second-record.csv` | The 32 readings of the second record, one every 600 µs, in the same form |

`python fetch.py FOLDER` writes the whole record of 16,384 readings, one every 208 µs, into a folder of your choice.

## Uncertainty

- The lengths are rounded to 0.01 and the angles to 1°. This changes the mean arrows of the lab by less than 0.005.
- A real record has noise, a phase that is not zero, and a tone from the water that is left. This signal has none of them.
