# Citation

- John McMurry, "Kinetic vs. Thermodynamic Control of Reactions", Section 14.3 of *Organic Chemistry*, 10th edition (OpenStax), in the copy of LibreTexts. The book reference is `mcmurry2023h`.
- LibreTexts, "Kinetic versus Thermodynamic Control", Section 16.4 of the map of the textbook of Wade. The book reference is `libretextswade2026`.

Both pages were read on 2026-12-23. They are

- <https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Organic_Chemistry_(OpenStax)/14%3A_Conjugated_Compounds_and_Ultraviolet_Spectroscopy/14.03%3A_Kinetic_vs._Thermodynamic_Control_of_Reactions>
- <https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Map%3A_Organic_Chemistry_(Wade)_Complete_and_Semesters_I_and_II/Map%3A_Organic_Chemistry_(Wade)/16%3A_Conjugated_Systems_Orbital_Symmetry_and_Ultraviolet_Spectroscopy/16.04%3A_Kinetic_versus_Thermodynamic_Control>

A web page can change. `SHA256SUMS` has the checksums of the two pages as they came on that day, and `fetch.py` does not ask for them again: it looks for the ratios in the text.

## Files

- `extract/shares.csv`: `near_percent` is the share of 3-bromobut-1-ene (1,2-addition) and `far_percent` the share of 1-bromobut-2-ene (1,4-addition) after one molecule of hydrogen bromide has been added to one of buta-1,3-diene, at the temperature `celsius`.

## Two typings

`typed-again/` was typed in a second reading of the same pages. The two are the same in each cell. The same program made both, and it had seen the first typing. No person has compared the numbers with the pages yet. `fetch.py DIR` gets the pages and looks for each ratio in their text.

## Uncertainty

- Neither page names the paper from which its numbers come, and neither says how long the mixtures stood.
- The two books differ at 0 °C: 71 to 29 and 60 to 40. All numbers are whole percent.
