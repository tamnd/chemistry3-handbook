# spread-of-s

How far do you know a standard deviation from a few readings? The program is for Section 3.5 of F3 (docs/plan/volumes/F3.md, Chapter 3). It draws many samples from one bell curve whose true standard deviation is 1. For each sample it takes s, with N - 1 in the denominator. Then it compares the heap of s values with the exact law. The moving figure `spread-of-s` runs the model in the page.

The readings are simulated, with a seed. No measurement is in them.

For a bell the sum of the squared distances, (N - 1)s², has the law of chi squared with N - 1 degrees of freedom. So the height of the law of s is

    f(s) = 2 (k/2)^(k/2) / Gamma(k/2) s^(k-1) exp(-k s²/2),  with k = N - 1.

The part of the samples below s comes from a chain that goes up by two degrees of freedom at each step. It starts at the error function for an even N and at 1 - exp(-s²(N - 1)/2) for an odd N.

What it leaves out: real readings are not always from a bell, they come in steps of the last digit, and one reading can have a push that it shares with the next. The law does not hold then.

## Run

```sh
cd sims
go run ./F3/spread-of-s
go run ./F3/spread-of-s -n 30
go run ./F3/spread-of-s -n 2 -samples 100000 -seed 7 -out /tmp/s
```

Flags: `-n` (readings in each sample, 2 to 100), `-samples` (1 to 100000), `-seed` and `-out` (the output folder).

The command prints the mean of s, its scatter, and the parts of the samples below 1 and below 0.5, each beside the exact value. With `-out` it writes `bars.csv`: how many s lie in each step of 0.05, and how many the law expects. The last row has everything above 3.95.

The error is that of counting. A part p from M samples is uncertain by about sqrt(p(1 - p)/M), so 0.015 for one half of 1000 samples. The exact values are good to 12 digits.

## Tests

- The scatter of s as a part of its mean against Table E.1 of the Guide to the expression of uncertainty in measurement (JCGM 100:2008) for N from 2 to 50, to the full percent that the table gives.
- The two shares of Section 3.5: 63 of 100 samples of three below the true value, and 22 of 100 below half of it.
- The area under the law is the share, and the whole area is 1, for N from 2 to 100.
- 40000 samples for each of five N against the law: chi squared over the bars, the mean of s, its scatter, and the mean of s², which is 1.
