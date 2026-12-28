# Citation

L.-M. Huțuțui, S. Amariei and A.-M. Gâtlan, "Evaluation of the Biochemical, Colorimetric, and Microbiological Stability of Red Cabbage Anthocyanin Extracts for Application as Natural Indicators", *Molecules* 31, 3339 (2026), https://doi.org/10.3390/molecules31183339, PMC13609543. The book reference is `hututui2026`.

## Files

`extract/amounts.csv`: seven of the sixteen samples of the paper, those whose amounts stand in the text. `day_1`, `day_5` and `day_10` are the anthocyanins in mg for 100 g of fresh cabbage, counted as cyanidin 3-glucoside. `k_per_day` and `half_life_d` are the rate constant and the half-life that the authors give.

`python3 -I fetch.py DIR` gets the paper and looks for each number in it.

## What to know before you use them

The authors measured on more days than these three, but the other values are only in a figure. All extracts were at pH 3, where the pigment is red. The amount of day 0 is not in the text. The text gives no error bars for these values.
