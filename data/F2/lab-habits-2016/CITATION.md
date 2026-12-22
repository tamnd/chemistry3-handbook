# Citation

I. Schröder, D. Y. Q. Huang, O. Ellis, J. H. Gibson and N. L. Wayne, "Laboratory safety attitudes and practices: A comparison of academic, government, and industry researchers", *Journal of Chemical Health and Safety* 23 (2016) 12-23, <https://doi.org/10.1016/j.jchas.2015.03.001>. The book reference is `schroeder2016`.

The abstract was read in the record of the work at OpenAlex, <https://api.openalex.org/works/doi:10.1016/j.jchas.2015.03.001>. The article itself was not read.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/shares.csv` | the abstract | for three groups of researchers: the number of answers, and the shares in percent of those who say that they wear a lab coat, that they wear eye protection, and that they use a form of their organization to judge the risk before an experiment |

The groups are called academic, government and industry in the abstract. They are `university`, `state` and `industry` in the file and in the book.

## Two typings

The numbers were typed twice from the abstract, and `typed-again/` has the second typing. `fetch.py DIR` gets the record and looks for each number in the words of the abstract. No person has compared them yet.

## Uncertainty

- The shares are whole percents of what people say of themselves in a survey of 2012. Nobody watched them at the bench.
- With n answers a share p has a standard uncertainty of the root of p(1 - p)/n: about 1.5 percent for the 991, and 3 to 4.5 percent for the other two groups.
- The abstract does not say how many people were asked and did not answer, nor how many answered each single question. People who answer may differ from people who do not, and this is not in the uncertainty above.
