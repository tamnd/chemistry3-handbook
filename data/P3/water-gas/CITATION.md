# Citation

Two tables of the same reactions, 53 years apart.

- D. D. Wagman, J. E. Kilpatrick, W. J. Taylor, K. S. Pitzer and F. D. Rossini, "Heats, free energies, and equilibrium constants of some reactions involving O2, H2, H2O, C, CO, CO2, and CH4", *Journal of Research of the National Bureau of Standards* **34**, 143 (1945), RP1634, <https://nvlpubs.nist.gov/nistpubs/jres/34/jresv34n2p143_A1b.pdf>. The book reference is `wagman1945`.
- M. W. Chase, Jr., *NIST-JANAF Thermochemical Tables*, fourth edition, Monograph 9 of the *Journal of Physical and Chemical Reference Data* (1998), on the web at <https://janaf.nist.gov>. The book reference is `janaf1998`.

Both were read on 2026-12-23.

## What it is

- `extract/wagman1945.csv`: Table 11 of the paper, base 10 logarithms of the equilibrium constants of four reactions at 14 temperatures, and the constant of CO + H2O = CO2 + H2 as the paper prints it.
- `extract/wagman1945-formation.csv`: from Table 8 of the paper, base 10 logarithms of the constants of formation of H2O, CO and CO2 at the same temperatures.
- `extract/gibbs.csv`: from the tables of 1998 the Gibbs energy of formation in kJ/mol and the base 10 logarithm of the constant of formation of CO, CO2, H2O and CH4 at 298.15 K and from 400 to 1500 K. A program took these rows from the text files.
- `typed-again/`: the two extracts from the paper, typed a second time by columns from the picture of the page. One program did both typings, and no person has compared them with the page.

## Uncertainty

- None of the constants here was measured with a mixture of gases in balance. Both tables are computed from heats of reaction, heat capacities and the light of the molecules.
- The newer constant of CO + H2O = CO2 + H2 is larger than the older one by 4.6 to 5.1 percent at every temperature but 500 K. Almost the whole change is in carbon monoxide.
- **The paper does not agree with itself in three places.** Table 8 and Table 11 are two forms of the same numbers, and their other values agree within 0.0006 in the logarithm.
  - At 500 K, Table 11 prints 2.10025 for CO + H2O = CO2 + H2, and Table 8 gives 41.25820 - 16.25283 - 22.88551 = 2.11986. The constant is then 131.8 and not 126.0. The tables of 1998 agree with Table 8 for steam. The same gap is in C + H2O = CO + H2.
  - At 800 K, Table 8 prints 13.22846 for steam. The constant itself, printed a few lines lower as 1.943 times ten to the 13, has the logarithm 13.2885. So one digit is wrong in Table 8, and Table 11 is right.
  - At 1100 K, Table 11 prints 1.06373 for C + H2O = CO + H2, and Table 8 gives 1.06148.
- The extracts keep the numbers as printed. `fetch.py --check` names the three places. That they are slips is our reading, and we know of no correction by the authors.
- The paper takes gases at 1 atm and the tables of 1998 at 1 bar. For CO + H2O = CO2 + H2 this changes nothing. For the formation of CO and of H2O it changes the logarithm by 0.003.
