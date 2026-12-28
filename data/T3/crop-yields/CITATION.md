# Citation

Hannah Ritchie, Pablo Rosado and Max Roser, "Crop Yields", Our World in Data, <https://ourworldindata.org/crop-yields>. The book reference is `owidcropyields2026`.

| Crop | Table | Where the numbers come from |
| --- | --- | --- |
| cane | <https://ourworldindata.org/grapher/sugar-cane-yields.csv> | Food and Agriculture Organization of the United Nations (2025), with major processing by Our World in Data |
| beet | <https://ourworldindata.org/grapher/sugar-beet-yields.csv> | the same; the rows of the United Kingdom have a further source, and they are not used here |
| maize | <https://ourworldindata.org/grapher/maize-yields.csv> | the same, and for the United States the National Agricultural Statistics Service of its Department of Agriculture (2026) |

## What the columns hold

`extract/yields.csv`: the crop, the country or the world, the year, and `t_per_ha`, the tonnes that were harvested from one hectare in this year. The mass is the fresh mass: cane and beet have about three quarters of water, and grain of maize has little.

## Uncertainty

- The source gives none. A country counts, estimates or reports in its own way, and the ways are not equally good.
- The yield is a mean over a whole country. A single field can be far away from it.
- In some countries cane stands for more than one year before it is cut. The number is for a hectare that was harvested.
- Our World in Data renews the tables. The checksums belong to the files of 2026-12-28.
