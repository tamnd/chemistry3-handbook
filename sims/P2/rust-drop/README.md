# rust-drop

A drop of salt water lies on iron. Oxygen diffuses to the metal and takes electrons there. The iron gives them, in part at other places. The ions wander, and where OH- meets iron ions the first rust falls. This is for the chapter "Rust, Silver and Aluminium" of P2 (docs/plan/volumes/P2.md, Chapter 12).

The program goes through the time in 120 steps that grow. In each step it finds four things:

1. **The oxygen** in the drop, along the radius and the height. The water is at rest and its surface stays full of oxygen. The metal uses the oxygen that touches it at the rate k. The grid has 80 steps from the middle to the rim, closer together at the rim, and 16 from the metal to the surface. It follows the round surface, and each point owns the water halfway to its neighbours.
2. **The voltage** between the metal and the water. The metal is one good wire. In the water the current needs a voltage, by the law of Ohm, and the salt sets how much. The iron gives ten times the current for each 40 mV more. The rate k of the oxygen falls to a tenth for each 120 mV more. What the iron gives in the whole drop is what the oxygen takes in the whole drop.
3. **The ions.** Each O2 makes four OH-, and each iron atom becomes one Fe++. They diffuse along the metal, and over the height they are mixed. Where the two meet, all of it falls as Fe(OH)2 until one of them is used up.
4. **The film.** Where the water is basic, a thin film of oxide hinders the iron. With OH- far above 0.1 mmol/L (pH 10) only the part `-film` of the giving is left, 1 percent if you do not say more.

All parts are implicit, so a long step stays stable. The film is that of the step before.

## Where the numbers come from

- The oxygen, 0.28 mmol/L, its diffusion constant, 2.0e-9 m2/s, and the drop, 8 mm wide with an angle of 45 degrees at the rim, are those of the text.
- The diffusion constants of Na+, Cl-, Fe++ and OH- (1.33, 2.033, 0.719 and 5.27e-9 m2/s) are in the database `phreeqc.dat` of the U.S. Geological Survey. The conductivity comes from those of Na+ and Cl-. It is 1.26 S/m for 0.1 mol/L. That is the value for ions that do not feel each other, and it is too large for much salt.
- The two halves: 40 mV and 0.01 A/m2 for iron at its standard potential, 120 mV and 4e-9 A/m2 for oxygen on iron at its own. We took these from a paper that computes the same drop (doi:10.3390/cmd3020016). We saw them only in extracts from a search and could not open the paper. With the potentials of the text, 0.815 V and -0.409 V, the last number is the rate k = 5.9e-4 m/s at the potential of the iron. Other papers have numbers that differ by a factor of 100.
- **The film is our choice.** That basic water slows the giving has been measured. The 1 percent and the pH of 10 have not been taken from a measurement. Run it with `-film 1` and see what depends on it.

## The error

The grid: with steps 1.5 times finer in each direction and in time, the total current changes by less than 0.2 percent, the share of the inner half by less than 0.2 percent of all, and the place of the ring by 0.03 mm.

The model is much rougher. It leaves out that the drop dries, spreads and flows, that carbon dioxide from the air makes the rim less basic, that rust covers the metal and uses oxygen, that chloride attacks the film, and that a real drop starts at a few points. The electric field does not push the ions here. The ring of the program is as thin as one step of the grid. In a drop it is wide. So trust the direction of each change, and the size of the current to about a factor of 2. Nobody has tested the program against a measured drop.

One result needs no film and no kinetics: a long drop on a metal that takes all oxygen. The place at 0.9 of the way out gets 5.3 times as much as the middle, as in the figure of the text. In the round drop of the standard run it is 4.8 times, because the metal there cannot take all of it.

## Run

```sh
cd sims
go run ./P2/rust-drop -out P2/rust-drop/out/standard
go run ./P2/rust-drop -salt 0.003 -out P2/rust-drop/out/tap-water
go run ./P2/rust-drop -radius 8 -height 2 -out P2/rust-drop/out/large
go run ./P2/rust-drop -shape gap -height 0.2 -out DIR
```

Flags: `-radius` (mm; 4), `-height` (in the middle, mm; 1.66), `-shape` (`drop`, or `gap` for a flat layer below a tight cover, with air at the edge only), `-long` (a long drop in place of a round one), `-oxygen` (mmol/L; 0.28), `-d` (the diffusion constant of oxygen, m2/s; 2.0e-9), `-rate` (k at the metal, m/s; 5.9e-4), `-salt` (NaCl, mol/L; 0.1), `-film` (1 is no film; 0.01), `-hours` (6), `-rings` and `-layers` (the grid; 80 and 16) and `-out` (the output folder).

| Run | current, A/m2 | lost iron that comes from the inner half | most rust falls at |
| --- | --- | --- | --- |
| standard | 0.59 | 84 % | 1.5 mm |
| `-film 1` | 0.66 | 24 % | 1.8 mm |
| `-salt 0.003`, as in tap water | 0.52 | 43 % | 1.7 mm |
| `-oxygen 0.14` | 0.31 | 79 % | 1.6 mm |
| `-radius 2 -height 0.83` | 0.95 | 83 % | 0.8 mm |
| `-radius 8 -height 2` | 0.48 | 87 % | 3.0 mm |

The inner half of the radius has 25 percent of the metal.

Change the salt: with little of it the current cannot go far through the water, so giver and taker stay together and the pit in the middle nearly goes. Change the size: the ring stays near 0.4 of the radius, and a small drop eats more iron from each square centimetre. The program knows no weight, so give a wide drop a height that a real one has: water stays near 2 mm. Change the oxygen: half of it gives about half the current. Then take the film away with `-film 1`. In salt water the metal is then lost everywhere alike, though the rim still gets most of the oxygen. So thin water at the rim alone does not make a pit in the middle.

## Output

- `time.csv`: the mean current for each area of metal, the share of the iron that the inner half of the radius gives at that time, where the water changes from iron ions to OH-, where most rust has fallen, and the mean loss of iron in micrometres.
- `metal.csv`: along the radius at the end: the height, the oxygen at the metal as a part of the full value, the current that the oxygen takes and the one that the iron gives, the voltage against the middle, the two ions, the lost iron and the fallen rust as Fe(OH)2.
- `oxygen.csv`: the oxygen in the drop, at each radius and height.
- `summary.json`: the parameters and the main numbers.

`out/` has the output of the first three commands above.

## Tests

- Below a tight cover with almost no height the oxygen is the Bessel function I0. The program agrees within 1 percent, and half the step divides the error by 4.
- A long drop has an exact solution. The oxygen that reaches the metal agrees within 0.4 percent, out to 0.92 of the way to the rim.
- A film of 1 mm lets 5.6e-7 mol/(m2 s) through, the number of the text, and on the way there it follows the exact series within 0.5 percent.
- The current that the iron gives is the current that the oxygen takes. The lost iron is the rust and the iron in the water. The OH- and the iron ions in the drop balance.
- With very much salt and no film each place gives the same. With almost no salt each place gives what it takes.
- A finer grid and shorter steps give the same drop.
- `out/` is what the program writes now, and bad flags give an error.
