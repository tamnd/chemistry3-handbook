# fitline

What would the slope have been on another day? The program is for Section 9.3 of F3 (docs/plan/volumes/F3.md, Chapter 9). It has a true line y = A + Bx and the places x of the points. On each simulated day every point gets a new error from a bell of the width u. The program fits the best line, takes u_B from the residuals as a chemist would, and starts the next day.

The points are simulated, with a seed. No measurement is in them. Without flags the places and the numbers are those of the vitamin C clock in the section.

With S = sum of (x - mean of x)² over the N points the exact law is

    scatter of the slopes     u / sqrt(S)
    scatter of the constants  u sqrt(1/N + (mean of x)²/S).

The distance of a slope from the true one, divided by the u_B of the same line, follows the law of Student with N - 2 degrees of freedom. So with few points u_B holds the true slope less often than 68 times in 100: 50 for three points, 61 for five.

What it leaves out: the x have no error, all points scatter alike, and the truth is a line. For real points the residuals have to test this.

## Run

```sh
cd sims
go run ./F3/fitline
go run ./F3/fitline -x 56,83,111
go run ./F3/fitline -x 1,1,1,1,1,10,10,10,10,10 -a 0 -b 1 -u 0.058 -out /tmp/lines
```

Flags: `-x` (3 to 100 places with commas, not all equal), `-a`, `-b` and `-u` (the true line and the scatter of one point), `-lines` (1 to 100000), `-seed` and `-out` (the output folder).

The command prints the scatter of the slopes and of the constants and two shares, each beside the exact value: the true slope within u_B, and within t95 times u_B. With `-out` it writes `lines.csv` with A, u_A, B and u_B of each line.

The error is that of counting. The scatter from M lines is uncertain by a part 1/sqrt(2M) of itself, so by 2 percent for 1000 lines.

## Tests

- The five points of the clock against the numbers that Sections 9.2 and 9.3 find by hand, and three plans of Section 9.7 for ten fillings of a syringe.
- 20000 days for each of four sets of places: means and scatter of slope and constant, u² from the residuals, and both shares, within four times the error of counting.
- The fit is `stat.Fit`. `TestNorris` in `chem/stat` compares it with the certified line of the reference set Norris of NIST, to eleven digits. The 36 pairs are under copyright and are not stored here. So the test is skipped unless the variable `NORRIS` has the path of the file, which NIST gives at https://www.itl.nist.gov/div898/strd/lls/data/Norris.shtml:

```sh
NORRIS=/tmp/Norris.dat go test -run Norris -v ./chem/stat
```
