# Citation

Diana Vanegas, *Electrochemistry Boot Camp CV Data*, data set, Zenodo, 2024, <https://zenodo.org/records/11179882>, CC BY 4.0. File `Example CV data_Boot Camp.xlsx`. The book reference is `vanegas2024`.

## What was measured

From the page of the record: potassium ferrocyanide, 4 mmol/L, with potassium nitrate, "1 mM", at pH 7.10 and 21 °C. A working electrode of platinum with iridium, a silver chloride electrode as the reference, and a platinum wire. The liquid was stirred for 30 s and then stood still for 10 s before each scan. The scans go from 0 to 0.8 V and back. The data are from 20 September 2012.

## Files

| File | What it holds |
| --- | --- |
| `extract/curves.csv` | `v_mV_s`, the scan speed in millivolts in a second; `branch`, there (to more positive potentials) or back; `E_V`, the potential against the silver chloride electrode; `I_uA`, the current in microamperes. One row for each 5 mV |
| `extract/peaks.csv` | the two peaks of the couple, and the current at 0.10 V on the way there, from all rows of the source |

A positive current is an oxidation.

## Uncertainty

- The workbook has six pairs of columns, headed 20, 50, 100, 125, 150 and 200 mV/s. The page of the record names 20, 50, 100, 150 and 200. The last two pairs hold the same numbers. We keep them once, with the heading 150. Section 6 of the chapter lets the reader test this choice.
- The potentials have steps of 1 mV, and the currents three digits.
- The amount of potassium nitrate on the page is smaller than that of the ferrocyanide. For a scan one takes much more salt as a rule. We cannot tell whether the unit is a slip.
- The area of the electrode is not in the file.
- The workbook lists two diffusion coefficients, 7.26 × 10⁻⁶ cm²/s for the reduced form and 6.7 × 10⁻⁶ cm²/s for the oxidized one, without a source. The chapter uses the first one.
- Above 0.45 V the current rises again. Another reaction runs there.
