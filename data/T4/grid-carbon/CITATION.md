# Citation

Our World in Data, *Carbon intensity of electricity generation*, <https://ourworldindata.org/grapher/carbon-intensity-electricity>, read on 2026-12-28. The numbers are those of Ember and of the Energy Institute. The book reference is `owidcarbonintensity2026`.

## What it is

How many grams of carbon dioxide come with one kilowatt hour of electricity, for thirteen countries and the world, for each year from 2000 to 2025. It is the source of the moving figure "Set the current" and of a problem in Chapter 13 of volume T4, "Industry as an Ecosystem".

## Files

| File | What it holds |
| --- | --- |
| `extract/grid.csv` | Place; year; grams of carbon dioxide equivalent for a kilowatt hour that was made there |

## What to know before you use it

- The number counts the whole life of a power station, so also the building and the fuel on its way. Water, wind and sun are therefore not zero.
- Other greenhouse gases are counted in, as the carbon dioxide that would warm as much.
- It is the mean of what a country makes. Electricity that is bought from a neighbour is not in it, and a single hour can be far away from the mean of the year.
- Iceland ends in 2024.

## Uncertainty

- The chart gives no error. The number of a year is corrected when the statistics of a country are, so the last year can still move by some grams.

## Who has read the numbers

A program copied them from the chart, and `fetch.py` compares every cell with a new download. Nobody has compared the chart with the tables of Ember.
