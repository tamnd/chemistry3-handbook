# Citation

**Invented.** Nobody measured these loops, and they belong to no piece of a material. We chose their numbers and drew them with one formula. Cite the set as "invented numbers, Chemistry 3.0, data set loops-model". Do not use it as evidence about a real magnet. The source is the program `fetch.py` in this folder of https://github.com/tamnd/chemistry3-handbook, and `SHA256SUMS` has its checksum.

## What it is

The loops of the data lab of Chapter 8 of M3, `lab:dom-read-a-loop`, and of the problem `exr:dom-heat-of-an-hour`.

- `extract/loops.csv`: 81 fields for each of the loops P, Q, R and "problem", in A/m, with the answer on the way down and on the way up. The answer is the magnetization times the magnetic constant, in tesla.
- `extract/numbers.csv`: remanence, coercivity, the worth of one square of the net, the number of squares, the heat of one round and the largest energy product that the remanence allows.

The formula has a height, a coercivity and a width of the slope: $J = J_s \tanh((H \pm H_c)/w)$. The area is exactly $4J_sH_c$.

## Uncertainty

The numbers are exact for the formula. The sizes are chosen so that they look like a core steel, a magnet with a rare earth and a ferrite in rubber. A real loop has corners and steps, its two ways do not follow a tanh, and it changes with the temperature, the shape of the piece and the speed of the field.
