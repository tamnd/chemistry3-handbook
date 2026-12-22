# coffee-cup

The temperature in a paper cup with a lid, in which a reaction gives out or takes in heat, for the chapter "Where Does the Heat Come From?" of P2 (docs/plan/volumes/P2.md, Chapter 3). The program also does what a reader does with a thermometer: it takes readings, puts a line through the cooling and draws it back to the time of mixing. **Its readings are simulated. No person has mixed this cup yet.**

The model has two equations:

    dn/dt = k (N - n)
    C dT/dt = -DH dn/dt - L (T - T_room)

Here n is the extent, N the extent at the end, DH the reaction enthalpy, C the heat capacity of the liquid and the cup, and L the heat that the cup loses in each second for each kelvin above the room. The steps are those of the fourth-order method of Runge and Kutta. The program adds up the heat that goes into the room as a third quantity, so that a test can check the energy.

## What is chosen and what is from a table

- The cup of the chapter holds 100 mL of 3 percent hydrogen peroxide: N = 0.0882 mol, and DH = -94.66 kJ/mol from `thermo/nbs270.yaml`. The 100 g of liquid take 4.18 J/(g K), as water does.
- The rate constant 0.03 1/s, the heat capacity of the cup 15 J/K, the loss 0.15 W/K and the scatter of a reading 0.1 K are choices. They stand for much yeast, two light paper cups, a lid and a kitchen thermometer. Nobody has measured them for this book.

The model leaves out the vapour that leaves with the gas, a cup that is warmer inside than outside, a liquid that is not stirred, and the change of k with the temperature.

## Run

```sh
cd sims
go run ./P2/coffee-cup -out P2/coffee-cup/out
go run ./P2/coffee-cup -loss 0.4 -out /tmp/cup
```

Flags: `-n` (mol), `-dh` (kJ/mol), `-k` (1/s), `-water` (g), `-cup` (J/K), `-loss` (W/K), `-t0` and `-room` (°C), `-end`, `-every` and `-from` (s: the last reading, the time between two, the first one on the line), `-step` (0.5 s), `-scatter` (K), `-seed` (3) and `-out` (the output folder).

## Output

- `curve.csv`: the time, the extent, the temperature, the heat that has gone into the room, and one simulated reading.
- `sweep.csv`: the same cup with nine values of the loss and four rate constants. For each it gives the highest rise and the rise of the line, each with the enthalpy that follows, from the curve with no scatter.
- `summary.json`: the parameters, the rise with no loss, what the highest point and the line give, the same for the readings, and where the energy is at the last reading.

The first line of each CSV file says `simulated by` and the command.

## Values

With no loss the cup would warm by 19.28 K. The curve rises by 18.30 K at most, and the line gives 19.31 K. The highest reading gives -90.3 kJ/mol and the line through the readings -95.5 kJ/mol; the number that went in is -94.66. With k = 0.01 1/s the reaction still runs at 180 s, and the line gives only -70.6 kJ/mol.

## Tests

- With no loss and no cup the water warms by 20.0 K, for three rate constants.
- The energy in the liquid and the cup and the energy in the room are together the heat of the reaction, to 1 part in 10^6.
- The curve follows the exact solution to 1e-8 K, and half the step divides the error by about 16.
- For a fast reaction the line gives back the enthalpy that went in within 2 percent, for four losses and for a cup that cools. When the reaction still runs on the line, the line gives much too little.
- `out/` is what the program writes now, and bad flags give an error.
