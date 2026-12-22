# scatter

How far do the means of many people scatter, and how often is the true value inside the interval that each of them gives? The program is for Section 3.6 of F3 (docs/plan/volumes/F3.md, Chapter 3), and Chapter 7 uses its last line. Each person takes N readings of the same thing and writes down the mean and s. One reading scatters by 1 and the true value is 0.

The readings are simulated, with a seed. No measurement is in them.

A push g can be common to all readings of one person. It is drawn anew for each person, from a bell of the width p. So a reading is g + e with e from a bell of the width 1. Then the means scatter by

    sqrt(p² + 1/N),

and without a push this is 1/sqrt(N). The distance of the mean from the true value, divided by s/sqrt(N), follows the law of Student with N - 1 degrees of freedom. With a push the distance is wider by sqrt(1 + N p²) while s stays the same, so the part of the people whose interval of k times s/sqrt(N) holds the true value is

    P( |t| < k / sqrt(1 + N p²) ).

What it leaves out: real readings are not always from a bell and they come in steps of the last digit. A drift, where only neighbours share a push, is not in the program either.

## Run

```sh
cd sims
go run ./F3/scatter
go run ./F3/scatter -n 250 -push 0.21
go run ./F3/scatter -n 3 -people 100000 -seed 7 -out /tmp/scatter
```

Flags: `-n` (readings of each person, 2 to 1000), `-people` (1 to 100000, and not more than 20 million readings in all), `-push` (0 to 100, as a part of the scatter of one reading), `-seed` and `-out` (the output folder).

The command prints the scatter of the means and two shares, each beside the exact value: the true value within s/sqrt(N) of the mean, and within t95 times s/sqrt(N). With `-out` it writes `people.csv` with one row for each person: the mean, s, and a 1 or a 0 for each of the two intervals.

The error is that of counting. A part p of M people is uncertain by sqrt(p(1 - p)/M), so 0.015 for 0.6 of 1000 people, and the scatter of the means is uncertain by a part 1/sqrt(2M) of itself.

## Tests

- The numbers of Sections 3.4 and 3.6: one fifth for 25 readings, and 0.0022, 0.0076 and 0.0083 g for the means of coins.
- The law of Student against its closed forms for 1 to 4 degrees of freedom, and t95 against the table (12.71, 4.30, 3.18, 2.78 and so on).
- 20000 people for each of seven cases, two of them with a push: the scatter of the means and both shares agree with the law within four times the error of counting.
