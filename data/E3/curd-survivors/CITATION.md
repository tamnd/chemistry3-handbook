# Citation

`extract/rates.csv`: M. Márquez-González and colleagues, "Thermal Inactivation of Salmonella enterica and Listeria monocytogenes in Quesillo Manufactured from Raw Milk", *International Journal of Food Science* 2022, <https://doi.org/10.1155/2022/2507867>, Tables 2 and 3. Book reference `marquezgonzalez2022`.

## What it holds

- Ten rates at which living cells become fewer in fresh curd, for two bacteria at five fixed temperatures. A rate is the change of the logarithm to base ten of the count in one minute.
- For each rate its standard deviation over three repeated experiments, the time $D$ after which a tenth is left, and the two numbers that say how well a straight line fits.
- The curd had a pH of 5.72 ± 0.06 and a water activity of 0.980 ± 0.001.

The numbers were typed by hand. `fetch.py DIR` gets the open text of the paper and looks for each row in it.

## Uncertainty

- At 48 °C the standard deviation is half as large as the rate, and the authors write that they saw no real fall within an hour. The two values of $D$ at 48 °C are therefore weak.
- The line through all five values of *Listeria* gives $z$ = 10.8 °C. The paper prints 11.3 °C. The line without the value at 48 °C gives this number too, but the paper does not say that it was left out, and its own table of values from the line does not fit this line.
- One curd, one laboratory and two strains of each bacterium. The table is no rule for heating a food, and nobody may heat a food after it.
