# Citation

C. A. Lewis Jr., J. Crayle, S. Zhou, R. Swanstrom and R. Wolfenden, "Cytosine deamination and the precipitous decline of spontaneous mutation during Earth's history", *Proc. Natl. Acad. Sci. USA* 113, 8194 (2016), doi:[10.1073/pnas.1607580113](https://doi.org/10.1073/pnas.1607580113). We read parts of the open copy at PubMed Central on 2026-12-27. The book reference is `lewis2016`.

## Files

- `extract/rates.csv`: four rate constants for the change of C to U in water at pH 7. Three belong to the free base, at 130, 90 and 25 °C, and one to C in a single strand of DNA at 90 °C. The value at 25 °C was not measured: the authors computed it from the line through many tubes between 90 and 200 °C.
- `typed-again/rates.csv`: the same table typed a second time. No person has compared it with the source.
- `fetch.py` checks the table and computes the answers of the page.

The enthalpy of activation in `fetch.py`, 23.4 kcal/mol, is a number of the same paper.

## Uncertainty

The constants have two digits, so take them as good to some percent. The paper lists other measurements whose enthalpies of activation run from 12 to 29 kcal/mol. The value at 25 °C rests on the law of the line far outside the measured temperatures.
