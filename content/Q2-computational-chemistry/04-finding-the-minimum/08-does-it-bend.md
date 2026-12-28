---
title: Does it bend?
---

**A lab with stored numbers.** You need squared paper and a calculator. It takes about an hour.

## The question

Four water molecules start in four bad shapes. Do all of them end at the same one? And how do you find out without being told?

::: lab lab:min-does-it-bend (Four starts of one molecule) {kind=data data=walks}

We let a program walk from four starts, with Hartree-Fock and the set cc-pVDZ. The table has the angle after each calculation, in degrees.

| Calculation | Walk 1 | Walk 2 | Walk 3 | Walk 4 |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 90.0 | 180.0 | 179.0 | 130.0 |
| 2 | 92.7 | 180.0 | 177.9 | 120.6 |
| 3 | 114.3 | 180.0 | 176.0 | 111.1 |
| 4 | 113.0 | 180.0 | 171.9 | 100.7 |
| 5 | 99.4 |  | 163.9 | 105.0 |
| 6 | 104.9 |  | 148.5 | 104.7 |
| 7 | 104.7 |  | 123.1 | 104.6 |
| 8 | 104.6 |  | 63.8 | 104.6 |
| 9 | 104.6 |  | 93.5 |  |
| 10 |  |  | 107.2 |  |
| 11 |  |  | 105.1 |  |
| 12 |  |  | 104.6 |  |
| 13 |  |  | 104.6 |  |

The energies at the end, in $E_\mathrm{h}$, and the wavenumbers at the end, in cm⁻¹:

| | Walk 1 | Walk 2 | Walk 3 | Walk 4 |
| --- | --- | --- | --- | --- |
| Energy | −76.02705 | −75.97131 | −76.02705 | −76.02705 |
| Lowest wave | 1776 | −1769 | 1776 | 1775 |
| The others | 4113, 4212 | −1769, 4285, 4702 | 4114, 4212 | 4115, 4214 |

For the end of Walk 2 the program also prints how far each atom goes in the two waves with a minus. The molecule lies along $x$, and nothing moves in this direction.

| Wave | Oxygen, $y$ | First $\ce{H}$, $y$ | Second $\ce{H}$, $y$ | Oxygen, $z$ | First $\ce{H}$, $z$ | Second $\ce{H}$, $z$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| First | −0.08 | 0.63 | 0.63 | −0.03 | 0.21 | 0.21 |
| Second | 0.03 | −0.21 | −0.21 | −0.08 | 0.63 | 0.63 |

**Your work.**

1. **Guess.** Cover the second table. Which walks ended at a minimum? Write it down.
2. **Draw** the angle against the number of the calculation, all four walks in one picture.
3. **Find** the walk that never leaves its angle. What was special about its start?
4. **Count** the waves of each end. Does the number fit the shape?
5. **Name the motion.** Take the last table and draw the arrows. What do the atoms do?
6. **Follow Walk 3.** Write down 180° minus the angle for each calculation. By which factor does it grow from one to the next?
7. **Decide.** A friend shows you only the energies of her four walks. What can you tell her, and what not?

:::

## Compare

Do your own work first. These are our numbers.

- **The picture.** Three curves meet at 104.6°, and one stays at 180° as if drawn with a ruler. Walk 1 swings: 90, 93, 114, 113, 99, 105. A walk that learns goes too far at first, and that is no fault.
- **The special start.** It was exactly straight. All other starts had some bend, even if it was one degree.
- **The count.** The three bent ends have $3 \times 3 - 6 = 3$ waves. The straight one has $3 \times 3 - 5 = 4$, and two are below zero. So this is neither a minimum nor a pass. It is a top in two directions.
- **The motion.** Oxygen goes to one side and both hydrogen atoms to the other. That is a bend. In the first wave it goes mostly along $y$ and in the second one mostly along $z$, and the two are at a right angle to each other. Hydrogen moves much farther than oxygen, because it is 16 times lighter.
- **Walk 3.** The bend is 1.0, 2.1, 4.0, 8.1, 16.1, 31.5, 56.9 and 116.2 degrees. It doubles each time. On a ridge the slope is in proportion to the distance from the ridge, and so is each step. The last of these steps goes much too far, and then the walk turns round.
- **Four energies only.** You can tell her that Walk 2 did not end where the others did, and that it lies 146 kJ/mol too high. You cannot tell her that the other three are minima. Three walks that agree could all have climbed onto the same ridge.

**One more thing to try.** Look at the energy of Walk 3 at its beginning. It falls by 4.1 kJ/mol from the first to the second calculation, because the bonds become shorter. From the second to the third it falls by only 0.8. The whole way down is 150 kJ/mol long. What would a loose mark have done to this walk at its third calculation?
