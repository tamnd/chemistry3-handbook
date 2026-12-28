# Citation

- Coffee: X. Chen, P. Wu, S. Wang, J. Sun and H. Chen, "Identification of Key Aroma-Active Compounds in Commercial Coffee Using GC-O/AEDA and OAV Analysis", *Foods* 14, 3192 (2025), https://doi.org/10.3390/foods14183192. The book reference is `chen2025coffee`.
- Peanut oil: J. Sun and others, *Molecules* 29, 1947 (2024), https://doi.org/10.3390/molecules29091947. The book reference is `sun2024peanut`.
- Tea: H. Xie and others, *Foods* 15, 4208 (2026), https://doi.org/10.3390/foods15234208. The book reference is `xie2026tea`.
- Air over water: R. Sander, "Compilation of Henry's law constants (version 5.0.0) for water as solvent", *Atmospheric Chemistry and Physics* 23, 10901-12440 (2023), https://doi.org/10.5194/acp-23-10901-2023, read on https://henrys-law.org. The book reference is `sander2023`.
- Vapour pressures, molar masses and log Kow: PubChem, https://pubchem.ncbi.nlm.nih.gov/, the pages with the numbers in the column `cid`. The book reference is `pubchem2026`.

## Files

- `extract/coffee.csv`: Table 4 of Chen and others for the coffee GL only. `amount` and `sd` in µg for each gram of ground coffee (the same as mg/kg), `threshold` in water in mg/kg. The authors took the thresholds from a handbook of L. J. van Gemert (2011). Substances without a threshold and some small ones are left out.
- `extract/peanut-oil.csv`: eight thresholds in water in mg/L from the paper on peanut oil. The authors name the same handbook.
- `extract/tea-ranges.csv`: the lowest and the highest published threshold of three substances in µg/kg, from the review on tea.
- `extract/air-water.csv`: Henry's constant at 298.15 K in mol/(m³ Pa), and the constant for the temperature in K. We took a value with the mark L (a review) where there is one, else a measured one (M). `log_kow` is from PubChem.
- `extract/vapour-pressure.csv`: vapour pressure in mmHg at 25 °C. 1 mmHg is 133.32 Pa. The value of caffeine is extrapolated by its source.

`python3 -I fetch.py DIR` gets the coffee paper, looks for its numbers and keeps the part of the text with the table as `coffee.txt`. The other tables were typed by hand from the pages above and not compared by a program. No second person has read them.

## Uncertainty

The amounts are for dry powder and the thresholds for water. The two do not belong to the same medium. A threshold depends on the people, the question and the medium, and two lists can differ by a factor of ten or more.
