# glass-of-sea

Two measured numbers go in, and all forms of the carbon in a glass of sea water come out. This is for the chapter "One Glass of Sea Water" of P2 (docs/plan/volumes/P2.md, Chapter 13).

Four numbers describe the carbon in sea water: the alkalinity, the total carbon, the pH and the pressure of the CO2 that would be at rest with the water. Any two of them fix the other two. With h for [H+] in mol/kg, the equation is the one of the text:

    A = C (K1 h + 2 K1 K2) / (h^2 + K1 h + K1 K2) + B KB / (KB + h) + KW/h - h.

The right side falls when h grows. So there is one answer, and the program finds it by halving the range from pH 0 to 14 until no number is left between its ends. When you give the pressure in place of the carbon, the free CO2 is K0 times the pressure, and the hunt is the same. When you give the pH, there is nothing to hunt.

**The constants** are those of Chapter 5 of the *Guide to Best Practices for Ocean CO2 Measurements* (Dickson, Sabine and Christian, PICES Special Publication 3, 2007), on the total scale of pH: K0 of Weiss, K1 and K2 of Lueker and others, KB of Dickson, KW of Millero, and the boron from the salinity. The figures of the chapter use the same ones. Calcium and the solubility of aragonite are those of Jiang and others (2015, doi:10.1002/2015GB005198), after Mucci. The program refuses temperatures outside 2 to 35 °C and salinities outside 19 to 43. That is the range that the manual of the program seacarb gives for K1 and K2.

## The error

The halving is exact to the last digits. What is left is this:

- **The constants.** Add an error to them and look: `-dpk1` and `-dpk2` add a number to pK1 and pK2. A European guide to research on the acid sea takes 0.01 for pK1 and 0.02 for pK2 as usual errors (we saw it in an extract). For the standard water, 0.02 in pK2 moves the pH by 0.014 and the carbonate by 1.3 percent.
- **What is left out.** The alkalinity of real sea water has a little phosphate, silicate and more in it. The program has the pressure of CO2 at the surface only, and it takes CO2 as an ideal gas, which is wrong by some tenths of a percent.
- **The place.** The program knows the surface. Deep down the pressure of the water changes all constants.

Against the record of Hawaii (`data/P2/hot-carbon`, 339 cruises from 1988 to 2023) the largest differences to the numbers that its keepers computed from the same two counts are 0.002 in pH, 0.1 percent in carbonate, 0.5 percent in the pressure and 0.3 percent in aragonite. The keepers use constants of the same kind, so this tests the program and not the sea. On 244 cruises the pH was also measured with a dye. The mean difference to it is 0.0013, and a single value differs by 0.007 as a rule.

## Run

```sh
cd sims
go run ./P2/glass-of-sea -out P2/glass-of-sea/out/standard
go run ./P2/glass-of-sea -alkalinity 2304.7 -air 800 -out P2/glass-of-sea/out/more-gas
go run ./P2/glass-of-sea -pure -t 25 -out P2/glass-of-sea/out/pure-water
go run ./P2/glass-of-sea -ph 8.1 -carbon 1950 -out DIR
```

Give two of these: `-alkalinity` (µmol/kg), `-carbon` (µmol/kg), `-ph` (total scale) and `-air` (the pressure of CO2, in millionths of an atmosphere). Without any, the program takes an alkalinity of 2304.7 and a carbon of 2002.2, the mean of the last ten cruises near Hawaii. The other flags: `-t` (°C; 25.75), `-salinity` (35), `-borate=false` (forget the borate), `-pure` (take the constants of pure water, from `cave-drip`), `-dpk1`, `-dpk2` and `-out` (the output folder).

| Run | pH | carbonate, µmol/kg | aragonite, 1 is full |
| --- | --- | --- | --- |
| standard | 8.038 | 215 | 3.43 |
| `-alkalinity 2304.7 -air 280` | 8.165 | 268 | 4.26 |
| `-alkalinity 2304.7 -air 800` | 7.788 | 135 | 2.15 |
| `-alkalinity 2404.7 -air 800` | 7.805 | 145 | 2.32 |
| `-alkalinity 2304.7 -air 425 -t 5` | 8.015 | 106 | 1.60 |
| `-t 7`, a closed bottle | 8.330 | 207 | 3.13 |
| `-borate=false` | 8.201 | 300 | 4.77 |
| `-pure -t 25` | 9.523 | 270 | not given |

Change the CO2 of the air and hold the alkalinity: from 280 to 800 half of the carbonate goes. Change the temperature: below the same air cold water has nearly the same pH and half the carbonate, so shells have less to live on in cold seas. Put some alkalinity in with `-alkalinity 2404.7`, as if limestone had dissolved, and see how little of the lost carbonate comes back. Then make the two mistakes of the last lines.

## Output

- `summary.json`: the pH, all forms, the constants and the inputs.
- `air.csv`: the same water, with its alkalinity, at rest with air from 180 to 1200 millionths of an atmosphere of CO2.
- `shares.csv`: the shares of CO2, HCO3- and CO3-- from pH 4 to 11 in this water.

`out/` has the output of the first three commands above.

## Tests

- The five values that the guide prints for 25 °C and salinity 35, to their last digit.
- The 339 cruises: pH within 0.02, and carbonate, pressure and aragonite within 2 percent. The mean difference to the dye is below 0.005.
- 400 random waters: each of the six pairs of numbers gives the same water back.
- The numbers of the text: pH 8.038, the amounts of the example, 39 percent too much carbonate without borate, and a pH that is 1.5 too high with the constants of pure water.
- `out/` is what the program writes now, and bad flags give an error.
