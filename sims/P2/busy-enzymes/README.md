# busy-enzymes

Single enzymes that bind a molecule, let it go or convert it, each at random (P2, Chapter 7). Two questions: why does the rate stop growing when there is more and more substrate, and does a catalyst move the end of a reaction? **All output is simulated.**

In a short time dt a free enzyme binds a given molecule of substrate with the chance `on` dt. A busy enzyme lets its molecule go unchanged with the chance `off` dt, or converts it with the chance `cat` dt. The program draws the time to the next event and then the event, which is the direct method of Gillespie (`sims/chem/kin.Counts`). No step of time is chosen, so there is no error from a step.

**The saturation formula.** With s molecules of substrate the rate should be cat × E × s/(M + s), where E is the number of enzymes and M = (off + cat)/on is the constant of Michaelis, here in molecules. At s = M half of the enzymes are busy. The program does not use the formula. It counts the conversions and writes the formula beside them.

**The reaction that can go back.** Now a free enzyme can also bind a product and turn it back, and a molecule can change alone, slowly, without an enzyme. The chance to bind a product is not free to choose. At rest each step must run as often back as forward, and this gives on × cat/(off × K). With any other number the enzyme would move the end of the reaction, and a box with it and a box without it would together make a machine that runs for ever.

## The error

The only error is chance. In `rate.csv` the standard error of a rate is about 1.5 percent or less. The runs begin to count when the enzymes have filled up, and they stop when 2 percent of the substrate should be gone, so the rate is up to 1 percent lower than with a full supply. The error of P/S at the end is the sum of the errors of P and S, which go up and down against each other.

## What is left out

- The molecules have no place. Each enzyme can meet each molecule at each moment, as in a stirred glass.
- An enzyme has one pocket. Many real ones have more, and some change their shape when one pocket is full.
- The first reaction cannot go back, and its product does not block the pocket. In `both-ways.csv` it does both.
- Enzymes do not break down, and the temperature stays the same.
- The three chances are choices of this program and belong to no real enzyme.

## Run

```sh
cd sims
go run ./P2/busy-enzymes -out P2/busy-enzymes/out/standard
go run ./P2/busy-enzymes -enzymes 1 -out P2/busy-enzymes/out/one-enzyme
go run ./P2/busy-enzymes -off 9 -out P2/busy-enzymes/out/loose
```

Flags: `-enzymes` (10), `-substrate` (molecules at the start; 1000), `-on` (1/s for each pair; 0.01), `-off` (1/s; 1), `-cat` (1/s; 1), `-end` (the last time of the first box, s; 300), `-k` (the constant K of the reaction that can go back; 2), `-alone` (the chance that a molecule changes without an enzyme, 1/s; 0.002), `-runs` (how many boxes for each mean; 200), `-seed` (1913) and `-out` (the output folder).

Take twice as many enzymes: the largest rate doubles, and the amount of substrate for half of it stays. Then let the enzymes hold less firmly, with `-off 9`: now the largest rate stays, and half of it needs five times as much substrate. With one enzyme you see single conversions in `run.csv`, as steps.

## Output

- `run.csv`: one box with time: free substrate, busy enzymes and product, with the rate equations for a crowd without end beside them.
- `rate.csv`: the rate at the start for eight amounts of substrate, with its error and the formula.
- `both-ways.csv`: the means of free substrate and product with time in the reaction that can go back, with the enzymes and without them.
- `summary.json`: the parameters, the constant of Michaelis, and P/S at the end with and without the enzymes.

`out/` has the output of the commands above.

## Tests

- With 100 molecules of substrate or more for each enzyme, the rate is that of the formula within 3 percent, for six boxes.
- The reaction that can go back ends at P/S = K within four standard errors, with the enzymes and without them, for K = 0.5, 2 and 9. With the enzymes it is there while the other box is still far away.
- The mean of 300 boxes follows the rate equations.
- No molecule and no enzyme is lost. `out/` is what the program writes now, and bad flags give an error.
