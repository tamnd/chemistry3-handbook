# Citation

Ádám Hideg, Noémi Kovács, Éva Fekete, Mária Ujvári, Zsolt Szakály, Tavo Romann, Vitali Grozovski, Liliana Gálvez Vázquez, Pavel Moreno-García, Peter Broekmann and Soma Vesztergom, *Raw data for the article "A single reaction-based model describes the stepped polarization curves of oxygen evolution recorded on rotating disk electrodes from mildly alkaline solutions"*, data set, Zenodo, 2026, <https://zenodo.org/records/18601278>, CC BY 4.0. File `OER_fitter.zip`.

The paper to the data is <https://doi.org/10.1016/j.jcat.2026.116974>, *Journal of Catalysis* 2026. We did not read it. The book reference is `hideg2026`.

## What was measured

A disc of gold or platinum turns in water with a little hydroxide. The potential goes down slowly from a high value, and the current is written down. Oxygen comes from hydroxide first, and at a higher potential from water itself. There are seven speeds and seven bulk pH.

## Files

| File | What it holds |
| --- | --- |
| `extract/currents.csv` | `metal`; `E_ref_V`, the potential against the reference electrode of the file; `j_400rpm` to `j_2500rpm`, the current density in mA/cm² at seven speeds in turns in a minute. Bulk pH 10.097 |
| `extract/limits.csv` | gold at seven `pH`; the same columns, at the potential where the curve for 1600 turns in a minute is flattest |

From the notebook and the fit files of the authors we took four numbers: the disc has a diameter of 0.5 cm, the reference electrode is at 0.197 V against the standard hydrogen electrode, the kinematic viscosity is 0.8917 mm²/s at 25 °C, and the ion product of water is 10 to the power −13.9918.

## Uncertainty

- Each number is a mean of the rows within 5 mV. The scatter is smaller than one percent on the flat part.
- The potential is as it was applied. The resistance of the solution is not taken out. The authors fit about 27 ohm cm² for gold at pH 10.097, which is 9 mV at the largest limit.
- The flat part is not quite flat, so the limit depends a little on the place where one reads it.
- A concentration that comes from a pH is an activity. In a solution with much other salt the two differ.
