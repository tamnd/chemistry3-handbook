# Citation

U.S. Chemical Safety and Hazard Investigation Board, *Laboratory Incidents, January 2001 to July 2018*, prepared on 16 August 2018, 8 pages, <https://www.csb.gov/assets/1/6/csb_laboratory_incident_data.pdf>. The book reference is `csblabincidents2018`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/incidents.csv` | all 8 pages | 261 incidents in the order of the list: year, month, kind of place, dead, injured |

The column `kind` is ours. The place is a `school` when its name has one of the words School, Schools, Academy or Prep, and a `university` when it has University, College, Institute of Technology, Polytechnic or Virginia Tech. All the rest is `other`: companies, hospitals, laboratories of the state, one museum and two churches.

## What is left out

The names of the places, their towns and the day of the month. The book needs none of them, and nobody should find an accident of a neighbour in it.

## Uncertainty

- The Board writes on the first page that it has its information from many sources, among them the media and the National Response Center, that not all incidents were verified a second time, and that there may have been more. So the count of a year says how many incidents the Board heard of, and not how many there were.
- The list does not say what happened. An incident with nobody hurt may still have destroyed a room.
- The title ends with July 2018, but the last incident is of August 2018.
- The kind of place comes from the words of a name. A school whose name has none of our words counts as `other` or as `university`.
- One incident of December 2007, at a chemical factory with the word Laboratories in its name, has 4 of the 10 dead and 14 of the injured. It was no laboratory, and the report of the Board on it (`csbreactor2009`) counts 32 injured. A single line can weigh as much as many others.
