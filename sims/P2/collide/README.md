# collide

A crowd of hard discs in a box that react when they meet with enough energy, for the chapter on rates of P2 (docs/plan/roadmap/P-physical.md). Nobody writes a rate law into this program. It has only the motion of the discs and one rule for a hit, and the rate law and the line of Arrhenius come out of the crowd.

The rule: when a disc of A and a disc of B meet, and the energy of their motion along the line of centres is Ea or more, they become C and D. In every other hit the two discs bounce apart. The energy along the line of centres is m v^2/4 for two discs of the mass m that come together with the speed v along that line.

The gas is made up, and the box is flat:

- All the discs have one radius (0.2 nm) and one mass (45 u). C and D do not react back, and the reaction gives no heat.
- The box wraps around, so there are no walls. The energy and the number of discs stay the same.
- The motion is event-driven: straight lines from one hit to the next, with no time step. A queue holds the next events, and a grid of cells limits the search to near discs. The motion is in the shared package `sims/chem/discs`, and this program adds the rule.
- A flat gas has the same factor exp(-Ea/RT) as a gas in space. The number of hits differs: the constant of A with B is k = 4r sqrt(pi R T/m) g exp(-Ea/RT) in nm^2/ps, where r is the radius and g is the factor of crowding for hard discs (Henderson 1975, doi 10.1080/00268977500102511), 1.08 here. So do not compare k with a value from a table.

The units are nm, ps and u. In them 1 u nm^2/ps^2 is 1 kJ/mol.

## Run

```sh
cd sims
go run ./P2/collide -out P2/collide/out
go run ./P2/collide -ea 15 -t 500 -seed 7 -out /tmp/collide
```

Flags: `-n` (discs of A, and as many of B, 1000), `-ea` (10 kJ/mol), `-t` (temperature of `speeds.csv` and `decay.csv`, 400 K), `-radius` (0.2 nm), `-mass` (45 u), `-cover` (part of the area under the discs, 0.05), `-events` (reactions for each point of `arrhenius.csv` and `orders.csv`, 3000), `-seed` (1921) and `-out` (the output folder).

## Output

- `speeds.csv`: the part of the discs in each step of the speed: at the start, when all have nearly one speed, after 1 and 20 hits for each disc, and by the law of Maxwell and Boltzmann.
- `decay.csv`: the time in ps, the discs of A in one crowd, the law of the second order with the constant that this crowd shows, and the same law with the constant of the theory.
- `orders.csv`: the reactions in 1 ps at 600 K for other numbers of A and of B. S is a gas that does not react and keeps the total number the same.
- `arrhenius.csv`: k at six temperatures from 250 to 600 K, with its counting error, in two ways, and k of the theory. In the first way each pair that reacts is replaced at once, so A and B stay as they are. In the second way A and B are used up to one half.
- `small-box.csv`: the box of the moving figure (25 discs of A and 25 of B in a square of 8 nm) at 0, 40 and 200 ps, with the place of each disc. The kind is 0 for A, 1 for B, and 2 or 3 for a product.
- `summary.json`: the parameters, the orders and the values of Ea from the slopes.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the first command above.

## Values

The orders are 1.006 +- 0.019 in A and 0.992 +- 0.019 in B. The set value of Ea is 10 kJ/mol. The slope of ln(k/sqrt(T)) against 1/T gives 9.88 +- 0.08 kJ/mol when A and B stay as they are, and 9.71 +- 0.11 when they are used up.

The second value is lower for a reason. The reaction takes the fast discs of A and B first, and the products keep that energy. The A and B that are left are a little slower than the gas around them, and k is 6 to 15 percent below the theory of a gas at equilibrium. The effect grows with the temperature, so the slope falls too. With three discs of an inert gas for each disc of A or B, k comes back to within 3 percent at 600 K. Prigogine and Xhrouet wrote about how a reaction disturbs the law of Maxwell in 1949 (doi 10.1016/0031-8914(49)90057-9).

A small crowd has less energy to share, so hits with much energy are rarer in it: the part (1 - Ea/E)^(n - 3/2) of the hits, where E is the energy of all n discs. For the 50 discs of the moving figure at 400 K this is 4.6 percent, and exp(-Ea/RT) is 4.9 percent. For this reason and the one above, the box of the figure reacts a little more slowly than its smooth curve: in 1000 boxes at 400 K, 9.75 of 25 discs of A were left after 200 ps, and the curve has 9.08. The tests do not repeat that count.

## Tests

The first four tests are in `sims/chem/discs`.

- One hit against a calculation by hand: its moment, its energy along the line of centres for six distances off the centre, also over the edge of the box, and the exchange of the velocities.
- The next hit is the first one of a search over all the pairs and all the images of the box, for 4500 hits at three densities.
- After 100000 hits the energy is the same to 1e-12, the momentum is 0 to 1e-9 u nm/ps, and no two discs overlap.
- The speeds do not meet the law of Maxwell and Boltzmann at the start, and meet it after 20 hits for each disc (chi^2). Six discs meet the exact law of six discs, and not the law of a large crowd.
- The number of hits meets the theory to 1 percent up to a cover of 0.15, and to 1.5 percent at 0.3.
- The part of the hits with the energy Ea or more meets the exact law for 5, 20, 50 and 2000 discs within four standard errors, and that law comes to exp(-Ea/RT) for a large crowd.
- k meets the theory at six temperatures within four standard errors, the points of ln(k/sqrt(T)) lie on a line, and the slope gives Ea within four standard errors. The plain slope of ln k is higher by RT/2, as the theory says.
- The orders in A and in B are 1 within four standard errors.
- When A and B are used up, the number of A follows the law of the second order. k is lower than the theory, and closer to it with an inert gas.
- `out/` is what the program writes now, byte for byte, Ea and the orders in it are right to 5 percent, and bad flags give an error.

The figure `interactive/collide-crowd` runs the same model in the page (`sims/web/P2`).
