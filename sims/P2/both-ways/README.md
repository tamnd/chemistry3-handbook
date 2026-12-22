# both-ways

Molecules that change from A to B and back, one by one (P2, Chapter 5). The question is where such a crowd stops, and whether the molecules stop too. **All output is simulated.**

In a short time dt each A turns into B with the chance kf dt, and each B turns back with the chance kb dt. The program draws the time to the next change and then its direction, which is the direct method of Gillespie (`sims/chem/kin.Counts`). No step of time is chosen, so there is no error from a step.

Each molecule goes its own way, so the law is known. From a start with only A, the chance that a molecule is B at the time t is kf/(kf + kb) times 1 - exp(-(kf + kb)t). The number of B follows the binomial law with this chance p: its mean is np and its variance is np(1 - p). At the end the ratio B/A of the means is kf/kb.

## The error

The only error is chance. With the standard flags the ratio of 500 boxes has a standard error of 0.018 with 100 molecules in each box, and of 0.002 with 10,000. One box alone goes up and down round the mean: its part of B has a standard deviation of 0.047 with 100 molecules and of 0.0047 with 10,000.

## What is left out

- The molecules have no place and do not meet. Each one changes alone, so this is a reaction of the first order in both directions.
- The chances stay the same all the time. In a real glass the temperature can change while the reaction runs.
- kf and kb are choices of this program and belong to no real substance.

## Run

```sh
cd sims
go run ./P2/both-ways -out P2/both-ways/out/from-a
go run ./P2/both-ways -start 1 -out P2/both-ways/out/from-b
go run ./P2/both-ways -kf 0.4 -kb 0.2 -out /tmp/faster
```

Flags: `-n` (the numbers of molecules, one box for each; 100,10000), `-kf` (1/s; 0.2), `-kb` (1/s; 0.1), `-start` (the part that is B at the start; 0), `-end` (the last time, s; 60), `-runs` (how many boxes of each size for the mean and the variance; 500), `-seed` (1864) and `-out` (the output folder).

Double both chances: the crowd arrives sooner, and it stops at the same place. Then double only kf, and the place moves. With `-n 10` you see how little a small crowd keeps to the law.

## Output

- `run.csv`: the part that is B in one box of each size, with the law.
- `changes-100.csv`, `changes-10000.csv`: how many molecules change in each second, forward and backward. At the end both numbers are the same and not zero.
- `summary.json`: the parameters, and for each size the mean, the variance and the ratio B/A with its error and the law.

`out/` has the output of the first two commands above.

## Values

With 10,000 molecules the ratio at the end is 2.001 from a start with only A and 1.999 from a start with only B, both with an error of 0.002. The law gives 2. In the first 3 s about 1530 molecules change forward in each second and 215 backward. At the end it is about 670 each way.

## Tests

- The mean and the variance of 2000 boxes meet the law within four standard errors: early, half way and at the end, for four boxes, one of them with no way back.
- The ratio of the means is kf/kb within four standard errors, for 60 and for 1000 molecules and from both sides.
- In a crowd at rest, as many changes go one way as the other, and their number is that of the law.
- No molecule is lost. `out/` is what the program writes now, and bad flags give an error.
