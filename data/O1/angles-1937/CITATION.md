# Citation

- E. D. Hughes, C. K. Ingold, S. Masterman, "Reaction Kinetics and the Walden Inversion. Part I. Homogeneous Hydrolysis and Alcoholysis of β-n-Octyl Halides", *Journal of the Chemical Society* 1937, 1196 to 1201, https://doi.org/10.1039/jr9370001196. The book reference is `hughes1937octyl`.
- E. D. Hughes, C. K. Ingold, A. D. Scott, "Reaction Kinetics and the Walden Inversion. Part II. Homogeneous Hydrolysis, Alcoholysis, and Ammonolysis of α-Phenylethyl Halides", *Journal of the Chemical Society* 1937, 1201 to 1208, https://doi.org/10.1039/jr9370001201. The book reference is `hughes1937phenyl`.

The numbers come from the scan of the journal at the Internet Archive, https://archive.org/details/sim_journal-of-the-chemical-society_1937_0, read on 2026-12-23. Pages 1197 to 1201 and 1204 to 1206 were read.

## Files

- `extract/octyl.csv`: Table II of page 1200. A halide of octane with a known rotation gives an alcohol or an ether, and its rotation is measured. Two rows are not measured: the authors calculated them for a reaction that goes only by SN2.
- `extract/phenylethyl.csv`: Table I of page 1205, the same for 1-phenylethyl chloride and one bromide.
- `extract/pure.csv`: the values for one pure hand that the papers use, from pages 1198, 1199 and 1204.
- `extract/made-from-alcohol.csv`: from which alcohol the halides of `octyl.csv` were made, from page 1200.

The names of the substances are those of today. The papers say β-n-octyl bromide for 2-bromooctane, β-n-octyl alcohol for octan-2-ol, α-phenylethyl chloride for 1-phenylethyl chloride, and so on.

| Column | What it holds |
| --- | --- |
| `run` | the number of the experiment. Table II of page 1200 has none, and the numbers 1 to 4 are ours. |
| `added` | the substance of the next two columns. "HBr forms" means that nothing was added and the reaction makes the acid. |
| `start_mol_per_L`, `end_mol_per_L` | its concentration at the start and at the end, in mol/L; the papers write N |
| `sn2_percent`, `sn1_percent` | the shares of the two routes, calculated by the authors from rates |
| `halide_rotation`, `product_rotation` | specific rotation in degree mL/(g dm) at 20 °C and the yellow light of sodium |
| `product_rotation_for_pure_halide` | what the authors expect from a halide of one hand only, with their value +33.80 |
| `kept_percent` | this value as a share of the rotation of the pure product; the minus sign means the other hand |
| `kept_percent_corrected` | the same with a correction for the bromide ions, which turn a part of the halide before it reacts |
| `halide_angle`, `product_angle` | the angle in degrees, for the pure liquid in a tube of 10 cm, at 20 °C |
| `product_angle_for_standard_halide` | the angle for a halide of 53.8 degrees, the highest value that was known |
| `purity` | the last column of page 1205, in percent of the pure product. One number stands for two runs, and "Low" and "High" are words of the paper. |

## Two typings

`extract/` was typed by rows from the page images. `typed-again/` was typed by columns from enlarged parts of the same images. The two are the same in each cell. One program made both, and it had seen the first typing, so this check is weaker than two separate readers. No person has compared the tables with the pages yet. `fetch.py` gets the images, so that a person can do it. It also calculates the columns that follow from others and compares them.

## Uncertainty

- **The value for the pure bromide is itself a calculation.** Page 1199 finds 33.8 in four steps. The highest measured value is 32.5, so the true one is not lower. 38.1 and 35.1 are upper limits that rest on assumptions, and an ether gives 33.8. Every excess of 2-bromooctane that somebody calculates with it has this uncertainty.
- For 1-phenylethyl chloride no value for one hand was known. The paper says so on page 1204 and uses the highest value, 53.8 degrees at 10 cm. So the excess of a chloride is too high if the true value is higher. It is higher: R. L. Burwell and A. D. Shields put it between 109 and 133 degrees in 1953 (`burwell1953`). With their limits a chloride of 1937 has less than half of the excess that it seems to have, and what the product kept is 2.0 to 2.5 times as much as the paper says.
- The rotation of the octanol was not read from the alcohol. The authors measured its hydrogen phthalate in ethanol and calculated the alcohol from it (pages 1198 and 1201).
- Runs 1a and 1b are the same experiment with two chlorides, and they give 9.3 and 6.1 degrees for the standard chloride. So a single number of this table is good to about a third of its value when it is small.
- Three printed numbers do not follow from their neighbours to the last digit. From 2.54 and 24.54 we get 3.50 and the page has 3.46. For runs 7 and 9a we get 48.5 and 36.3, and the page has 48.2 and 36.2. We typed what is printed.
- In run 5a the scan shows no sign before 0.12. We typed a minus, because the halide has a plus and the next column has a minus.
