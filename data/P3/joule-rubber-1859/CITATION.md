# Citation

James Prescott Joule, "On some thermo-dynamic properties of solids", *Philosophical Transactions of the Royal Society* 149 (1859), 91-131, as printed in *The Scientific Papers of James Prescott Joule*, volume 1 (Physical Society of London, 1884), pages 434 to 436, <https://archive.org/details/scientificpapers01joul>. The book reference is `joule1884` in `refs/`. We read the pages of 1884 and not those of 1859.

## What was measured

A piece of vulcanized rubber hung from a hook, with weights at its lower end. Two pins stood in it, 4 inches apart when nothing pulled. For the first table Joule laid on weights and read a thermocouple inside the rubber. For the second table he put the rubber into water, kept the weight, warmed the water step by step, cooled it again, and read the distance of the pins at each step.

## Files

| File | What it holds |
| --- | --- |
| `extract/lengths.csv` | Page 436. `pull_lb`: the pull in pounds. Then the temperature in °C and the length in inches on the way up, the same on the way down, and the two means that Joule printed. `nan` stands for an empty cell |
| `extract/warming.csv` | Page 434. `pull_lb`: the pull in pounds. `length_in`: the length in inches. `warmer_C`: how many degrees warmer the rubber got when this weight was laid on |

## Uncertainty

- Page 434 prints that the piece was about 3/8 of an inch square and weighed 1452 grains to the foot. The two do not fit: with the density 0.99 on the same page the side would be near 0.7 inch. No number here uses the thickness.
- The rubber got longer by itself during the hours, mostly when it was warm. Joule took the mean of the way up and the way down to remove this.
- For 42 lb the mean of 8.415 and 8.575 is 8.495, and the page prints 8.497. We keep the number of the page.
- With up to 14 lb the rubber got colder by a few thousandths of a degree. A piece that is stretched only a little grows with warmth, as other solids do.
- `fetch.py` computes the last column of the page again from the first and the last row of each pull.
