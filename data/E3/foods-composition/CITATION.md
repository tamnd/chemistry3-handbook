# Citation

U.S. Department of Agriculture, Agricultural Research Service, FoodData Central, SR Legacy, April 2018, <https://fdc.nal.usda.gov/download-datasets/>. Book reference `usdafdc2025`.

## What it holds

`extract/foods.csv`: grams of water, protein, fat, carbohydrate, sugar and ash, and milligrams of sodium, in 100 g of 21 foods. The number of the record stands in the first column. An empty field means that the record has no value. `fetch.py DIR` writes the file from the zip file of the agency.

## Uncertainty

A record is a mean of a few samples from shops in the United States, or a value from a maker or a recipe. Another bread or ham has other numbers. The carbohydrate is what is left when the other parts are taken from 100 g.
