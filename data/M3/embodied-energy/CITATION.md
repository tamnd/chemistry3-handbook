# Citation

- U.S. Environmental Protection Agency, documentation of the Waste Reduction Model, version 16, December 2023. Packaging: https://www.epa.gov/system/files/documents/2023-12/warm_containers_packaging_and_non-durable_goods_materials_v16_dec.pdf. Construction: https://www.epa.gov/system/files/documents/2023-12/warm_construction_materials_v16_dec.pdf. References `epawarmpackaging2023` and `epawarmconstruction2023`.
- U.S. Department of Energy, *U.S. Energy Requirements for Aluminum Production*, 2007. https://www1.eere.energy.gov/manufacturing/resources/aluminum/pdfs/al_theoretical.pdf. Reference `doe2007`.
- P. Nuss and M. J. Eckelman, "Life Cycle Assessment of Metals: A Scientific Synthesis", *PLoS ONE* 9, e101298 (2014), Table S38 of the supplement. doi:10.1371/journal.pone.0101298. Reference `nuss2014`.
- R. Eslami-Farsani and others, a review of the recycling of carbon fibre composites, 2026. doi:10.1039/d6ra03142k. Reference `eslamifarsani2026`.
- M. Buchert and others, *Recycling critical raw materials from waste electronic equipment*, Oeko-Institut, 2012. https://www.oeko.de/oekodoc/1375/2012-010-en.pdf. Reference `buchert2012`.
- M. Ercan and others, "Life Cycle Assessment of a Smartphone", 2016. doi:10.2991/ict4s-16.2016.15. Reference `ercan2016`.
- The page "Embodied energy" of Wikipedia, read in December 2026, with values of the Inventory of Carbon and Energy of the University of Bath. Reference `wikipediaembodiedenergy2026`. We did not open the inventory.

## Files

| File | Column | What it holds |
| --- | --- | --- |
| `energy.csv` | `route` | new: from the ore; scrap: all from old metal; mix: as it is sold |
| | `process`, `transport`, `low`, `high`, `unit` | the numbers as they are printed; an empty cell means that the source has none |
| `stages.csv` | `kwh_per_kg` | energy for one kilogram of aluminium, United States, 2003, with the losses of the power plants |
| `rounds.csv` | `kept` | the share of the collected mass that is new product after one round |
| `device.csv` | `amount`, `unit` | grams in one device, and the carbon dioxide of a phone |

One million Btu for a short ton is 1.163 MJ/kg. The rows were typed once and compared with the text of the sources by the same writer on 2026-12-28. The second reader of the chapter, a program and not a person, compared all rows with the sources on the same day and added eight.

## Uncertainty

- **Two sources rarely agree.** For new aluminium they give 135, 194 and 224 MJ/kg. The first has much water power, the last counts the heat that a power plant loses. A number belongs to a country, a year and a way of counting.
- **Nuss and Eckelman** give a range beside each number. It is about 25 to 50 percent wide on each side. For gold the burden of the ore is shared with other metals by price. The rows for gold, silver and palladium with the route `mix` hold the supply of the world in 2008, and some of it is old metal (gold: 35 percent). The row for neodymium is for the *oxide*; the source has none for the metal.
- **The aluminium cans in `rounds.csv`** have 1.00 because the EPA puts the loss of the melt into the energy and not into the mass. This is a rule of counting and no measured share, and no figure uses it.
- **New glass** of the EPA has 5 percent of recycled glass in it.
- **EPA** has no line for a finished tube or a window. The number for scrap aluminium comes from the makers of cans.
- **PVC** has 36.6 at the EPA and 77.2 in the encyclopedia. One reason may be the oil inside the plastic; no source that we read says it.
- **Devices.** The grams are estimates of 2012 for devices of 2010. Those of the phone are values of older mobile phones, scaled with the mass, and the neodymium is that of the loudspeakers only. Newer ones have others.
