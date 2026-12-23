# Citation

A normal 15 July at two airports in California, hour by hour. S14, Chapter 10, compares them in the figure of coast and desert.

M. Palecki, I. Durre, S. Applequist, A. Arguez and J. Lawrimore, *U.S. Hourly Climate Normals (1991-2020)*, NOAA National Centers for Environmental Information, 2021, doi:[10.25921/e3zh-ag77](https://doi.org/10.25921/e3zh-ag77). Read on 2026-12-23. The book reference is `palecki2021`.

| Column | Station | Place | Height |
| --- | --- | --- | --- |
| `san_diego_C` | USW00023188, San Diego Lindbergh Field | 32.73 degrees north, 117.18 west | 4.6 m |
| `imperial_C` | USW00003144, Imperial County Airport | 32.83 degrees north, 115.58 west | 17.7 m below the sea |

`extract/hours.csv` has one line for each hour of the day, in the time of the station. Each number is the mean temperature of the years 1991 to 2020 for this hour, in degrees Celsius.

## Uncertainty

- The table of the source has one decimal and gives no error for these values.
- Each value is a mean of thirty years. A single 15 July can be many degrees warmer or colder, and the table does not show by how much.
- Each column is one place, an airport. The heights differ by 22 m, and this changes the temperature by about 0.1 degrees, far less than the difference in the figure.
- The desert has more differences from the coast than the distance to the water: clouds, wind and dry air. The notes of Chapter 10 say so.
