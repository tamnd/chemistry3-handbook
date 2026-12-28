# Citation

A. Declerck, V. Nelis, S. Danthine, K. Dewettinck and P. Van der Meeren, *Characterisation of Fat Crystal Polymorphism in Cocoa Butter by Time-Domain NMR and DSC Deconvolution*, Foods 2021, 10(3), 520, <https://doi.org/10.3390/foods10030520>, read on 2026-12-28.

The full text is <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7999663/fullTextXML>. Its checksum stands in `SHA256SUMS` under the name `PMC7999663.xml`. The file itself is not in this folder. The book reference is `declerck2021` in `refs/declerck2021.yaml`.

## What it holds

`extract/cooling.csv` has one cocoa butter in two treatments. Both were melted at 100 °C, kept at 65 °C for 5 minutes and cooled to 0 °C for 90 minutes. One of them then stayed at 26 °C for 40 hours and went back to 0 °C for 90 minutes: this is the row *tempered*. Both were then held for one hour each at 5, 15 and 25 °C. The columns are the crystal forms seen with X-rays (a form in brackets is weak), the end of melting and the heat of melting, both from differential scanning calorimetry. Tables 4 and 5 of the paper.

## Uncertainty

- Each number is a mean of two runs, with one standard deviation. The paper says that the differences are not significant in its test, because there are only two runs.
- The end of melting is the temperature at which the last fat is liquid in a sample that is warmed. It is higher than the melting point of the form in a table.
- At 25 °C a part of the fat without tempering is liquid already, so its heat is small.
- The tempering of the study is a rest of 40 hours. A maker of chocolate stirs, cools and warms in minutes.
