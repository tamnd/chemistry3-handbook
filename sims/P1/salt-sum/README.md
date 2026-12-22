# salt-sum

One ion in a crystal, and the pull and push of all the others on it (P1, Chapter 9, Section 9.3). The sum is the Madelung constant of the lattice, and it decides what one mole of the crystal pays when its ions come together.

The ions are points with a whole charge. The program adds up charge divided by distance, in units of the distance to the nearest neighbour, in two ways:

- **Cubes.** The ion is in the middle of a cube that grows by one step at a time. An ion on a face counts one half, on an edge one quarter and on a corner one eighth, because the cube cuts it (the method of Evjen). Each cube is neutral.
- **Balls.** Whole ions in a ball that grows from one shell to the next. A ball has a charge, and the sum never settles.

The energy of one mole of the crystal is M z² N_A e²/(4π ε0 d), with the constants of the SI.

## The error

For rock salt the smallest cube is off by 0.29 from the endless crystal, and the second by 0.004. From a cube with k = 4 steps to each side the error is below 0.012/k³, and at k = 10 it is 4e-6.

For caesium chloride the cubes do not settle. A cube ends with a wall that has ions of one kind only, so there is a layer of charge on the outside, and the sum goes to two values in turn. They are the right sum plus and minus (π/2)(√3/2) = 1.360. The mean of the last two cubes is the right one, and the program prints it. So "neutral" is not enough: the cut must also be without layers of charge.

## What is left out

- Clouds that touch push each other. For salt the points give 861 kJ/mol, and the cycle of the section gives 787.
- The ions do not move, and there is no pull between their clouds.
- The distance is the same for both lattices until you change it. The 869 kJ/mol of the caesium pattern belongs to a crystal with 282 pm between neighbours, and that is not the distance in real caesium chloride.

## Run

```sh
cd sims
go run ./P1/salt-sum -out P1/salt-sum/out/salt
go run ./P1/salt-sum -lattice caesium -out P1/salt-sum/out/caesium
go run ./P1/salt-sum -charge 2 -out /tmp/two
```

Flags: `-lattice` (`salt` or `caesium`; salt), `-cubes` (the half width of the largest cube in steps; 10), `-balls` (the radius of the largest ball in distances; 8), `-charge` (the charge number of both ions; 1), `-distance` (the distance of two neighbours in pm; 282.0, as in NaCl) and `-out` (the output folder).

Change one thing at a time. Give the ions two charges, and the energy is four times as large. Choose the pattern of caesium chloride with eight neighbours, and at the same distance the crystal pays 0.9 percent more. Make the balls larger, and see whether the sum calms down.

## Output

- `cubes.csv`: the half width of the cube in steps, the number of ions, the charge of the cube and the sum. A step is half the edge of the unit cell.
- `balls.csv`: the radius in distances, the number of ions, the charge of the ball and the sum, for each shell.
- `summary.json`: the parameters, the last cube, the mean of the last two cubes, the lowest and the highest ball, and the energy in kJ/mol.

`out/` has the output of the first two commands above.

## Tests

- The first cubes of rock salt give 1.4560, 1.7518, 1.7470 and 1.7477, and the tenth gives 1.7476. The first one is also computed by hand.
- Each cube is neutral and has the ions of its volume.
- The sum of the endless crystal comes from two other roads: the method of Ewald for both lattices, and for rock salt the series 12π Σ 1/cosh²(π/2 √(m² + n²)) over the odd m and n. Both agree to 1e-9, and the cubes go to them with the error above.
- The two values of the caesium chloride cubes are the right sum plus and minus the layer of charge.
- The balls start with 6, -2.49 and 2.13, and their jumps do not get smaller.
- The energy is 861 kJ/mol at 282.0 pm, and four times that for two charges on each ion.
- `out/` is what the program writes now, and bad flags give an error.
