# Citation

Daniel Willimetz, Žak Ruben Šinkovec, Jan Hamaekers, Alexei Lapkin and Abhishek Khetan, *Supplementary files to "Finding the Right TEMPO: Multi-Objective Virtual Screening and Experimental Validation of TEMPO Derivatives for Aqueous Redox Flow Battery Catholytes"*, data set, Zenodo, 2026, <https://zenodo.org/records/22938928>, CC BY 4.0. File `MC-TEMPO_CV.csv`. The book reference is `willimetz2026`. We did not read the paper to the data.

## What was measured

100 scans in a row at 50 mV/s, one after the other, of a derivative of TEMPO that the authors call MC-TEMPO. TEMPO is a stable molecule with one unpaired electron on its N and O atoms, and it can give one electron away. The record says that the file is raw data.

## Files

| File | What it holds |
| --- | --- |
| `extract/curves.csv` | scan 2: `branch`, there (to more positive potentials) or back; `E_V`, the measured potential; `I_uA`, the current in microamperes |
| `extract/peaks.csv` | the highest current on the way there and the lowest on the way back, with their potentials, for each of the 100 scans, from all rows |

A positive current is an oxidation.

## Uncertainty

- The file does not say which reference electrode was used, how large the electrode was, how much of the substance and which salt the water held, or how warm it was. So no diffusion coefficient can come out of it, and we use only the shape.
- The step of the potential is 1 mV.
- The first scan differs from the later ones, because it starts from a liquid in which nothing has happened. We show the second.
