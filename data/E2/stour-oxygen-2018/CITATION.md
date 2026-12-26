# Citation

Environment Agency, Hydrology Data Service, station E02254A, River Stour at Bures Mill, England. Dissolved oxygen, water temperature and chlorophyll, one value each half hour. <https://environment.data.gov.uk/hydrology/>. Read on 2026-12-24. Book reference `eastour2018`.

## What it holds

`extract/three-weeks.csv`: 1008 rows from 2018-08-31 00:01 to 2018-09-20 23:31, with the time, the oxygen in mg/L, its share of the saturation in percent, the temperature in °C and the chlorophyll in µg/L. Nothing is left out and nothing is smoothed. `fetch.py DIR` gets the four files again and builds the same table.

The river has two names on the map of England. This Stour flows between Essex and Suffolk to the North Sea.

## Uncertainty

- The service marks each of these values "Unchecked". Nobody at the agency has looked for a dirty or drifting sensor.
- The pages of the service that we read do not name the time zone of the values. Greenwich time is the usual one for such records in England. In September the clocks on the wall were then one hour ahead. We print the times as they stand in the file.
- The chlorophyll comes from a glow that the sensor sees, and not from a sample in a laboratory. It shows well when the green comes and goes. Its size can be wrong by much.
- The share of the saturation is computed by the instrument. We compared it with the oxygen, the temperature and Table 6.2-2 of the USGS (`data/A1/oxygen-in-water`), and `fetch.py` prints the largest difference.
- One sensor stands at one place and one depth.
