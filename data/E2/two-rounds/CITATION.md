# Citation

U.S. Environmental Protection Agency, *Occurrence Data from the Unregulated Contaminant Monitoring Rule*, third round (2013 to 2016) and fifth round (results from January 2023 to the release of July 2026), read on 24 December 2026. <https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule>

The book reference is `epaucmr2026` in `refs/epaucmr2026.yaml`.

## What was measured

PFOA in the water that leaves public water works in the United States. In the third round a laboratory reported each value from 20 ng/L on, and in the fifth from 4 ng/L on. All that was lower stands in the files without a number.

| File | What it holds |
| --- | --- |
| `extract/first-round.csv` | the 35,151 results of the third round for the 4435 water works that are in both rounds: each value, and how often it comes |
| `extract/second-round.csv` | the same for the 36,939 results of the fifth round |
| `extract/works.csv` | one line for each of the 4435 water works: how many results, how many with a number, and the highest, in both rounds. The names are left out |
| `extract/thirty.csv` | the thirty results of the fifth round at one water works in the east of the country, for twelve places where water goes into the pipes. The places have letters in place of their numbers |

## Uncertainty

- The files give no uncertainty for a single result. The reporting limits are chosen so that three laboratories in four can be expected to meet them with 95 percent confidence.
- The two rounds are not two readings of one thing. Places, months and laboratories are not all the same.
- All large water works had to take part, and of the small ones not all.
- The third round gives its values with up to four digits, and the fifth with two or three.
