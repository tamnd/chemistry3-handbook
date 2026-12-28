# Citation

- Wikipedia, *List of ammonium nitrate incidents and disasters*, <https://en.wikipedia.org/wiki/List_of_ammonium_nitrate_incidents_and_disasters>, read on 28 December 2026.
- To compare: G. Sin, *Applying Extreme Value Theory to a Century of Ammonium Nitrate Disasters: Persistent Safety Risks in Chemical Supply Chains*, Risk Analysis 46 (2026), e70194. doi:[10.1111/risa.70194](https://doi.org/10.1111/risa.70194)

The book references are `wikipediaammoniumnitratelist2026` and `sin2026` in `refs/`.

## What it is

The numbers behind the data lab "Quiet years" of Chapter 14 of volume T4, "Living Beside a Plant": in which years a store or a load of ammonium nitrate caused an accident in which at least one person died, from 1916 to 2022.

## The rule for a row

- At least one person died.
- The salt was in a plant, in a store, on a ship, on a train or on a lorry.
- It was an accident. Attacks and fires that somebody set are left out, so the list of Wikipedia is longer.
- The year lies from 1916 to 2022, as in the study of Sin.

## Files

| File | What it holds |
| --- | --- |
| `extract/accidents.csv` | Year, place, country, and the kind of place: plant, store, road, rail or ship |

The file holds no amount, no cause and no number of dead, and this is on purpose. The lab needs the years only.

## Uncertainty

- The study of Sin counts 25 accidents with deaths in the same years, and our rule finds 23. The study has another rule and other sources. A count of this kind always depends on the rule, and the lab says so.
- An encyclopedia forgets small accidents, old accidents and accidents in countries whose newspapers few people read. So the early decades may have had more.
- For a few rows the word is our choice between two. A warehouse in a port is called `store`, and wagons in a station are called `rail`.

## Who has read the numbers

One writer read the list and chose the rows. Nobody has read it a second time yet. `fetch.py` only checks that each place stands on the page beside its year.
