# painted-ions

What do the ions do when a crystal lies in its full solution and nothing seems to happen? The program is for Section 10.1 of P2 (docs/plan/volumes/P2.md, Chapter 10). It plays the example of the figure `tagged-crystal` ion by ion. The moving figure `painted-ions` runs the model in the page.

There are `-water` ions in the water and `-layer` ions in the outer layer of the crystal. In each minute `-swap` ions leave the layer and as many come to it. All of them are taken at random, painted or not, because paint does not change what an ion does. So the two numbers stay, and only the marks spread. At the start the painted ions are in the water.

With W ions in the water, L in the layer, M painted and s that go each way, the mean number of painted ions in the water after k minutes is

    m(k) = M W/(W + L) + (M - M W/(W + L)) (1 - s/W - s/L)^k

The scatter of the game has an exact law too, since the ions that go in one minute are taken without putting back. After a long time each arrangement of the ions is as likely as any other. The painted ones in the water then have the hypergeometric law, with the variance W (M/N)(1 - M/N)(N - W)/(N - 1) for N = W + L.

When the marks are spread evenly, m/W = (M - m)/L. So L = W(M - m)/m tells how many ions lie at the surface. This is how Paneth measured the surface of a powder. The last line of the output does it for the game.

What it leaves out: the time that an ion takes to move through the water, corners and edges of the crystal that let ions go more easily, and ions that go deeper than the outer layer. The numbers are an example and belong to no salt.

## Run

```sh
cd sims
go run ./P2/painted-ions
go run ./P2/painted-ions -seed 2
go run ./P2/painted-ions -water 1000 -layer 3000 -swap 100
go run ./P2/painted-ions -games 1000
go run ./P2/painted-ions -minutes 100 -every 10 -out /tmp/marks
```

Flags: `-water`, `-layer` and `-swap` (numbers of ions), `-painted` (all ions of the water if you do not give it), `-minutes`, `-every` (a line after so many minutes), `-games` (more than one gives the mean and the scatter beside the exact values), `-seed` and `-out` (the output folder).

With `-out` it writes `marks.csv`: for each minute the painted ions in the water, their exact mean and scatter, and the ions of the start that have never been out of the water. With many games the counts are means.

The error is that of chance. In one game with 100 painted ions the count at the end scatters by 3.8 about 25, so the layer comes out right within about 20 percent. The exact mean and scatter are good to 10 digits.

## Tests

- The mean against the formula of the still picture.
- The whole law of the count, minute by minute, for five small borders by a sum over all ways to take the ions, and the hypergeometric law after 200 minutes.
- 4000 games against the exact mean and variance in each of 40 minutes, within four standard errors, and the ions that never left the water against 100 × 0.9^40.
- No ion is lost, and each count agrees with a count of all places.
