# Citation

Joseph R. McConnell and Ross Edwards, *Coal burning leaves toxic heavy metal legacy in the Arctic*, Proceedings of the National Academy of Sciences **105** (2008) 12140-12144, <https://doi.org/10.1073/pnas.0803564105>.

The data set: Joseph R. McConnell and Ross Edwards, *Greenland Ice Core ACT2 Toxic Heavy Metals Data*, NOAA National Centers for Environmental Information, <https://doi.org/10.25921/mrxw-zr73>, read on 24 December 2026.

The book references are `mcconnell2008` and `greenlandice2008` in `refs/`.

## What was measured

A core of ice was drilled in the south of Greenland in 2004, at 66.0° N and 45.2° W, 2410 m above the sea. Its layers can be counted like the rings of a tree. It was melted from one end to the other, and the lead in the water was measured without a break. The file has one mean for each year from 1772 to 2002.

| File | What it holds |
| --- | --- |
| `extract/lead-in-ice.csv` | the mean of lead over five years, in nanograms for each kilogram of ice, 1772 to 2002. The first and the last mean have only three years |

## Uncertainty

- The authors gave the unit wrongly at first, and the file says so: since October 2008 it is ng/g and no longer pg/g. We computed with ng/g and wrote ng/kg, so each number is a thousand times larger.
- The means hide much. Single years differ by a factor of two or three from their neighbours.
- One place on the ice does not stand for the whole Arctic.
