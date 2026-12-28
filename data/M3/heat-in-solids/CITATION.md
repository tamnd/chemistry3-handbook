# Citation

R. J. Corruccini and J. J. Gniewek, *Thermal Expansion of Technical Solids at Low Temperatures*, National Bureau of Standards Monograph 29, 1961, doi:10.6028/NBS.MONO.29, <https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph29.pdf>. The key in `refs/` is `corruccini1961`.

- `extract/expansion.csv` has the expansion of twenty solids at 293 K, from Tables 2.1 and 2.2. `page` is the printed page.
- `extract/table-g.csv` is Table G of M3, Chapter 10: how well fourteen solids lead heat, and how much they grow. Each number has its source beside it. Stainless steel has two lines, because the chapter uses its value at 27 °C and at 100 °C.

## Two typings

The first reading of `expansion.csv` is from the text layer of the PDF. Then the row of 293 K was read again in pictures of the pages, on 2026-12-28, and all twenty numbers agreed. Both readings were made by a program that reads text and images, so this check is weaker than two separate readers. `table-g.csv` was gathered from the files of the sources and has no second typing. No person has compared the tables with the pages yet.

## A value that we computed

The monograph has no expansion for acrylic glass, only the length. It grows by 150 parts in 100,000 from 273 to 293 K, and this gives 75 millionths for each kelvin.

## Uncertainty

The monograph says that its values are selected from the literature, and it prints the digits that the authors trusted. Two pieces of one steel can differ by some percent. The conductivities of the elements hold for well-prepared, pure samples; one percent of foreign atoms can cost far more than the error of the measurement. The ranges for soda-lime glass and acrylic glass show how much one name can cover.
