# Citation

U.S. Department of Agriculture, Agricultural Research Service, *FoodData Central*, SR Legacy, April 2018, <https://fdc.nal.usda.gov/download-datasets/>, read on 2026-12-27.

The book reference is `usdafdc2025` in `refs/usdafdc2025.yaml`.

## What it holds

`extract/foods.csv` has nine foods. For each it gives what is in 100 g of the food as it is eaten: water, protein, fat, carbohydrate, ash, fibre, starch, five sugars, and three metals in milligrams. An empty field means that the record has no value. A zero is a zero of the record.

White sugar, honey, jam and white bread also stand in `data/E3/foods-composition`. They are the same four records there, with the same numbers.

`extract/portions.csv` has the mass of the household measures of the same nine records, such as a teaspoon or a slice. They are measures of the United States.

The downloaded file `FoodData_Central_sr_legacy_food_csv_2018-04.zip` has the SHA-256 `b80817294b8850530aaedf2e515c02593b1824f763a0ff356e5c2081643e6fd0`.

## Uncertainty

- *Carbohydrate* is no measurement. The tables take 100 g and subtract water, protein, fat and ash. So every fault of the four others ends in it.
- A food is not a pure substance. A honey changes with the flowers, and a loaf with the baker. One row stands for many samples, and for some values of it there was one sample only. The 3.1 g of galactose in honey is such a value.
- The bread and the rice are records of products in the United States, not of the loaf on your table.
