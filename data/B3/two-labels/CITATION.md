# Citation

A. D. Hershey and Martha Chase, "Independent Functions of Viral Protein and Nucleic Acid in Growth of Bacteriophage", *Journal of General Physiology* 1952, 36, 39 to 56. doi:[10.1085/jgp.36.1.39](https://doi.org/10.1085/jgp.36.1.39). The book reference is `hershey1952`.

The half-lives are those of two pages of Wikipedia, "Phosphorus-32" and "Isotopes of sulfur", read on 2026-12-26 (`wikipediaphosphorus322026`, `wikipediasulfurisotopes2026`).

## Files

- `extract/labels.csv`: what each label marks, its half-life in days, and the share of the label that a blender freed from the cells, in percent. The two shares are printed in the abstract. The tables of the paper were not read.
- `extract/counts.csv`: **invented.** Six counts as a notebook could have them: 40,000 counts in a minute for each label on day 0, divided as the abstract says, lowered by the decay up to the day of counting, and with the scatter of a count. `fetch.py --write` draws them again. They are not from the paper and are no evidence about a phage.
- `typed-again/labels.csv`: the same table typed a second time. No person has compared it with the source.

## Uncertainty

The abstract gives 75 and 15 percent without a range. An encyclopaedia tells the shares in another way, with 20 percent of the phosphorus outside. So take them as good to some percent. The half-life of phosphorus-32 has five digits in the source, that of sulfur-35 has 87.37 with an uncertainty of 0.04 days. In the invented counts the scatter is the square root of the count, which is the least that a counter can have.
