# Citation

Gregory J. Boggy and Peter J. Woolf, "A Mechanistic Model of PCR for Accurate Quantification of Quantitative PCR Data", *PLoS ONE* 2010, 5(8), e12355. doi:[10.1371/journal.pone.0012355](https://doi.org/10.1371/journal.pone.0012355). The book reference is `boggy2010`.

## Files

- `extract/curves.csv`: the light of twelve glasses after each of 40 cycles, in units of the instrument. The dye shines on double strands. The text in the glasses is a random one that the authors made up, so it belongs to no person and to no living thing.
- `extract/glasses.csv`: how many copies each glass had at the start, and the cycle in which its curve crosses a line at 0.1, as the authors found it. The glasses with one name in D and in E are twins.

What is left out: the parts of the mixture, the times and the temperatures. The book needs none of them.

## Uncertainty

The authors give no range for the starts. Each step of the ladder was meant to be tenfold. In other laboratories the true steps of such ladders were 8 to 9.9 fold (`ruijter2025`), and nobody can see this in the curves. Twins differ by up to 0.3 cycles. The crossing point depends on the height of the line and on how one takes the ground light away: `fetch.py --check` takes the lowest mean of five cycles, and its crossing points lie within 0.1 cycles of those of the authors. The slope gives a yield of 0.95, 0.93 or 0.90 for a line at 0.05, 0.1 or 0.2.
