# Citation

Lord Rayleigh, "On the Densities of the Principal Gases", *Proceedings of the Royal Society of London* 53, 134 (1893), <https://doi.org/10.1098/rspl.1893.0017>. Read in *Scientific Papers*, volume 4, Cambridge 1903, pages 40, 46 and 47, as pictures of the page on the Internet Archive, <https://archive.org/details/scientificpapers04rayliala>.

## File

`extract/globe.csv` has 15 weighings of one glass globe from 24 September to 15 October 1892, eight of them without air and seven with air.

- `date`: the day of the weighing.
- `state`: "empty" or "full" (of air, filled at 0 °C up to a fixed pressure).
- `weight_g`: the weights in g that lay on the side of the globe to reach the balance. A heavier globe needs fewer weights. On the other side of the balance hung a dummy globe of the same external volume (page 40).
- `corrected_g`: the same number, and for a full globe corrected for the temperature of the manometer to 15 °C.

Between 4 and 7 October the tap of the globe was greased again. The mass of the air is the empty weight minus the full weight. Rayleigh takes the mean of the empty weighing before and the one after each filling. For 15 October there is only the one before.

This is a data set to analyse. It is not a recipe.

## Two typings

The numbers were typed from the picture of the page. A program took them a second time from the text layer of the file, and `typed-again/` has this second table. All 22 numbers are the same. No person has compared the table with the page yet.

## Uncertainty

- Rayleigh gives no uncertainty. The weights have five decimals of a gram.
- The seven masses of the air have the mean 2.37661 g and a standard deviation of 0.16 mg, and they lie within 0.40 mg.
- The first filling has a small slip in the source: 0.53327 minus the printed correction 0.00112 is 0.53215, and the page prints 0.53219. We keep the printed number. His results use it too.
- The masses are not corrected for the shrinkage of the empty globe, for which he adds 0.56 mg to the mean.
