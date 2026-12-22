# electron-pairs

Points on a sphere push each other away until they rest (P1, Chapter 11, Section 11.2). Each point stands for one group of electrons round an atom, and the angles between the points are the first guess for the shape of a molecule.

Two points have the energy q1 q2/r, where r is the straight distance between them, the radius of the sphere is 1, and q is the push of a point. The energy has no unit. All points start at random places. At each step every point moves a little way downhill along the sphere. When the energy does not fall, the step is halved, and after a good step the next one is longer by a factor of 1.3. The program stops when no force along the sphere is larger than 1e-7. It starts again from new places as often as you ask, and keeps the lowest energy, because a crowd of points can also come to rest in a higher valley.

## The error

At rest the energy is good to 1e-9 and an angle to about 1e-5 degrees. With many points the lowest of a few tries need not be the lowest of all.

## What is left out

This is a model of a rule, not of electrons. Electrons are clouds, they obey quantum mechanics, and a pair stays apart from another pair also because of the exclusion principle and not only because of the charge. The law 1/r is a choice. So trust the pattern and not the last degree:

- With four points and a stronger first one, the angle between the other three gets smaller, as beside a lone pair.
- With five points and a first one that pushes 1.5 times as hard, the lowest energy has the strong point in the middle plane, as the lone pair in SF4. The two points at the poles lean away from it, which is right. But the two others in the plane move apart to 129 degrees, while SF4 has 101.55 degrees there. For that angle the model fails.

## Run

```sh
cd sims
go run ./P1/electron-pairs -n 2 -out P1/electron-pairs/out/two
go run ./P1/electron-pairs -n 3 -out P1/electron-pairs/out/three
go run ./P1/electron-pairs -n 4 -out P1/electron-pairs/out/four
go run ./P1/electron-pairs -n 5 -out P1/electron-pairs/out/five
go run ./P1/electron-pairs -n 6 -out P1/electron-pairs/out/six
go run ./P1/electron-pairs -n 4 -strong 1.5 -out P1/electron-pairs/out/four-strong
go run ./P1/electron-pairs -n 5 -strong 1.5 -out P1/electron-pairs/out/five-strong
```

Flags: `-n` (the number of points, 2 to 100; 4), `-strong` (the push of the first point; the others push with 1; 1), `-tries` (how many times to start anew; 10), `-seed` (1957) and `-out` (the output folder).

Change the push of the first of four points to 1.5: the angles between the other three close from 109.5 to 104.1 degrees. Then find the push that gives the angle of ammonia, 106.67 degrees.

## Output

- `places.csv`: the push and the place of each point, turned so that the first one is at the top.
- `angles.csv`: the angle between each pair, seen from the middle.
- `path.csv`: the energy and the largest force in the first 100 steps of the first try.
- `summary.json`: the parameters, the energy, how many tries reached it, and the smallest and the largest angle.

`out/` has the output of the commands above.

## Tests

- The energies of 2 to 6 points are 0.5, 1.7321, 3.6742, 6.4747 and 9.9853 from 20 different starts. To 1e-9 they are the energies of the line, the triangle, the tetrahedron, the double pyramid on a triangle and the octahedron, from their distances.
- Twelve points go to the corners of an icosahedron.
- Four points have 109.471 degrees between any two. Five have six angles of 90, three of 120 and one of 180 degrees.
- For one strong point and three others only one angle is free by symmetry. A search over that angle alone gives the same energy and the same angles.
- The energy never rises, and turning the sphere does not change it.
- `out/` is what the program writes now, and bad flags give an error.
