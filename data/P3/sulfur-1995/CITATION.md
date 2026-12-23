# Citation

Richard A. Robie and Bruce S. Hemingway, *Thermodynamic Properties of Minerals and Related Substances at 298.15 K and 1 Bar (10^5 Pascals) Pressure and at Higher Temperatures*, U.S. Geological Survey Bulletin 2131, 1995, pages 5, 8, 76, 77 and 104. <https://pubs.usgs.gov/bul/2131/report.pdf>. The book reference is `robie1995`.

## Files

| File | What it holds |
| --- | --- |
| `extract/sulfur.csv` | Heat capacity, entropy, heat content and Gibbs energy function of the stable form of sulfur from 298.15 K to 500 K (page 104) |
| `extract/carbon.csv` | The same for graphite (page 76) and diamond (page 77) up to 1600 K, with the Gibbs energy of formation |
| `extract/values.csv` | Volumes, entropies and the Gibbs energy at 298.15 K with their uncertainty (pages 5 and 8), and the heat of melting of sulfur (page 104) |

The first typing came from the text layer of the PDF file, by a program, with a few letters of that layer mended that stood for digits. The second typing was done from the pictures of the five pages. The two agree. No person has compared them with the pages.

## Uncertainty

- The report gives an uncertainty for the values at 298.15 K: `extract/values.csv` has it. For a value from a calorimeter it is twice the standard deviation of the mean (page 3). The tables at higher temperatures have none.
- The Gibbs energy of diamond has one digit after the point. The entropies of the two forms and 1.9 kJ/mol give 2.9 kJ/mol, with an uncertainty of 0.1 kJ/mol.
- The two forms of sulfur differ by 1.09 J/(mol K) at 368.3 K. The entropies have two digits after the point, so the difference has an uncertainty of 0.01 J/(mol K) from the rounding alone.
