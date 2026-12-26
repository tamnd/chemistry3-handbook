# Citation

The volume F6, *History of Chemistry to 1945*, <https://github.com/tamnd/chemistry3-handbook>: the lists of people in `data/F6/people` and the lists of sources of Chapters 1 to 13, as they stood on 24 December 2026.

## Files

- `extract/names.csv`: one row for each name of a list. `who` is *woman*, *man*, *no name* or *not known*. `place` is where the work was done: *Europe*, *North America*, *elsewhere* or *not known*.
- `extract/sources.csv`: one row for each source that at least one chapter cites. `year` is the year that the list of references gives, and `language` is the language in which we read it.

## The rule of the count

- A person counts once in each chapter that lists her. So Robert Boyle counts three times.
- A row with two or three names counts as two or three. A group without a name, such as "the women at the sorting table", counts as one.
- A person whom we know only through somebody else, such as "the wife of Cheng Wei", counts as *no name*.
- With several places, a place outside Europe and North America decides. So the place is where a person worked, and not where she came from.
- A translation counts under the language of the translation.

## Uncertainty

- One person decided on each row, by reading. A second person has not counted.
- *Not known* means that a source gives only the first letter of a first name.
- A count of rows is not a count of people. One row "those who carried the ice" can be twenty people.
- The lists can still change after the day of the count. `fetch.py --check` prints a note when a list has moved by more than three rows.
