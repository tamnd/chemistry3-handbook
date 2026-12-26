# Citation

Matthew Meselson and Franklin W. Stahl, "The Replication of DNA in *Escherichia coli*", *Proceedings of the National Academy of Sciences* 1958, 44, 671 to 682. doi:[10.1073/pnas.44.7.671](https://doi.org/10.1073/pnas.44.7.671). The book reference is `meselson1958`. Pages 673 to 677 were read as scans on the site of PubMed Central on 2026-12-27.

## Files

- `extract/bands.csv`: the shares of two bands in seven of the pen tracings of Figure 4b, one line for each. The columns are the age of the sample in generations, the number of the experiment, the names of the left and of the right band, and the share of the right one in percent. A program followed the ink of the scan and laid two bells of equal width on a sloping floor through it.
- `typed-again/bands.csv`: the same seven, read a second time by the heights of the two tops above the floor, on an enlarged picture. Both readings were made by a program and by the same writer. No person has read the tracings again.

The samples of 0, 1.0 and 1.1 generations show one band and stand not in the table. The two samples that the authors mixed from others are left out too.

## Uncertainty

The two readings differ by at most 3 points. The scan has about 45 dots from the floor to a top, and where one band is a shoulder of the other the width of the bells decides. Take a share as good to 5 points. The authors print the times with one decimal; 0.1 generations move a share by up to 6 points.

## What theory says

Take a culture in which every cell copies all of its DNA once in a generation, and no two cells are in step. After $g$ generations with $g < 1$, the share of heavy DNA is $2^{1-g} - 1$ and all other DNA is half heavy. For $g \ge 1$ the share of half heavy DNA is $2^{1-g}$. `fetch.py --check` prints these numbers beside the readings.
