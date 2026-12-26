# Citation

- Protein Data Bank, entry 4PFK, "Phosphofructokinase. Structure and control", P. R. Evans and P. J. Hudson, entry of 25 January 1988, revision 9 of 28 February 2024, <https://www.rcsb.org/structure/4PFK>. The paper is P. R. Evans, G. W. Farrants and P. J. Hudson, *Philosophical Transactions of the Royal Society of London, Series B* 293, 53-62 (1981), <https://doi.org/10.1098/rstb.1981.0059>. The entry was read, and the paper was not. The reference of the book is `evans1981`. The file came from the Protein Data Bank in Europe on 2026-12-25.

## Files

The places are in Å, as the entry gives them. `unit` is the short name of the amino acid or of the guest: F6p is fructose 6-phosphate, Adp is ADP, Mg is a magnesium ion. `place` is its number.

| File | What it holds |
| --- | --- |
| `extract/chain.csv` | the α carbon of each of the 319 amino acids of one chain |
| `extract/guests.csv` | all atoms of the guests of one chain: fructose 6-phosphate (323), ADP with its magnesium ion in the working place (324, 325), ADP with its magnesium ion in the second place (326, 327) |

The molecule has four equal chains. The entry gives one of them. The other three follow from it by a turn of 180° about one of the three axes: (−x, −y, z), (−x, y, −z), (x, −y, −z). `fetch.py` does this.

The enzyme is from the bacterium *Geobacillus stearothermophilus*. The file has no hydrogen, because X-rays of this resolution do not show it. The water is left out.

## Uncertainty

The resolution is 2.4 Å. The entry gives no error for a place. A place in such a structure is good to about 0.3 Å, and this is an estimate of ours. The three distances of the text (6.0, 17.7 and 23.3 Å) are given to 0.1 Å as they follow from the places.
