# Citation

David L. Duewer and Jeanice B. Thomas, *NIST Micronutrients Measurement Quality Assurance Program Winter 2013 Comparability Studies*, NIST Interagency Report 7880-41, National Institute of Standards and Technology, 2014, <https://doi.org/10.6028/NIST.IR.7880-41>. The reference of the book is `duewer2014`. The table is on page G2 of the report, "Round Robin" 38.

## File

`extract/results.csv` has one row for each of the nine laboratories. The report gives them code letters and no names (VC-MB and so on; we leave out the VC).

- `date`: the day that the report prints for the laboratory.
- `cs3`, `cs4`: the two control sera, in micromoles of vitamin C (ascorbic acid and its first oxidised form together) in one litre. Their reference values are 15.4 with 0.4 and 46.2 with 1.2.
- `s1` to `s4`: the four samples S38:1 to S38:4, in the same unit. S38:1 has no added vitamin. "nd" means not determined, and "<5.2" means less than 5.2.
- `b`, `a`: the slope and the shift that the report computes from the two controls, with reported = a + b times reference.
- `c1` to `c4`: the four samples after the correction (reported minus a) divided by b.

The letter to the laboratories says that the samples are serum with the same volume of a solution of 10 percent metaphosphoric acid, and that the vitamin was added.

## Two typings

The numbers were taken from the text layer of the report, and a second time from a picture of the page; `typed-again/` has this second typing. The same reader did both. No person has compared the table with the page yet.

## Uncertainty

The report gives no uncertainty for a single result. The report computed `a`, `b` and the corrected values from results with more digits than it prints. From the printed numbers one gets the same values to within 0.35 units, for the mean of the corrected S38:4 56.7 and not 56.5.
