---
title: When does the cheap box win?
---

**A lab with stored data.** You need a table program or a calculator. It takes about an hour.

## The question

A mean says that one method is better than another. Is it better for *every* reaction?

::: lab lab:lev-which-box (Two methods, fifteen reactions) {kind=data data=many-levels}

The table has the errors of three of our nine methods, computed minus reference, in kJ/mol. The file `errors.csv` in the folder `data/Q2/many-levels` has all nine. The energies are from CCCBDB [@cccbdbenergy2022]. The reference values are from the set W4-11 [@karton2011], which we took from the collection GMTKN55 [@goerigk2017].

| Reaction | Reference | HF | B3LYP | MP2 |
| --- | ---: | ---: | ---: | ---: |
| $\ce{N2 + 3 H2 -> 2 NH3}$ | −163.5 | +29.4 | +3.3 | +21.0 |
| $\ce{CO + H2O -> CO2 + H2}$ | −29.0 | +20.3 | −32.6 | −20.1 |
| $\ce{CO + 3 H2 -> CH4 + H2O}$ | −272.7 | +35.3 | +8.0 | +8.3 |
| $\ce{CO + 2 H2 -> CH3OH}$ | −145.6 | +34.2 | +1.2 | +7.7 |
| $\ce{C2H4 + H2 -> C2H6}$ | −165.2 | +0.8 | +4.7 | −7.9 |
| $\ce{C2H2 + H2 -> C2H4}$ | −205.3 | −6.8 | −3.7 | +7.2 |
| $\ce{C2H4 + H2O -> C2H5OH}$ | −59.3 | +2.9 | −1.0 | −9.8 |
| $\ce{C2H4O -> CH3CHO}$ | −110.2 | −17.7 | −7.1 | +2.5 |
| $\ce{CH4 + 2 O2 -> CO2 + 2 H2O}$ | −811.8 | +148.3 | +76.3 | −12.0 |
| $\ce{CH2O + H2 -> CH3OH}$ | −122.8 | +7.3 | +10.3 | +3.0 |
| $\ce{C2H6 + H2 -> 2 CH4}$ | −76.4 | −12.6 | −7.9 | +0.9 |
| $\ce{C2H4O + H2 -> C2H5OH}$ | −210.1 | −8.7 | +7.6 | +4.0 |
| $\ce{CH3CHO + H2 -> C2H5OH}$ | −99.9 | +9.0 | +14.7 | +1.5 |
| $\ce{CH2CCH2 -> CH3CCH}$ | −6.3 | −1.9 | +14.1 | −13.4 |
| $\ce{2 H2 + O2 -> 2 H2O}$ | −527.8 | +81.7 | +58.5 | +8.2 |

All three methods stand in the set cc-pVTZ. In two reactions $\ce{C2H4O}$ is the ring with one oxygen atom, oxirane.

**Your work.**

1. **Guess.** For how many of the fifteen reactions will the best method on average have the smallest error of the three? Write it down.
2. **Three numbers for each method.** Compute the mean, the mean of the sizes and the worst case.
3. **Draw.** Put the errors of two methods against each other: one across, one upwards, one point for each reaction. Draw the two lines on which both errors have the same size.
4. **Find the exceptions.** Which points lie on the side where the cheaper method wins?
5. **Look for a pattern.** Three groups of reactions are in the list: those that take up hydrogen, those with oxygen gas, and those where only the places of the bonds change. Is one of the methods bad for one group?
6. **Decide.** A friend has a sixteenth reaction. He asks which method he should take, and how wrong it may be. Answer in two sentences.

:::

## Compare

Do your own work first. These are our numbers.

| Method | Mean | Mean size | Worst case |
| --- | ---: | ---: | --- |
| HF | +21.4 | 27.8 | +148.3, the burning of methane |
| B3LYP | +9.8 | 16.7 | +76.3, the burning of methane |
| MP2 | +0.1 | 8.5 | +21.0, ammonia |

**Not for every reaction.** MP2 is the best on average, and it has the smallest error in only eight of the fifteen. B3LYP wins five times. HF, the cheapest, wins twice: when ethene takes up hydrogen, and when allene turns into propyne. In five reactions HF is better than B3LYP.

**One group is hard.** In the two reactions with oxygen gas, HF is wrong by +148 and +82 kJ/mol, B3LYP by +76 and +59, MP2 by −12 and +8. Take these two away, and the mean size is 14.4 for HF, 8.9 for B3LYP and 8.3 for MP2. The distance between B3LYP and MP2 is then almost gone.

**The answer for the friend.** For example: "Take MP2/cc-pVTZ and expect an error of about 8 kJ/mol, in a bad case 20. If no oxygen gas takes part, B3LYP/cc-pVTZ is about as good, and for a large molecule it costs less."

**What the table cannot tell.** Each method stands at its own structure, so a small part of each error belongs to the structure and not to the energy. The nuclei hold still, in the reference too. And fifteen is a small number.
