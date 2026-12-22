# alpha-scatter

The gold foil of Rutherford, Geiger and Marsden with two models of an atom (P1, Chapter 4, Section 4.3). In the first model all the positive charge of an atom is in one point. In the second one it fills a ball as large as the atom, evenly.

The program steps each alpha particle through the field of an atom with the method of Runge and Kutta (order 4). For the point it shoots the particles at one atom and multiplies by the number of atoms in the foil, because two large turns of one particle are too rare to matter. For the ball it adds the small turns of all the atoms on the way, about 1200 of them, each in a direction at random.

```sh
cd sims
go run ./P1/alpha-scatter -out P1/alpha-scatter/out
```

| File | What is in it |
| --- | --- |
| `out/point.csv` | the point: angle, number of particles, part of all particles for each unit of solid angle, and the same from the formula of Rutherford |
| `out/fat.csv` | the ball as large as the atom: the same for the whole foil |
| `out/largest.csv` | the largest turn that one ball can give, against its radius |
| `out/paths.csv` | twelve paths close to a point, for a picture |
| `out/summary.json` | the numbers that the text uses |

The flags change the charge of the centre, the energy, the metal, the thickness of the foil, the size of the ball, the number of particles and the seed. The defaults are gold leaf of 0.4 micrometres and the alpha particles of polonium-214, 7.687 MeV.

What the model leaves out: the atom stays at rest, the speed is far enough below the speed of light for the mechanics of Newton, the electrons only end the push at the edge of the atom and turn nothing by themselves, and the particles lose no energy in the foil.

The tests check the seven angles of the table in Rutherford's paper of 1911 (page 673), the energy along the paths, the number of particles in each ring against the formula, the turn of a ball against b p (R^2 - p^2)^(1/2)/R^3, the spread after the foil, the largest ball that sends a head-on particle back (1.5 b), and that the files of `out/` come out again, byte for byte.
