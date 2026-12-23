# Citation

J. J. Thomson, "Cathode Rays", *Philosophical Magazine* 44 (1897) 293-316, doi: 10.1080/14786449708621070.

The book reference is `thomson1897` in `refs/thomson1897.yaml`. The numbers were read from the transcription of C. Giunta at <https://web.lemoyne.edu/giunta/thomson1897.html>. We did not see the print of 1897.

## What was measured

The mass of the particles of the cathode ray for each unit of their charge, by two methods. In the first the ray heats a small thermometer inside a metal cylinder, the cylinder collects the charge, and a magnet bends the ray. In the second the ray passes between two charged plates, and a magnet bends it by the same angle. A third table has the voltage of the tube with five metals as cathode, at one pressure.

## Files

| File | What it holds |
| --- | --- |
| `extract/heat.csv` | Method one, 26 rows: the tube (1 to 3), the gas, the heat for each unit of charge (W/Q), the bend I in the magnetic field, m/e in units of 10⁻⁷ g for each unit of charge, and the speed in cm/s |
| `extract/plates.csv` | Method two, 7 rows: the gas, the metal of the cathode, the shift of the spot and the path that belongs to it, the magnetic field H, the electric field F, the length of the plates in cm, m/e and the speed |
| `extract/volts.csv` | The mean voltage between cathode and anode for five metals |

The units are those of the paper: gram, centimetre, second, and a unit of charge of 10 coulomb. So 1 × 10⁻⁷ g for each unit is 1 × 10⁻¹¹ kg for each coulomb. `fetch.py` reads all files from the web page. Nothing was typed by hand.

## Uncertainty

- The paper gives no errors. The 26 values of method one go from 0.32 to 1.0, and the seven of method two from 1.1 to 1.5.
- The value of today is 0.569 (CODATA 2022). The mean of method one is 0.513, and it is 10 percent too low. The mean of method two is 1.29, and it is 2.3 times too high.
- Thomson himself says that charge can leak away in tubes 1 and 2, which makes their values too low. He also says that he made no correction for the magnetic field outside the plates, which makes the values of method two too high.

## Misprints and misfits

- `heat.csv`, row 8 (tube 1, hydrogen): W/Q is 6 × 10¹² on the web page, and with the bend of the same row this gives 0.035. With 6 × 10¹¹ it gives the 0.35 of the table. The extract keeps 6 × 10¹².
- `heat.csv`, last row: the web page marks the value 1.0 with "sic". It fits the other numbers of the row (1.04).
- The mean that the paper prints for air in tube 1 is 0.40. The plain mean of the seven values is 0.42.
- `plates.csv`, row 4 (hydrogen): the field, the magnet and the angle give 1.62, and the table has 1.5.
