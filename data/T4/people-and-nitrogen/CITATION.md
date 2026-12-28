# Citation

Four charts of Our World in Data, read on 2026-12-28:

- *World population with and without synthetic nitrogen fertilizers*, <https://ourworldindata.org/grapher/world-population-with-and-without-fertilizer>, after Erisman and others, *Nature Geoscience* **1**, 636 (2008), <https://doi.org/10.1038/ngeo325>. The book reference is `owidpeoplefed2026`.
- *Fertilizer use by nutrient*, <https://ourworldindata.org/grapher/fertilizer-use-nutrient>, numbers of the Food and Agriculture Organization. The book reference is `owidfertilizer2026`.
- *Nitrogen use efficiency*, <https://ourworldindata.org/grapher/nitrogen-use-efficiency>, after Lassaletta and others, *Environmental Research Letters* (2014). The book reference is `owidnue2026`.
- *Protein efficiency of meat and dairy production*, <https://ourworldindata.org/grapher/protein-efficiency-of-meat-and-dairy-production>, after Alexander and others, *Global Environmental Change* (2016). The book reference is `owidfeedprotein2026`.

## What it is

The people of the world since 1900, how many of them were fed with nitrogen from a works by one estimate, the nitrogen of fertilizer since 1961, the use of nitrogen on the fields of ten countries from 1961 to 2014, and the share of the protein of the feed that six products keep. Chapter 5 of volume T4, "Nitric Acid and Fertilizer", uses them in two graphs, one lab and some problems.

## Files

| File | What it holds |
| --- | --- |
| `extract/world.csv` | Year; people; people fed with nitrogen from a works, by the estimate; nitrogen of fertilizer in tonnes |
| `extract/use-efficiency.csv` | Country; year; nitrogen in the harvest over nitrogen given to the fields, in percent |
| `extract/protein-kept.csv` | Product; protein in it over protein in the feed, in percent |

## What to know before you use it

- The people who are fed with nitrogen from a works are an estimate and no count. Erisman and others gave 48 percent for 2008. The makers of the chart took the same 48 percent for all later years.
- A use efficiency above 100 percent is no mistake. The harvest then takes more nitrogen than the field is given, and the soil loses it.
- An empty cell means that the source has no number for this year.
- The chart on protein has one number for each product and no year of the harvest. The year 2013 of the chart is left out here.

## Uncertainty

- The sources of the four charts give no error in these tables. Other estimates of the share of people who are fed with nitrogen from a works go from 30 to 50 percent.
- The use of nitrogen of one country jumps by several percent from year to year with the weather and with the way of counting. The chapter prints means of five years.

## Who has read the numbers

A program copied them from the charts, and `fetch.py` compares every cell with a new download. Nobody has compared the charts with the papers behind them.
