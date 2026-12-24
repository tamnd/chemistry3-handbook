---
title: Exercises
---

You can do all of these with a pencil, and some need the logarithm key of a pocket calculator. Where a program has run, its output is given. If nothing else is said, a copy has a half-life of 10 minutes, so $k = \qty{0.0693}{min^{-1}}$ and $1/k = \qty{14.4}{min}$.

## First steps

::: exercise exr:rnd-eight-numbers {level=1 kind=computation}
A wheel has 16 places, and the rule is $x_\mathrm{next} = (5x + 7) \bmod 16$. You begin at 2.

(a) Work out the next eight numbers.

(b) Turn them into numbers between 0 and 1.

(c) A friend begins at 12 with the same rule. What can you say about her row without working it out?
:::

::: exercise exr:rnd-read-the-bars {level=1 kind=data}
Read these chances from @fig:rnd-check-how-often, for a cell that had 30 copies one half-life ago.

(a) Exactly 15 copies are left.

(b) Between 14 and 16 copies are left.

(c) Fewer than 12 are left. The picture does not draw these bars. Which other question has the same answer, and can you read it from the bars that are drawn?
:::

::: exercise exr:rnd-twelve-left {level=1 kind=computation}
In a cell 12 copies are left.

(a) What is the mean wait for the next event?

(b) What is it when only 3 are left?

(c) The dice give $u = 0.60$ while 12 copies are left. After how many minutes does the next one go?
:::

::: exercise exr:rnd-read-a-run {level=1 kind=data views=true}
Somebody sends you this output and nothing else.

```text
seed 12
 0 min: 30 left, curve 30.0
10 min: 17 left, curve 15.0
20 min:  9 left, curve  7.5
30 min:  2 left, curve  3.8
40 min:  1 left, curve  1.9
50 min:  1 left, curve  0.9
60 min:  0 left, curve  0.5
```

(a) How many copies went in each ten minutes?

(b) Draw the 30 copies as dots for the times 0, 10 and 20 minutes, and beside it the stairs with the curve.

(c) What will you find if you run the same program with the seed 12? With the seed 13?

(d) "The curve is wrong at 10 minutes by 2 copies." What do you answer?
:::

## One more idea

::: exercise exr:rnd-five-minutes {level=2 kind=derivation}
A program works in steps of 5 minutes, and the half-life is 10 minutes.

(a) Which chance must it use for one step? Which one would the quick formula $k\,\Delta t$ give?

(b) Show that two steps with the right chance leave exactly one half on average.

(c) Which share do two steps leave with the quick chance?
:::

::: exercise exr:rnd-three-digits {level=2 kind=estimation}
You want $\pi$ from random points with a scatter of 0.001.

(a) How many points do you need? Use $u = 1.64/\sqrt n$.

(b) You throw one point each second by hand. How many days does it take?

(c) A computer throws 50 million points in a second. How many decimals does it have after one day?
:::

::: exercise exr:rnd-one-third {level=2 kind=context}
You have 30 dice with six sides, and a die that shows 1 or 2 is taken out after each throw.

(a) Which chance has one die to go in one throw? How many are left on average after one throw, and with what spread?

(b) What is the half-life of a die, counted in throws?

(c) After the first throw 25 dice are left. Is something wrong with them?
:::

::: exercise exr:rnd-boxes {level=2 kind=data}
@fig:rnd-problem-boxes shows 30 molecules that were thrown by chance into 30 equal boxes.

(a) Count the empty boxes, the boxes with one molecule, and the largest number in one box.

(b) Work out how many empty boxes you expect: $30 \times (29/30)^{30}$.

(c) A friend draws a picture of a gas, with one molecule in each box. What would you tell him?
:::

::: figure fig:rnd-problem-boxes {fig=f5-10-problem-boxes width=0.9}
For @exr:rnd-boxes. Computed with the seed 10.
:::

::: exercise exr:rnd-fewer-than-ten {level=2 kind=computation}
A microscope shows 100 cells. Each had 30 copies one half-life ago. The chance that a cell has fewer than 10 copies left is 2.14 percent.

(a) How many such cells do you expect among the hundred?

(b) What is the chance that there is none at all?

