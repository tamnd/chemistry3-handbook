# Citation

A. L. Hodgkin and B. Katz, "The effect of sodium ions on the electrical activity of the giant axon of the squid", *The Journal of Physiology* **108**, 37-77 (1949). doi:[10.1113/jphysiol.1949.sp004310](https://doi.org/10.1113/jphysiol.1949.sp004310). The scan is free to read at PubMed Central, [PMC1392331](https://pmc.ncbi.nlm.nih.gov/articles/PMC1392331/).

The book reference is `hodgkin1949` in `refs/hodgkin1949.yaml`.

## What was measured

A giant nerve fibre of the squid *Loligo forbesi* lies in sea water. The fibres were 0.5 to 0.7 mm thick. A thin glass tube with sea water stands inside the fibre and is one contact, and a second contact stands in the water outside. A short pulse starts a signal. The authors read the voltage between inside and outside at rest, at the top of the signal and a moment after it. Then they exchange the water for one with another amount of sodium or potassium and measure again.

This is a data set to analyse. It is an experiment on tissue of an animal, done in 1949. Nobody repeats it for this book.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/fifteen-fibres.csv` | 43, Table 3 | Fifteen fibres in sea water |
| `extract/nine-solutions.csv` | 67, Table 7 | How three voltages change when sea water is exchanged for one of nine solutions |

`fifteen-fibres.csv`: `T_C` is the temperature in °C, and one cell is empty as in the paper. `rest_mV` says by how much the inside is lower than the outside at rest. `signal_mV` is the whole height of the signal. `overshoot_mV` says by how much the inside is higher than the outside at the top of the signal. `after_mV` says how far the inside goes below its rest just after the signal. All four are printed as positive numbers. The paper also has the speeds of the rise and of the fall. They are not here.

`nine-solutions.csv`: the concentrations of potassium, sodium and chloride in mmol/L, and three changes of voltage in mV, at rest, at the top of the signal and at the lowest point after it. **The sign is that of the paper: outside minus inside.** The book uses inside minus outside, so its programs turn the sign. Solutions A, B and C are compared with artificial sea water (K 10, Na 455, Cl 587 mmol/L), the others with sea water (K 10, Na 455, Cl 540 mmol/L).

The paper has one more column, the changes that the authors computed with the equation of Goldman. It is not here, because the reader of the book computes them. We computed them again with the concentrations inside (K 345, Na 72, Cl 61 mmol/L) and the ratios of the paper, and each value agrees with the printed one within 1 mV.

## Two typings

Both tables were typed two times from the page images, by one program that reads images. The second typing went column by column. The two are the same in each number. No person has compared them with the paper yet.

## Uncertainty

- **The contact.** The glass tube holds sea water, and the liquid inside the fibre is another one. So a small voltage sits where the two meet. The authors did not correct for it. In the first table it is in each value of the rest and of the overshoot, and in the second table it cancels, because all values are differences.
- **The fibres.** The rest goes from 40 to 53 mV and the overshoot from 32 to 47 mV. This is far more than one can misread on the picture.
- **The concentrations inside.** The authors call the values that they use for the inside subject to considerable error.
- **The equation.** They call it no more than a rough approximation.

## Misprints and misfits

- Fifteen fibres, row 2: the height of the signal is 93 mV, and the rest and the overshoot add up to 91. In all other rows they add up exactly. We do not know which number is wrong. The extract keeps the printed ones.
- In the text around page 68 the letters of the thinned solutions do not fit the table: they are moved by one. We follow the table.
