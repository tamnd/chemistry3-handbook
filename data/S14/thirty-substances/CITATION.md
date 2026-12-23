# Citation

Thirty substances of four kinds, and ten more for the data lab: where they melt and boil, their density, whether water dissolves them and whether they let a current through. S14, Chapter 12, uses them in `lab:des-ten-unknowns`, in figures and in problems.

| Reference in `refs/` | What we took | Where |
| --- | --- | --- |
| `pubchem2026` | melting points, boiling points, densities and the solubility in water | <https://pubchem.ncbi.nlm.nih.gov/>, the part "Experimental Properties" of 40 records; the number of each record is in `extract/as-printed.csv` |
| `rossini1952` | a second value for 36 temperatures, and from here the boiling point of KCl, the melting point of CaF₂ and the temperature at which AlCl₃ goes to gas | Circular 500, Series II, <https://doi.org/10.6028/NBS.CIRC.500>, the pages in `extract/second-source.csv` |
| `robie1995`, `schneider1963` | the melting points of KCl, KBr, NaF and MgO, the same as in `data/S14/eight-salts` | see there |
| `janz1968` | the conductance of nine molten salts, in S/cm | NSRDS-NBS 15, <https://nvlpubs.nist.gov/nistpubs/legacy/NSRDS/nbsnsrds15.pdf>, the table of each salt |
| `okada2012` | the resistivity of liquid silicon where it melts, 0.75 µΩ m, which is 13,300 S/cm | first page of the preprint, <https://arxiv.org/abs/1201.0401> |
| `rhim2001` | the resistivity of liquid germanium where it melts, 60 µΩ cm, which is 16,700 S/cm | page 496, <https://ntrs.nasa.gov/citations/20010057302> |
| `wikipediaresistivity2026` | whether an element lets a current through near room temperature | the table of the page |
| `wikipediaaluminiumchloride2026` | molten aluminium chloride conducts poorly | the part on the structure |
| `robie1995`, `janaf1998` | a second value for nitrogen and for silicon | the page of each substance |

## Files

| File | What it holds |
| --- | --- |
| `extract/thirty.csv` | the thirty substances with the name of their structure. Temperatures are in whole degrees Celsius. An empty place under `melts_C` means that the solid goes to gas or breaks up before it melts at normal pressure |
| `extract/unknowns.csv` | the ten substances of the data lab, with the letter of the card |
| `extract/as-printed.csv` | the words of the records from which we took the values, so that a program can find them again |
| `extract/second-source.csv` | the same temperatures from a second source |

## What the words mean

- *In water*: "yes" is at least 1 g in 100 g of water near room temperature, "a little" is at least 0.1 g, "no" is less. Two rows have no number in PubChem: silver chloride and gallium with iron. Their word is general knowledge.
- *Liquid conducts*: "yes" is more than 1 S/cm, "hardly" is less than 0.01 S/cm. "Not found" means that we have read no measurement. "No liquid" means that the solid goes to gas or breaks up first.
- *Source `general`*: we have read no measurement for this substance. The word is what schoolbooks say about the kind, so such a row is no test of the rule. The chapter says this too.

## Two readings

A program compared each value of PubChem with the words of the record, and `fetch.py --check` compares the rounded value with these words. The values of Circular 500 and of the report on molten salts were read from the text and from pictures of the pages, by one reader. No person has compared the tables with the sources.

## Uncertainty

- Below 1000 °C the two sources agree within 10 degrees, but not for all boiling points of salts. Potassium bromide boils at 1435 °C in PubChem and at 1383 °C in Circular 500.
- Above 2000 °C values can differ by hundreds of degrees. The records of PubChem give 2355 and 3265 °C for the boiling point of silicon. We took 3265, because the JANAF tables have 3505 K. Quartz has 2230 and 2950 °C, and tungsten 5555 and 5900 °C.
- Magnesium oxide has 2800, 2825 and 2852 °C as its melting point. We took the last one, as Chapter 2 does.
- Sulfur has three melting points, 107 to 119 °C, because the solid has more than one form. Sugar turns brown and breaks up between 160 and 186 °C.
- Sodium chloride melts at 801 °C in the newer sources and at 808 °C in Circular 500.
- The density of nitrogen, ammonia, methanol, water, mercury and tin(IV) chloride is that of the liquid, and the others are of the solid.
