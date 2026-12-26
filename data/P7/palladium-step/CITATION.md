# Citation

Giorgia Guardi, Magdalena Seiler, Stefan Wagner and Astrid Pundt, *Data from "Applicability range of Potential Step Chronoamperometry for the Determination of the Diffusion Coefficients of Hydrogen and Lithium in Host Materials"*, data set, Zenodo, 2025, <https://zenodo.org/records/17543696>, CC BY 4.0. Files `Fig.6_and_10_Pd55µm-current.txt` and `Fig.10_Pd25µm-current.txt`.

The paper to the data is M. Seiler, G. Guardi, S. Wagner and A. Pundt, *Electrochimica Acta* **546** (2026) 147790, <https://doi.org/10.1016/j.electacta.2025.147790>, open access. The book references are `guardi2025` for the data and `seiler2026` for the paper.

## What was measured

A sheet of palladium, 55 µm or 25 µm thick, touches potassium hydroxide solution (6 mol/L) with one of its faces. A rubber ring of 9 mm leaves a round window open. The voltage of the sheet against a mercury oxide electrode jumps between −1.10 V, where hydrogen goes into the metal, and −0.20 V, where it comes out again. The room was at room temperature. For these two sheets the solution was not freed from air. The conditions are from the paper.

## Files

| File | What it holds |
| --- | --- |
| `extract/currents.csv` | `foil_um`, the thickness in micrometres; `step`, the number of the step in the run; `direction`, in or out; `t_s`, the time after the step in seconds; `I_mA`, the current in milliamperes, negative when hydrogen is made. About twenty rows for each factor of ten in the time |
| `extract/steps.csv` | one row for each step: its length in seconds, `charge_mC`, the charge from the first to the last row in millicoulombs, and the current at the end |

The rows are rows of the source and no means. The time counts from the last row before the step.

## Uncertainty

- The source has one row for each 0.2 s. The step lies somewhere between two rows, so each time can be too long by up to 0.2 s. This matters below 2 s.
- The first 0.2 s are not in the charge. The current of the thick foil on the way out is 11.8 mA at the end of that time and more before, so at least 2.4 mC are missing there.
- The currents are for the whole window. We did not divide them by an area.
- On the way in, a part of the current can make hydrogen gas or take up oxygen from the air. The files do not tell which part.
