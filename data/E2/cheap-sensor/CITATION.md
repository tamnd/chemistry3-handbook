# Citation

K. K. Barkjohn, B. Gantt and A. L. Clements, *Development and application of a United States-wide correction for PM2.5 data collected with the PurpleAir sensor*, Atmospheric Measurement Techniques 14, 4617 to 4637 (2021), <https://doi.org/10.5194/amt-14-4617-2021>. The data: U.S. Environmental Protection Agency, <https://doi.org/10.23719/1522388>, read on 24 December 2026.

The book reference is `barkjohn2021` in `refs/barkjohn2021.yaml`.

## What was measured

In the United States 49 cheap sensors in 15 states hung beside public stations from September 2017 to January 2020. At some stations two or three sensors hung, so the stations are fewer, about 40. Both give the mean of a day for the mass of all grains up to 2.5 µm.

| Column of `extract/days.csv` | What it holds |
| --- | --- |
| `day` | the day |
| `place` | a short name of the sensor, as in the paper. It is not a place: IA1 and IA2, for example, hung at one station |
| `station_ug_m3` | the station: a filter that is weighed, or an instrument that the law takes as equal to it |
| `sensor_ug_m3` | the sensor as it is sold (the column that the maker calls "cf_1"), the mean of its two counters |
| `humidity_percent` | relative humidity inside the case of the sensor, which is drier and warmer than the air outside |
| `temperature_C` | temperature inside the case |

## Uncertainty

- The authors left out days on which the two counters of a sensor disagreed. So the table shows good sensors on good days.
- Each line is a pair of one sensor and one instrument of the station. A station with two instruments gives two lines for one sensor and one day, and a station with two sensors gives its number to both.
- We left out 184 pairs in which one of the four numbers is missing.
- The station has an error of its own, which the file does not give.
- Many places are in the states that already had both instruments. The places are no fair sample of the country, as the authors say themselves.
