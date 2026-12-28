# Citation

"Carbon Intensity API" for Great Britain, by the National Energy System Operator, <https://carbon-intensity.github.io/api-definitions/>. We asked the interface for the half hours of November 2025 on 2026-12-28, at `https://api.carbonintensity.org.uk/intensity/`. The book reference is `carbonintensity2026` in `refs/`.

## Files

| File | What it holds |
| --- | --- |
| `extract/half-hours-2025-11-17.csv` | the 48 half hours of one day. `begins_utc`: the beginning, in the time of the clocks of Great Britain in winter. `g_co2_per_kwh`: grams of carbon dioxide for one kilowatt hour, the value that the source calls "actual" |
| `extract/days-2025-11.csv` | the 30 days of the month, each with its lowest and its highest half hour and its mean, computed by us from the half hours |

**How we chose the day.** We looked at one month only. In it, 17 November is the day with the largest ratio of the highest to the lowest half hour, 4.48. So it is no ordinary day, and the book says so.

The source counts the burning of the fuel in large power stations, the electricity that comes from other countries, and the losses on the wires. What it takes to win the fuel and to build the plants is not in it.

## Uncertainty

The page gives none. It calls all values "indicative", and what it calls "actual" is an estimate made after the half hour, from the output of the power stations and one factor for each fuel.

An AI agent of this project made the tables with the program. No person has compared them with the source.
