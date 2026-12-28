# Citation

L.-M. Huțuțui, S. Amariei and A.-M. Gâtlan, "Evaluation of the Biochemical, Colorimetric, and Microbiological Stability of Red Cabbage Anthocyanin Extracts for Application as Natural Indicators", *Molecules* 31, 3339 (2026), https://doi.org/10.3390/molecules31183339, PMC13609543. The book reference is `hututui2026`.

## Files

`extract/amounts.csv`: seven of the sixteen samples of the paper, those whose amounts stand in the text. `day_1`, `day_5` and `day_10` are the anthocyanins in mg for 100 g of fresh cabbage, counted as cyanidin 3-glucoside. `k_per_day` and `half_life_d` are the rate constant and the half-life that the authors give.

`python3 -I fetch.py DIR` gets the paper and looks for each number in it. The checksum of `paper.xml` belongs to the download of 28 December 2026. An AI agent made the table with a program, and no person compared it with the paper.

## What to know before you use them

The authors measured on more days than these three, but the other values are only in a figure. All extracts were at pH 3, where the pigment is red. The amount of day 0 is not in the text.

## Uncertainty

The text of the paper gives no error for these amounts. Each value is the mean of three readings of one flask, so the spread between two flasks is not known. The amounts have three digits after the point, and that is more than such a method can hold. In all seven samples the fall is faster in the first days than later, so the law of first order, and the half-life with it, is only a rough picture.
