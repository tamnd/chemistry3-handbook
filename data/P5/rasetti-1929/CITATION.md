# Citation

F. Rasetti, "On the Raman Effect in Diatomic Gases", *Proceedings of the National Academy of Sciences* **15**, 234-237 (1929). doi:[10.1073/pnas.15.3.234](https://doi.org/10.1073/pnas.15.3.234).

F. Rasetti, "On the Raman Effect in Diatomic Gases. II", *Proceedings of the National Academy of Sciences* **15**, 515-519 (1929). doi:[10.1073/pnas.15.6.515](https://doi.org/10.1073/pnas.15.6.515).

We read both in the scans of the Internet Archive. The book references are `rasetti1929` and `rasetti1929a` in `refs/`.

## What was measured

Light of one colour went through a gas, and the light that came out at the side was sorted by colour and fell on a photographic plate for some days. Beside the line of the lamp there were new, faint lines. The first paper has a table with the places of the lines for the vibration of oxygen, nitrogen and carbon monoxide. The second paper has a printed picture of two plates, one for nitrogen and one for oxygen, with the lines for the turning of the molecules. It gives no table for them, only the results.

This is a data set to analyse. Carbon monoxide is a poison that nobody can see or smell, and the light of the second paper harms eyes and skin. Nobody repeats the measurement for this book.

## Files

| File | What it holds |
| --- | --- |
| `extract/table-of-1929.csv` | the table of page 236: the gas, the place of the new line, the line of the lamp, the shift, and the vibration as it was known in 1929 |
| `extract/teeth.csv` | the places of the teeth on the printed picture of page 517, measured by us, in columns of the page image, counted from the left edge of each picture |
| `extract/darkness.csv` | the mean grey of the picture along each spectrum, 0 for black and 255 for white |
| `extract/iron-lines.csv` | ten lines of iron in each picture, which give the scale: the place in columns and the wavelength in air from the Atomic Spectra Database |
| `extract/scale.csv` | the scale at the line of the lamp, from the lines of iron |
| `typed-again/table-of-1929.csv` | the table once more |

`tooth` counts the pairs from the first one that can be read. It is not the number $J$ of the molecule: the lamp was so bright that its line covers the first teeth. `left_px` is the side of more energy, `right_px` the side of less energy. An empty field says that we found no clear tooth.

## How the teeth were measured

A program took the page image of 2,328 by 3,748 pixels and formed the mean grey over 282 rows for nitrogen and over 200 rows for oxygen, along the lean of the lines. A tooth is a place that is darker than its neighbours, and a small parabola through five points gives its middle. The picture of oxygen is printed nearly black, and its teeth are only one or two steps of grey deep, out of 255. By eye one hardly sees them. That there are ten pairs with equal steps shows that they are no accident.

Ten lines of iron stand over each spectrum in the same picture. We know their wavelengths today, and a smooth curve through them gives 1.728 cm⁻¹ for each column of the picture of nitrogen and 1.538 for oxygen. The two were printed at different sizes.

The middle between the two teeth of a pair is not exactly where the lines of iron would put the lamp (3 columns away for nitrogen). So only *half the distance* between the two teeth of a pair is used, and not the distance from the lamp.

## Two typings

The table was typed once from the page image and once from the machine text of the scan. The two are the same. No person has compared them with the paper yet.

## Uncertainty

The paper gives 10 cm⁻¹ for the shifts of the first table and 0.01 cm⁻¹ for its turning constant of nitrogen, 1.975. He measured on the plate itself. We measured on a printed picture of it: one tooth is good to about half a column, or 1 cm⁻¹, and our turning constants are good to about 0.02 cm⁻¹. A straight line that must go through zero gives 1.977 for nitrogen and 1.433 for oxygen, and the chapter prints this pair. A line that is free to cut the axis where it wants gives 1.967 and 1.426. For the sixth tooth of nitrogen on the left there is a faint dark place 2 columns away from where it should be. We left it out; with it we would get 2.006.
