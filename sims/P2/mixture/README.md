# mixture

Where do reactions stop? The program takes equations, their constants K and the amounts at the start, and gives the mixture at the end (P2, Chapter 5).

The unknown is the extent of the reaction. It lies between two limits, and at each limit a substance runs out. When the reaction goes forward, its quotient Qr can only grow. So Qr = K at one place only, and the program halves the way to it again and again. This is bisection, on the logarithm of the distance from the nearer limit, so that a trace of a substance keeps its digits. With more than one reaction it takes them in turn until all agree, and between the rounds it tries steps of Newton for all of them together. The solver is the shared package `sims/chem/eq`.

The pressure of a gas is in bar and the concentration of a solute in mol/L, each divided by its standard value, 1 bar or 1 mol/L. A solid or a pure liquid counts as 1 while there is some of it. When a substance is gone before Qr = K, the program says so.

## The error

For one reaction the extent is good to 1 part in 10⁹, and the files keep seven figures. This is the error of the arithmetic. The error of a real mixture is mostly that of K: when ΔG° is wrong by 0.1 kJ/mol, K at 25 °C is wrong by 4 percent.

## What is left out

- All gases and solutions are ideal. At 100 bar ammonia is not, and there the answer is only a first guess.
- K does not follow the temperature. Give the K of your temperature.
- The program says where the reaction stops and not how long it takes. A reaction with a large K can still be very slow.
- It knows only the reactions that you give. It does not balance them: for that there is `balance`.

## Run

```sh
cd sims
go run ./P2/mixture -out P2/mixture/out/n2o4
go run ./P2/mixture -start 'NO2=2' -out P2/mixture/out/from-no2
go run ./P2/mixture -p 5 -out P2/mixture/out/n2o4-5
go run ./P2/mixture -r 'H2 + I2 = 2 HI' -k 618 -start 'H2=1,I2=1' -out P2/mixture/out/hi
go run ./P2/mixture -r 'N2 + 3 H2 = 2 NH3' -k 0.18 -start 'N2=1,H2=3' -t 226.85 -out P2/mixture/out/ammonia
go run ./P2/mixture -r 'A(aq) = B(aq)' -k 3 -r 'A(aq) = C(aq)' -k 0.5 -start 'A(aq)=1' -v 1 -out /tmp/two
```

Flags: `-r` (a reaction; may come more than once), `-k` (its K; one for each `-r`), `-start` (the amounts in mol), `-p` (the pressure in bar, which stays; 1; 0 for a fixed volume), `-v` (the volume in L, of the solution, and of the gases when `-p` is 0), `-t` (°C; the program uses it only for gases at a fixed volume; 25) and `-out` (the output folder). With no `-r` the reaction is N2O4 = 2 NO2 with K = 0.148. A name with (aq) is a solute, one with (s) or (l) is a pure substance, and all others are gases.

Change the pressure from 1 to 0.1 bar and to 5 bar, and watch how much N2O4 splits. Then add a gas that takes no part, with `-start 'N2O4=1,Ar=3'`: once at a fixed pressure and once with `-p 0 -v 25`.

## Output

- `extent.csv`: ln(Qr/K) and the Gibbs energy divided by RT, against the extent. The energy has its lowest point where ln(Qr/K) is 0. At a fixed volume it is the Helmholtz energy.
- `pressure.csv`: the amounts at the end for pressures from a hundredth to a hundred times `-p`.
- `summary.json`: the equations, K, and each substance at the start and at the end.

The two CSV files come only with a single reaction, and `pressure.csv` only at a fixed pressure. `out/` has the output of the first five commands above.

## Values

The constants are those of the plan of the volume (docs/plan/volumes/P2.md, Chapter 5): 0.148 for N2O4 = 2 NO2 and 618 for H2 + I2 = 2 HI, both at 25 °C, and 0.18 for N2 + 3 H2 = 2 NH3 at 500 K. At 1 bar 18.9 percent of the N2O4 splits, and at 5 bar 8.6 percent. From 1 mol of H2 and 1 mol of I2 comes 1.851 mol of HI.

## Tests

- The part of N2O4 that splits is √(K/(K + 4p)) to 1 part in 10⁹, for K from 1e-40 to 1e8 and p from 0.01 to 200 bar, from N2O4, from NO2 and from a mixture.
- HI is 2√K/(2 + √K) mol for each mol of H2 and I2, at any pressure and any volume.
- Ammonia agrees with a formula for its part of the gas, at 1 and at 100 bar.
- In 3000 random mixes with one or two reactions, Qr = K at the end, and no push in any direction lowers the energy.
- Two reactions that share a substance, a chain, a solid that is used up, and a gas that takes no part all have known answers.
- Reactions that together make something from nothing give an error and not a number.
- `out/` is what the program writes now, and bad flags give an error.
