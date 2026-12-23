# Citation

Fifty-five elements, each with its radius, density, melting point and boiling point: Z from 1 to 38, 47 to 56, 79 to 83, 86 and 87. S13, Chapters 8 to 11 use these cards. The mass on a card comes from `elements.yaml`, and the first price from `data/P1/moore-1958`. This folder does not copy them.

| Reference in `refs/` | What we took | Where |
| --- | --- | --- |
| `cordero2008` | covalent radius of 55 elements | Table 2 of the article, <https://doi.org/10.1039/B801115J>. We read two copies of it, see below |
| `robie1995` | mass and volume of a mole, melting and boiling point of 43 elements | R. A. Robie and B. S. Hemingway, Bulletin 2131 of the U.S. Geological Survey, 1995, <https://pubs.usgs.gov/bul/2131/report.pdf>. Table 1 has the volumes. The page of each element has the points |
| `rossini1952` | points of the noble gases, boiling points of phosphorus and sulfur, melting points of gallium and indium | Circular 500 of the National Bureau of Standards, Series II |
| `narayana2024` | points of the six alkali metals | NIST Technical Note 2273, Table 2, page 5 |
| `hubbell2004` | density of scandium, rubidium and thallium | NISTIR 5632, Table 1, <https://physics.nist.gov/PhysRefData/XrayMassCoef/tab1.html> |
| `swanson1953`, `swanson1954` | density of gallium at 25 °C and of indium at 26 °C, from the size of the cell | Circular 539 of the National Bureau of Standards, Volume II, page 11, and Volume III, page 12 |
| `linstrom2026` | boiling point of neon at 1 atm | NIST Chemistry WebBook, fluid properties |

## Files

| File | What it holds |
| --- | --- |
| `extract/cards.csv` | The cards. The program `fetch.py --cards` makes this file from the three below, and `--check` makes it again and compares |
| `extract/robie-1995.csv` | The typed values of Bulletin 2131, with the pages |
| `extract/radii.csv` | The covalent radii in picometres |
| `extract/others.csv` | The typed values of the other sources |
| `typed-again/` | The second typing of the three |

The density of a solid or a liquid is the mass of a mole over its volume, with four digits at most. The density of a gas is for an ideal gas at 0 °C and 1 atmosphere, in grams per litre: 22.414 litres of it have the mass of one mole. An empty form means the usual solid.

## Two typings

- Bulletin 2131 was typed from pictures of the pages. The second typing is the text layer of the PDF. All 43 rows are the same but for three points. The boiling point of barium stands only in the text of its page. For magnesium the line of the page has 1361.1 K, and its text and table have 1366.1 K. For zinc the line has 1080.2 K, and the text and table have 1180.2 K. The cards have the values of the text and table.
- The radii are from the table of Wikipedia, which names the article. The second typing is the table in the program ASE, which names it too. They are the same for all 55 elements. **The article itself was not read,** because it is not open.
- The values in `others.csv` were read two times, from pictures or from the text of the pages. A program that reads images typed both, so this check is weaker than two separate readers. No person has compared the tables with the pages yet.

## Places that stay empty

- Helium has no melting point at the pressure of the air. Carbon and arsenic become gas before they melt. Arsenic does so at 875 K in Bulletin 2131, which is in `robie-1995.csv` but not on the card.
- Selenium (957 K) and tellurium (1261 K) have in Bulletin 2131 the point where the gas would be made of pairs of atoms. The real gas is a mixture, so the card has no boiling point.
- Scandium: Circular 500 has 1400 °C from 1949, and that is only an estimate. The card has no melting point. Thallium has none because we have no source yet.
- Francium has no density, because nobody has seen a piece of it. Its melting and boiling points are estimates of the review of 2024.
- An element without a boiling point in Bulletin 2131, such as iron, has none here.

## Values of Bulletin 2131 that the cards do not use

The boiling points of lithium (1620 K), sodium (1170.5 K), potassium (1039.5 K) and caesium (942 K) belong to a gas of single atoms. The review of 2024 has the real ones. Sulfur has 882.1 K for a gas of pairs that is only a thought, and phosphorus has 1180 K for a gas P₂. Circular 500 has 717.76 K for real sulfur and 553 K for white phosphorus, which gives a gas P₄. For calcium the text of the page has 1755 K, and its table and line have 1774 K. The card has 1774 K.

## Uncertainty

- Radii: 1 to 12 picometres in the table. For example lithium is 128 ± 7 and caesium 244 ± 11. Radon and francium have no uncertainty there. Carbon has 76 for a carbon atom with four neighbours. Manganese, iron and cobalt have the smaller of two values, that of the low spin.
- Densities of Bulletin 2131: the volumes that we looked at have an uncertainty of 0.01 to 0.4 percent, and white phosphorus has 1.7 percent. `hubbell2004` gives no uncertainty.
- Melting points: Bulletin 2131 gives none for them. The four alkali metals that stand in it and in the review of 2024 agree to 0.5 K. The review gives 0.06 to 0.24 K, and 3 K for francium.
- Boiling points: the review of 2024 gives 0.2 to 3.3 K for the alkali metals and 6 K for francium. For the other metals no source here gives an uncertainty. The two values of calcium differ by 19 K, and this shows how large it can be.
- The old temperatures of Circular 500 use 273.16 K for 0 °C. The difference of 0.01 K does not show on a card.

One misprint: Circular 500, page 657, gives 309.940 K beside 29.780 °C for the melting point of gallium. Only 302.94 K fits the Celsius value.
