# Citation

The data set `uspto-grants-1976` of the Open Reaction Database, with the title "Reactions extracted from USPTO patents granted in 1976" and the number `ord_dataset-ca811a23e9d44f4f0a65d6456701856e`. The database has the DOI <https://doi.org/10.5281/zenodo.4321713>. We took the file from <https://huggingface.co/datasets/open-reaction-database/ord-data> at the revision `6eab1584f228ef2a814c6a63569cb6c842cea2cb`.

The database asks its users to cite S. M. Kearnes and others, "The Open Reaction Database", *Journal of the American Chemical Society* 143 (2021), 18820, <https://doi.org/10.1021/jacs.1c09820>. The reactions were read from the patents by the program of D. M. Lowe, <https://github.com/dan2097/patent-reaction-extraction>.

The references of the book are `ord1976` and `kearnes2021` in `refs/`.

## What is in it

The source has 17,855 reactions. A program read them from the text of patents of the United States. For some products it found a yield in the text. For some it computed a yield from the masses or amounts in the text.

| Column of `extract/yields.csv` | What it holds |
| --- | --- |
| `row` | The row of the reaction in the source, counted from 0 |
| `product` | The number of the product in this reaction, counted from 0 |
| `printed` | The yield in percent that the patent gives, `PERCENTYIELD` in the source; empty when there is none |
| `computed` | The yield in percent that the program computed, `CALCULATEDPERCENTYIELD` in the source; empty when there is none |

We kept each product with at least one of the two numbers and left nothing out. The extract has no names of substances.

## Uncertainty

- A program read the text, and nobody has compared its numbers with the patents. A printed yield can be a number that means something else.
- The computed yields are worse than the printed ones. We tried one formula on 1838 of them: the amount of the product over the smallest amount of a reactant, without the coefficients of an equation. It gives 1615 of them to 3 percent. So a computed yield is often wrong where a coefficient is not 1, or where the program took a helper for a reactant.
- Among 569 products with both numbers, 466 pairs agree within 5 percentage points. The worst pair differs by a factor of 848.
- Some patents repeat an example, so not all rows are different experiments.
- A patent names what worked. The yields are no fair sample of all the reactions that somebody tried.
