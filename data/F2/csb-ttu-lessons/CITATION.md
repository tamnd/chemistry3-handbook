# Citation

U.S. Chemical Safety and Hazard Investigation Board, *Texas Tech University Laboratory Explosion*, Case Study No. 2010-05-I-TX, released on 19 October 2011, 23 pages, <https://www.csb.gov/assets/1/20/CSB_Study_TTU_.pdf>. The book reference is `csb2011`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/facts.csv` | pages 4, 5, 12, 13, 14 and 15 | 14 facts of the report in the words of this book, each with its page |
| `extract/slices.csv` | our choice | the names of the six slices of Chapter 1 of F2, and 0 for "on none of the six" |
| `extract/our-sorting.csv` | our choice | the slice on which we put each fact |

The page is the number printed at the foot of the page, and it is the same as the number of the page in the file.

## What is left out

The facts do not name the substance, the method or what was done with the solid, and they name no person. This is a rule of the book, and the lab does not need them.

## Uncertainty

- The choice of 14 facts is ours. The report has many more, and another reader would choose others. So a count of the facts says something about the list, and nothing about how much each hole weighed.
- Fact 2 speaks of the students whom the Board asked, and not of all students in the groups.
- The report says of much of the month before the accident that it is known from interviews, because little was written down.
- `fetch.py` looks for words of each fact on its page in the text layer of the file. No person has compared the list with the report yet.
