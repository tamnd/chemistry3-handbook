# Citation

N. Muttucumaru, S. J. Powers, J. S. Elmore, A. Dodson, A. Briddon, D. S. Mottram and N. G. Halford, *Acrylamide-forming potential of potatoes grown at different locations, and the ratio of free asparagine to reducing sugars at which free asparagine becomes a limiting factor for acrylamide formation*, Food Chemistry 2017, 220, 76, <https://doi.org/10.1016/j.foodchem.2016.09.199>, read on 2026-12-28.

The book reference is `muttucumaru2017` in `refs/muttucumaru2017.yaml`.

The full text is <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5119237/fullTextXML>. Its checksum stands in `SHA256SUMS` under the name `PMC5119237.xml`. The file itself is not in this folder.

## What it holds

`extract/potatoes.csv` is Table 2b of the paper: twenty varieties of potato, each from a field near Doncaster and from one near Woburn in England, after two and after six months at 8 °C. That makes eighty rows. Each row has the acrylamide that formed, in µg in 1 kg, and the glucose, the fructose and their sum, in mmol in 1 kg of dry matter. The names of the types (Boil, Crisp, French fry) are those of the paper.

For the acrylamide the tubers were freeze-dried and milled, and the flour was heated to 160 °C for 20 minutes. So a number says how much acrylamide this potato can form under one hard test. It is no number for a portion of food, and the paper itself says that such flour gives more than crisps do.

## Uncertainty

- Each value is a mean of three field plots, computed on a logarithmic scale and put back. For the acrylamide the paper gives a least significant difference of 0.32 to 0.34 on the scale of natural logarithms. So two values are different at the level of 5 percent only when one is about 1.4 times the other.
- Glucose and fructose do not add up to the sum in every row, because each mean was put back from its logarithm by itself.
- One year, two fields, one temperature in the store. The free asparagine of each variety stands in the paper only in a picture and in its supplement, and it is not in this table.
