# Citation

Nobel Prize Outreach, *The Nobel Prize API*, version 2.1, list of the laureates in chemistry (`nobelapi2026` in `refs/`), <https://api.nobelprize.org/2.1/laureates?limit=300&nobelPrizeCategory=che>. Read on 24 December 2026.

## Files

- `extract/laureates.csv`: one row for each person with a Nobel Prize in Chemistry of the years 1901 to 1945. `prize_year` is the year of the prize, and `awarded` is the year in which it was decided. `gender` has the two words of the source, *male* and *female*. `birth_country` is the state at the time of the birth, and `birth_country_now` the state of today. `work_country` is the country of the place of work at the time of the prize, as the source has it. `share` is the part of the prize.

## Uncertainty

- The list is complete, because the body that gives the prize also keeps the list. It says who was chosen. It does not say who was proposed, and it does not say who did the work.
- In several years the prize was decided one year later. The prize of 1944 was decided in 1945. So the year of the prize is not always the year of the choice.
- The country of birth depends on the borders of a day. Wilhelm Ostwald was born in the Russian Empire, in a town that lies in Latvia today.
- The source gives each person one of two words for the gender. We copied them.
- One person had the source as a file and made the table with a program.
