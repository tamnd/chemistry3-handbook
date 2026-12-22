# pour

The ten pours of the opening of F2, Chapter 4, a thousand times over (docs/plan/volumes/F2.md, Chapter 4). A tool has a line for 100 mL that is in the wrong place, and an eye and a hand slip a little at each pour. The program shows what more pours cure and what they do not, and how often a test of N pours finds the fault of the tool.

The pours are simulated, with a seed. No measurement is in them.

One pour of 100 mL is the sum of k strokes. A jug needs one stroke and a syringe of 10 mL needs ten. Each stroke has an error of its own from a bell of the width u, and the same error b from the line. Then

    lean of a pour             k b
    scatter of a pour          sqrt(k) u
    scatter of the mean of N   sqrt(k) u / sqrt(N).

A test is what a person can do: N pours, their mean and their standard deviation s. The test catches the tool when the mean is 3 or more times s/sqrt(N) away from 100 mL. This is the rule of the home lab in Section 4.10. The exact part of the tests that do so is an integral over the law of s, and for b = 0 it is the law of Student.

What it leaves out: the errors of a real hand need not be a bell, and a hand learns while it pours. The balance is taken as right, and so is the density of the water. In the pictures of the chapter the slips come from even ranges, in millimetres of height, so their numbers are not the numbers of this program.

## Run

```sh
cd sims
go run ./F2/pour
go run ./F2/pour -n 100
go run ./F2/pour -strokes 10 -slip 0.1 -line 0.1 -n 5 -out /tmp/pour
```

Flags: `-n` (pours in one test, 2 to 1000), `-slip` and `-line` (u and b of one stroke, in mL), `-strokes` (k, 1 to 1000), `-tests` (1 to 100000, and not more than 20 million strokes in all), `-seed` and `-out` (the output folder).

The command prints the middle of the means, the scatter of one pour and of the mean, and the part of the tests that catch the tool, each beside the exact value. With `-out` it writes `tests.csv` with the mean, s and a 1 or a 0 for each test.

The error is that of counting. The scatter of the means from M tests is uncertain by a part 1/sqrt(2M) of itself, and a part p by sqrt(p(1 - p)/M), so 0.016 for one half of 1000 tests.

## Tests

- A slip of 3 mL gives 3 mL for one pour and 1.5, 0.95 and 0.3 mL for the mean of 4, 10 and 100. Ten strokes with 0.1 mL each scatter by 0.32 mL, and a line that is 0.1 mL off makes 1 mL of them.
- The part that is caught without a lean against the law of Student for 2 to 1000 pours.
- 20000 tests for each of five cases, two of them with several strokes: middle, both scatters and the part that is caught, within four times the error of counting.