(c) You find one cell with 9 copies. A colleague says that this cell must be ill, because its messages fall apart too fast. What do you say? What if there were ten such cells?
:::

::: exercise exr:rnd-heads-in-a-story {level=2 kind=context}
In a film a player has seen a coin fall on heads five times. He puts all his money on tails, "because it is due now".

(a) What is the chance of tails at the next throw?

(b) A piece of five equal sides or more is in 62.6 percent of all rows of 30 throws. How often does it come in 10 films with 30 throws each?

(c) Look at the three rows in @fig:rnd-three-rows again. How would you find out that a list of throws was made up by a person?
:::

::: exercise exr:rnd-two-temperatures {level=2 kind=derivation}
Two levels of a molecule are 2.49 kJ/mol apart. At 300 K the energy $RT$, which is $k_\mathrm{B}T$ for one mole, is 2.49 kJ/mol too.

(a) What share is on the upper level at 300 K?

(b) What is it at 600 K, and at 150 K?

(c) Show with the formula of @der:rnd-two-level-balance that the share never becomes larger than one half, however hot it gets.
:::

## All together

::: exercise exr:rnd-time-of-the-last {level=3 kind=derivation views=true}
A cell begins with $n$ copies.

(a) Show that the mean time of the last copy is $(1 + 1/2 + 1/3 + \dots + 1/n)/k$.

(b) Work it out for $n = 4$. Draw the four waits as pieces of a line, one after the other.

(c) Show that twice as many copies make the last one go later by about $\ln 2/k$, which is one half-life. Use that the sum is nearly $\ln n + 0.577$ for a large $n$.

(d) A flask holds a mole of the substance, $6.0 \times 10^{23}$ molecules. After how many half-lives is the last one gone, on average?
:::

::: exercise exr:rnd-a-rule-that-sticks {level=3 kind=derivation}
Take the rule $x_\mathrm{next} = (4x + 3) \bmod 16$.

(a) A number at which the rule sticks gives itself: $4x + 3$ and $x$ have the same rest. Show that 15 is such a number.

(b) Do two steps at once: write $4(4x + 3) + 3$ without brackets. Why is every start at 15 after two steps?

(c) Which factors between 1 and 16 make the wheel go round all 16 places when 3 is added? Try 1, 5 and 9, and say what they have in common.
:::

::: exercise exr:rnd-forty-marked {level=3 kind=data}
Forty marked molecules are followed for six hours. The counts are invented. A program made them, and it used a half-life of 3.00 hours.

| Time in h | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| ---- | -- | -- | -- | -- | -- | -- | -- |
| Molecules left | 40 | 29 | 27 | 22 | 19 | 16 | 13 |

(a) Suppose that you did not know the half-life. Read from the table between which times half of the molecules had gone.

(b) How many should be left after 3 hours, and with what spread? Does the count agree?

(c) The law gives 31.7, 25.2, 20.0, 15.9, 12.6 and 10.0 for the hours 1 to 6. From hour 2 on, all counts are too high. A friend says: "So the law is wrong, or the program is." Why do these five counts not give five separate reasons for doubt?

(d) With how many molecules is the count after one half-life right to 1 percent?
:::

::: exercise exr:rnd-three-levels {level=3 kind=computation}
A molecule walks on three levels, 0, 1 and 2, with a gap of $k_\mathrm{B}T$ between neighbours. A coin says up or down, and a move up is kept if the next number is under 0.368. A step off the ladder is refused. The molecule begins on level 0. These throws are invented:

up 0.21, up 0.77, down, up 0.05, up 0.30, down, up 0.52, down.

(a) On which level is it after each of the eight moves?

(b) Which shares do the eight counts give?

(c) Work out the exact shares from the law of Boltzmann. Why are the eight moves so far from them?
:::

::: exercise exr:rnd-refused-move {level=3 kind=data}
The first twenty places of the walk in @fig:rnd-stay are, with 1 for the upper level:

0 1 0 1 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0

The molecule began on the lower level, and the gap is one $k_\mathrm{B}T$.

(a) Which share is up, if every move counts?

(b) Strike out each move after which the molecule is where it was before. Which share is up among those that are left?

(c) Would the answer of (b) change with a larger gap? Say in one sentence what a refused move is for.
:::
