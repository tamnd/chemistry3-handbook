# random-walk

A crowd that takes each step by coin (P1, Chapter 1). First the walkers are on a flat line, and the question is how far they get. Then they are heavy grains above a floor, and the question is how the crowd thins with height. **All output is simulated.**

**The line.** All walkers start at 0. At each step each one throws a coin and goes one step to the right or to the left. For a crowd without end the mean place after n steps is n(2p - 1) and the mean square of the place is n²(2p - 1)² + 4np(1 - p), where p is the chance of a step to the right. With a fair coin these are 0 and n.

**The column.** Each grain throws a fair coin: up or down by one step. A step up costs energy, so only the part exp(-m'g h/kT) of these steps succeeds. Here h is the height of the step and m' the mass of the grain less the mass of the water that it pushes aside. A grain on the floor cannot go down. This is the rule of Metropolis. When the crowd is at rest, as many grains go up from each level as come down to it, and then the crowd becomes thinner by the same factor from each level to the next. The half height is kT ln 2/(m'g).

The standard column has grains like those of Perrin in 1909: a radius of 0.212 µm, 0.2067 g/cm³ denser than water, at 20 °C.

## The error

The only error is chance. With 10,000 walkers the mean square has a standard error of 1.4 percent, and the half height one of 1 percent. A crowd four times as large halves both. In the column the size of the step makes no error once the crowd is at rest.

## What is left out

- The steps have no time and no length of their own. A real grain gets very many kicks for each step here. To turn steps into seconds you need the friction of the water.
- The walkers do not see each other. Real grains take up room, and a dense crowd on the floor pushes back.
- The grains all have the same size.
- The run is long enough only when the crowd is at rest. The number of steps must be several times (H/h)², where H = kT/(m'g). For the standard column (H/h)² is 100, and the run has 3000 steps.

## Run

```sh
cd sims
go run ./P1/random-walk -out P1/random-walk/out/fair
go run ./P1/random-walk -right 0.55 -out P1/random-walk/out/drift
go run ./P1/random-walk -radius 0.3 -step 2 -out /tmp/heavy
```

Flags: `-steps` (steps on the line; 100), `-walkers` (10000), `-right` (the chance of a step to the right; 0.5), `-radius` (µm; 0.212), `-excess` (how much denser a grain is than water, g/cm³; 0.2067), `-t` (°C; 20), `-step` (the height of a step in the column, µm; 5), `-long` (steps in the column; 3000), `-seed` (1909) and `-out` (the output folder).

Change the coin to 0.55, and the crowd drifts to the right. The mean place grows with the number of steps, but the spread only with its root, so in the end the drift wins. Then make the grains a little larger, and see how much the column shrinks: the weight grows with the third power of the radius.

## Output

- `paths.csv`: the places of five walkers after each step.
- `spread.csv`: the mean place, the mean square and its root after each step, with the law.
- `places.csv`: how many walkers are at each place at the end, with the binomial law.
- `column.csv`: how many grains are at each height at the end, with the law.
- `summary.json`: the parameters, the mean square, and the half height with its error and the law.

`out/` has the output of the first two commands above.

## Tests

- For 10,000 walkers the mean square is the number of steps within 2 percent, after 4, 16, 100 and 400 steps (the mean of ten crowds; one crowd alone within five standard errors).
- With a drift the mean place and the mean square follow the law.
- The places follow the binomial law (chi²), and the chances of that law add up to 1 and give the mean and the mean square above.
- The column comes to the same law from the floor and from high up (chi²), and its half height is that of the formula within four standard errors.
- Twice the radius gives an eighth of the half height.
- `out/` is what the program writes now, and bad flags give an error.
