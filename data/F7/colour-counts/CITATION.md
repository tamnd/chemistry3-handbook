# Citation

How many different things come out when the corners of a body are colored, counted by a program of Chemistry 3.0. No table was copied and nothing was downloaded. Everybody can make the same file with `fetch.py`.

One number to compare with stands at <https://en.wikipedia.org/wiki/Burnside%27s_lemma>, opened on 24 December 2026: a cube with faces of three colors gives 57 different cubes. The line `octahedron, turns, any of 3` has the same number, because an octahedron has a corner where a cube has a face.

## File

`extract/counts.csv` has 54 lines.

| Column | What it holds |
| --- | --- |
| `body` | the body whose corners are colored |
| `group` | the group of the body, after Schoenflies |
| `acting` | `turns`: two hands count as two things; `all moves`: they count as one |
| `moves` | how many moves act |
| `colors` | the colors to be placed, one letter for each corner; `any of 2` and `any of 3` stand for free choice at each corner |
| `drawings` | how many ways there are to place them |
| `left_as_they_are` | for each class: its size, its name, a colon, and the number of drawings that one move of it leaves |
| `different` | how many different things there are |

## How it was made

The program makes all drawings and lets the moves act on them. It counts the heaps of drawings that moves carry into each other, one by one. It also forms the mean of the numbers in the column `left_as_they_are`. It stops if the two results differ, or if two moves of one class leave different numbers.

## Uncertainty

- Nothing here is measured. All numbers are whole numbers.
- The moves come from `figs/F7/_f7_groups.py`. A wrong move in that file would change the numbers. It would have to carry each corner to a corner, or the program would stop.
- The numbers count shapes. They do not say how many substances can be made.
