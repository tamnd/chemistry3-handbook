# Citation

**Measured by others.** L. Candanedo, "Occupancy Detection" [data set], UCI Machine Learning Repository (2016), <https://doi.org/10.24432/C5X01N>. The page of the data set names this paper: L. M. Candanedo and V. Feldheim, "Accurate occupancy detection of an office room from light, temperature, humidity and CO2 measurements using statistical learning models", Energy and Buildings 112 (2016) 28 to 39. We have not read the paper. All that we say about the room comes from the page and from the files.

## What it is

The carbon dioxide in an office, once a minute, in February 2015. The three files of the source have 20 560 rows, and two gaps of a few hours and of one day. `extract/room-co2.csv` has the five evenings of 2, 3, 5, 6 and 9 February from 17:30 to 23:59, with the columns date, time, carbon dioxide in ppm, and 1 or 0 for "somebody was in the room" (from pictures, says the page).

`fetch.py DIR` takes the source and makes the file again. `fetch.py --check` tests the numbers of the lab `lab:tim-room`, without the network.

## Uncertainty

The page gives no uncertainty for the sensor of the carbon dioxide. The numbers of one minute jump by a few ppm. A wrong zero of the sensor would not matter for the mean time, as long as it stays the same and as long as the value outside is read with the same sensor. The value outside was not measured. We take 440 ppm, because on 2, 5 and 6 February the room goes down to between 440 and 450 ppm and stays there. The page gives no volume of the room, no number of people, and nothing about doors, windows or a fan.
