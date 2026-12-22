# vitamin-c-clock

The iodine and vitamin C clock of P2, Chapter 6, for one glass, and the plan of the home lab `lab:fas-clock` on paper. **All its times are simulated. No person has mixed these glasses yet.** The program `one-by-one` has the same clock with single molecules. This one adds what a real kitchen has: iodine molecules at the start, a temperature, the peroxide, and a second law for the slow step.

The fast step is I2 + C -> 2 I- + D, where C is vitamin C and D is dehydroascorbic acid. Two papers have two laws for the slow step:

- **2019** (Kerr, Thomson and Smith, doi 10.1098/rsos.181367): 2 I- -> I2 with the rate ks [I-]^2. The peroxide is in excess and hides in ks. The switch comes at (c0 - b0)/(ks m0^2).
- **2025** (Alsaleh, Smith and Jabbari, doi 10.1098/rsos.241340, read as arXiv 2408.04108v2): I- + P -> Q with k2, then I- + Q -> I2 with k3, and Q + P -> I- with k4. P is hydrogen peroxide and Q is hypoiodous acid. The switch comes at ln(p0/(p0 + b0 - c0))/(k2 m0), which is (c0 - b0)/(k2 m0 p0) with much peroxide.

Here c0, b0, m0 and p0 are the vitamin C, the iodine molecules, all the iodine atoms and the peroxide at the start. The two laws differ in what a reader can measure. The first has order two in iodide and does not see the peroxide. The second has order one in each.

## What is chosen and what is measured

- ks = 0.57 L/(mol s) and k2 = 0.0663 L/(mol s) are the fitted constants of the two papers. Both papers put water at 40 °C in the glass, so the program takes both constants for 40 °C. The papers do not give the temperature of the mixture itself.
- The activation energy of the slow step is an assumption, 56 kJ/mol. It is the value for hydrogen peroxide with iodide in a teaching text of MIT OpenCourseWare (Dolhun and Shakhashiri 2012), which takes it from a book of Moelwyn-Hughes of 1947 that was not read. The primary paper (Liebhafsky and Mohammad 1933, doi 10.1021/ja01337a010) was not read. Neither paper on the clock has a second temperature.
- The papers say that the other steps are much faster and give no value. k1/ks = 10^4 in the first law, and k3/k2 = 10^5, k4 = k2 and k1 = 100 k3 in the second, are choices of this program.
- The scatter of a time is 10 percent. The nine pairs of the paper of 2019 have 9.8 percent.

The model has no starch, no triiodide, no acid and no change of temperature while a glass waits.

## The plan of the lab

`plan.go` has the 14 glasses of 15 mL. The amounts follow the published kitchen versions of Wright (2002, doi 10.1021/ed079p40a), Kerr and others (2019) and LibreTexts, made smaller so that one run stays under the limits of `style/materials.yaml`. All 14 glasses take 40.7 mL of an iodine stock of which 45 mL hold 4.5 mL of tincture; the limit is 5 mL. The test `TestLimits` checks this.

The program computes each glass under both laws, gives each time a random factor, and does the analysis of the lab page with the readings. It repeats this 2000 times to see how precise the plan is.

## Run

```sh
cd sims
go run ./P2/vitamin-c-clock -out P2/vitamin-c-clock/out
go run ./P2/vitamin-c-clock -t 35 -c0 6 -out /tmp/clock
```

Flags: `-c0`, `-b0`, `-m0` and `-p0` (the mixture of the curves in mmol/L; the first glass of the plan), `-t` (22 °C), `-ea` (56 kJ/mol), `-scatter` (0.10), `-runs` (2000), `-seed` (14) and `-out` (the output folder).

## Output

- `curve-2019.csv` and `curve-2025.csv`: the time in s and the concentrations in mmol/L of one mixture under each law.
- `readings-simulated.csv`: the 14 glasses, the amounts, and for each law the exact time of the program and one simulated reading with scatter.
- `summary.json`: the parameters, the switch and the formula, the analysis of that one set of readings, and the mean and the spread of the results of 2000 sets.

The first line of each CSV file says `simulated by` and the command. `out/` has the output of the first command above.

## Values

The first glass switches at 480 s under the law of 2019 and at 150 s under the law of 2025. At 22 °C the constants are 3.7 times smaller than at 40 °C. So a reader must expect between two and nine minutes, and the first glass sets the scale.

One set of simulated readings gives the order in iodide 2.07 ± 0.21 or 1.07 ± 0.21, and the order in peroxide 0.14 ± 0.18 or 1.15 ± 0.18. So the plan can tell the two laws apart. The activation energy comes out within ±4 kJ/mol. The mean of three glasses of a new mixture is within 15 percent of its prediction in 96 of 100 sets.

## Tests

- The switch comes closer to the formula of each paper with faster fast steps, and is within 1 percent of it at the values of the program (0.38 and 0.12 percent).
- Iodine atoms and vitamin C keep their number to 1e-10 mmol/L.
- With no iodine molecules at the start and at 40 °C the first law is the smooth clock of `one-by-one`, to 1e-9.
- One constant for the nine mixtures of 2019, each measured twice, gives 0.575 L/(mol s); the paper has 0.57.
- Half the peroxide leaves the wait the same under the first law and doubles it under the second. Twice the iodine gives a quarter and a half.
- Two temperatures give back the activation energy.
- With no scatter the analysis of the plan gives back the orders, the activation energy and b0.
- The plan stays inside the limits of the materials, `out/` is what the program writes now, and bad flags give an error.
