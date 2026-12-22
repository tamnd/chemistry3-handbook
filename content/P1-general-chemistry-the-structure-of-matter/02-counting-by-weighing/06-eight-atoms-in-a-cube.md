---
title: Eight atoms in a cube
---

How many tiles are on the floor of a large kitchen? You do not have to count them. Measure one tile and measure the floor. Then divide.

The battery gave the number in one mole to 3 percent. The best method that people have found is the one with the tiles. Its floor is a crystal of silicon. And its tile is a cube so small that 1.8 million of them side by side make one millimetre.

Before you read on, choose. To be sure of eight digits, what would you have to measure best: how heavy the crystal is, how large it is, or how large one small cube is?

## A tile made of atoms

In a gas the molecules fly about, and you can only say how many there are on the average. In a crystal the atoms stand in order, and the order repeats. So there is a smallest block that builds the whole crystal when you stack copies of it. It is called the [unit cell]{.idx}, or the cell for short. For silicon the cell is a cube.

@fig:mol-silicon-cell shows it. You can point at 18 atoms in the picture. But most of them do not belong to this cube only. An atom at a corner is shared by the eight cubes that meet there, so one eighth of it belongs to ours. An atom on a face lies half in the next cube. The four inside belong to us completely. The tally is on the right: a cell has *eight* atoms.

::: figure fig:mol-silicon-cell {fig=p1-02-silicon-cell width=1}
The cell of silicon. (a) 18 atoms touch the cube. They are drawn small, so that you can see between them. The grey sticks join neighbours. (b) What belongs to this cube, when each shared atom is divided among the cubes that share it.
:::

If you do not trust the eighths, slide the cube a little, up, to the right and to the back. Its corners now lie in empty space, and no atom sits on a border. Eight whole atoms are inside. You can count them in @fig:mol-slide-the-cube.

::: figure fig:mol-slide-the-cube {fig=p1-02-slide-the-cube width=1}
The same crystal, cut in two ways. (a) The cube of @fig:mol-silicon-cell. (b) The cube has moved by an eighth of its edge in each of the three directions. Of the atoms outside, only those of the old cube are drawn.
:::

The edge of the cube is $a = 0.5431$ nm. X-rays measure it. Their waves are about as short as the distance between two layers of atoms, and so a crystal can serve them as a ruler whose marks are close enough.

## From the cube to the mole

Now do it with tiles. The floor is one mole of silicon, and we need its volume. A scale and a ruler give the density $\rho$, the mass of each cubic centimetre. The mass of one mole is $M$. So one mole of the solid takes the volume $M/\rho$. How many cubes fit into it?

::: derivation der:mol-silicon (The number in one mole, from a crystal) {lean="none: a quotient of two measured volumes"}
One mole of the solid has the volume
$$ V_\mathrm{m} = \frac{M}{\rho}. $$
One cell has the volume $a^3$. So the mole has $V_\mathrm{m}/a^3$ cells, and with eight atoms in each cell
$$ N_\mathrm{A} = \frac{8\,V_\mathrm{m}}{a^3} = \frac{8\,M}{\rho\,a^3}. $$ {#eq:mol-silicon}
:::

Does this go in a circle? You need the mass of a mole to find the number in a mole. But you know $M$ without that number. A mass spectrometer compares the mass of a silicon atom with that of a carbon atom, and this gives its mass in u. One mole has the same digits in grams.

::: example ex:mol-silicon (With numbers from a school table)
Silicon has the density \qty{2.33}{g/cm^3} [@pubchem2026] and the molar mass 28.085 g/mol. The edge is \qty{5.431e-8}{cm}, so one cell has the volume
$$ a^3 = (\qty{5.431e-8}{cm})^3 = \qty{1.602e-22}{cm^3}. $$
One mole of silicon takes
$$ V_\mathrm{m} = \frac{\qty{28.085}{g/mol}}{\qty{2.33}{g/cm^3}} = \qty{12.05}{cm^3/mol}, $$
a cube with an edge of 2.3 cm. The atoms in it are
$$ N_\mathrm{A} = \frac{8 \times \qty{28.085}{g/mol}}{\qty{2.33}{g/cm^3} \times (\qty{5.431e-8}{cm})^3} = \qty{6.02e23}{mol^{-1}}. $$
:::

Four numbers and one line, and it beats our battery. The battery has a gas that changes with the weather and can bubble away. The crystal stands still. That is the reason why people turned to it for the last digits.

## The roundest thing

What does it take to get eight digits? You need a piece of silicon whose volume you can find to eight digits. A cube is bad for that, because its edges chip. A ball has no edges. If it is truly round, one length, its width, gives the volume.

So institutes in Japan, Germany, Italy and the United States, with the international one near Paris, worked together on two balls of silicon. Each is about as heavy as a litre of water [@azuma2015]. Both were cut from one crystal and polished again and again. In the end the width of the first was the same in all directions to within 70 nm. Enlarge that ball to the size of the Earth. Then its width would change by less than 10 m from one direction to the next. @fig:mol-silicon-ball has what they asked the ball.

::: figure fig:mol-silicon-ball {fig=p1-02-silicon-ball width=1}
Four questions to one ball, and the answers. The numbers belong to the first of the two balls, and they are rounded [@azuma2015, Table 12]. The skin of oxide is drawn far too thick.
:::

Each of the four had a difficulty that a school table does not show.

- *The width.* Laser light measured it. For the first ball this was done in 1450 directions.
- *The skin.* Silicon in air covers itself with oxide, and a film of water and dirt lies on top. This skin is only about 2 nm thick, but it has a mass too. It is 78 millionths of a gram, and people know it to 10 millionths. In a ball of 1 kg this is one part in a hundred million, and so it touches the eighth digit.
- *The cell.* A crystal is never perfect. Here and there an atom is missing, or a carbon atom sits where silicon should be. Each fault changes the mass or the size of its cell a little. The faults were counted, and the result was corrected for them.
- *The atom.* Natural silicon has atoms of three masses, about 28, 29 and 30 u. Chapter 4 tells why. The mixture is not the same in every stone, so tables can only say that $M$ lies between 28.084 and 28.086 g/mol. For these balls nearly all of the heavier atoms were taken out beforehand. Such silicon has $M = 27.976\,970\,09$ g/mol.

Do you see what the last point means? The best scale in the world would not have helped with ordinary silicon. The limit was in the material.

::: check chk:eight-atoms-in-a-cube
1. Somebody counts 18 atoms in each cell, because 18 are in the picture. What number in one mole does this give with the school numbers?
2. Iron has a cell with one atom at each corner and one in the middle. How many atoms belong to the cell?
3. A cube of silicon has an edge of 1.00 cm. How many cells does it have, and how many atoms?
4. Why must the ball and the crystal in the X-rays have the same temperature?
:::

## Count them yourself

**A lab on paper.** You need the tables below and a calculator that shows at least ten digits, or a spreadsheet. The calculator of a phone will do. A program took the numbers from the papers, and no person has done the lab yet.

The question is simple. What is the number in one mole, and how many of its digits can you trust?

::: lab lab:mol-silicon (Count the atoms in a ball) {kind=data data=silicon-cell}

**The two balls.** The skin of oxide is already taken off, and all values are for 20 °C and a vacuum [@azuma2015, Table 12]. The number in brackets is the uncertainty of the last digits, so 359(11) means $359 \pm 11$ there.

| Quantity | First ball | Second ball |
| --- | --- | --- |
| Mass $m$, g | 999.698 359(11) | 999.401 250(16) |
| Volume $V$, cm³ | 430.891 2891(69) | 430.763 2225(65) |
| Edge $a$, $10^{-8}$ cm | 5.430 996 219(10) | 5.430 996 168(11) |
| Molar mass $M$, g/mol | 27.976 970 09(15) | 27.976 970 09(15) |

**The errors.** These parts belong to the first ball, in parts per thousand million of the result [@azuma2015, Table 13].

| Part | Error | Part | Error |
| --- | --- | --- | --- |
| molar mass | 5 | volume | 16 |
| cell | 5 | mass | 4 |
| skin | 10 | faults in the crystal | 3 |

**Your work.**

1. **The first ball.** Compute $\rho = m/V$ and then $N_\mathrm{A}$ from @eq:mol-silicon. Keep all the digits that you have.
2. **The second ball.** Do the same. In which digit do the two results differ?
3. **The mean.** Compare the mean of the two with the number that was fixed in 2018, and with the $5.99\times10^{23}$ of @sec:electrons-that-count-for-us.
4. **Ordinary silicon.** Take $a = 5.431\,020\,511\times10^{-8}$ cm, the value for natural silicon [@codata2022]. The density is 2.33 g/cm³, so it can lie anywhere from 2.325 to 2.335. How many digits of $N_\mathrm{A}$ are safe? Then suppose that somebody gives you a perfect density. Which digit does the molar mass spoil, with its range from 28.084 to 28.086 g/mol?
5. **One part in a million.** Make the edge of the first ball longer by one part in a million, and compute again. How far does $N_\mathrm{A}$ move? Say why before you look below.
6. **The budget.** Add the squares of the six errors and take the root, as in @eq:mol-budget. Which part has more than half of the sum of the squares? What becomes of the whole error if this part is halved?
7. **Is this a test?** A table of constants gives the volume of one mole of natural silicon as $V_\mathrm{m} = 12.058\,831\,99(60)$ cm³/mol [@codata2022]. Put it into @eq:mol-silicon with the edge from step 4. The result is astonishing. Should you trust it? Find out by thinking how somebody could have got this $V_\mathrm{m}$.
8. **How many are in the ball?** Find the number of atoms in the first ball. Then find how many cells lie side by side across it, from one side to the other.

:::

## Compare

Finish your own work first. These are our results. A small program computed them from the table.

- **Steps 1 and 2.** The densities are 2.320 070 94 and 2.320 070 98 g/cm³. The first ball gives $6.022\,140\,72\times10^{23}$ and the second $6.022\,140\,80\times10^{23}$. They agree in seven digits, and they differ by 14 parts in a thousand million.
- **Step 3.** The mean is $6.022\,140\,76\times10^{23}$. These are the digits that were fixed in 2018. The authors give the mean an error of 12 in the last two digits, so to agree in *all* digits is also luck. The battery was 0.5 percent too low, and its error was 3.3 percent. That is 1.6 million times the error of the ball (@fig:mol-silicon-budget).
- **Step 4.** With the density between 2.325 and 2.335 the result lies between 6.007 and 6.033. So the first two digits, 6.0, are safe, and the third is not. The molar mass would do its damage later, in the fourth place behind the point: its two ends give results that differ by $0.0004\times10^{23}$. That was the wall before the silicon was made pure.
- **Step 5.** $N_\mathrm{A}$ falls by three parts in a million, to $6.022\,122\,65\times10^{23}$. The edge comes in three times, once for each direction.
- **Step 6.** The root of 431 is 20.8. The volume has 256 of the 431, or 59 percent. With half of its error the whole falls from 20.8 to 15.5. The skin, which nobody sees, is second.
- **Step 7.** You get $6.022\,140\,76\times10^{23}$, right to the last digit. But this table is from 2022, and since 2019 the number is fixed. So $V_\mathrm{m}$ was not weighed. It was computed as $N_\mathrm{A}\,a^3/8$. You have undone somebody else's multiplication. You can see it in the errors, too. The error of $V_\mathrm{m}$ is three times that of $a$, with nothing added for a scale.
- **Step 8.** The ball has 35.73 mol, which is $2.15\times10^{25}$ atoms. It is 93.71 mm wide, and 173 million cells lie across it.

::: figure fig:mol-silicon-budget {fig=p1-02-silicon-budget width=1}
Where the error comes from. Each bar is the sum of the squares, cut into its parts. For the battery and for the ball the volume has the largest part. But the whole error of the ball is 1.6 million times smaller [@azuma2015, Table 13].
:::

What about the vote at the start of this section? The answer was the size of the crystal. Look at what it means in step 8. An error of 16 parts in the volume is an error of 5 parts in the width, and that is 0.5 nm. The width of the ball was known to *one cell*, out of 173 million.

**When can you believe a number?** The step that looked best, number 7, was worth nothing. It gave back what somebody had put in. The two balls are worth much more. Even they are not fully independent, for they came from one crystal, and one measurement of the cell served both. So look also at people who did something else. @fig:mol-number-through-time has the values of more than a hundred years.

::: figure fig:mol-number-through-time {fig=p1-02-number-through-time width=1}
The number in one mole. Above: Perrin's value of 1910 from small grains in water [@perrin1910], and our battery. Below: a tiny piece of the same line. "All methods" are the values that a committee took from all good measurements of its time [@codata2022]. The bars are the stated errors [@azuma2015; @andreas2011]. The dashed line is the number of today.
:::

Look at the bars of 1998, 2006, 2010 and 2014. They do not reach the dashed line, and all four miss it on the same side. The people were careful, and still the true value lay outside their error. A stated error of this sort is meant to hold in about two cases out of three. It also holds only what its authors have thought of.

And what is a ball of silicon good for, now that the number is fixed? It works the other way round. Count its atoms with a ruler and X-rays, multiply by the mass of one, and you know its mass without another weight to compare it with. In this chapter you counted by weighing. This ball is weighed by counting.

## Change one thing

- Table salt has four pairs of ions in each cell, and the cell is a cube. Its density is 2.17 g/cm³ [@pubchem2026]. Turn @eq:mol-silicon round and find the edge of the cell. About 0.56 nm should come out. You have measured something that no light microscope can show.
- Suppose that one atom in a hundred million is missing from the crystal. Which digit of $N_\mathrm{A}$ notices it, if nobody corrects for it?
- Suppose the ball was weighed with its skin, 78 millionths of a gram, but the volume was taken without it. In which direction does the result move, and by how much?
