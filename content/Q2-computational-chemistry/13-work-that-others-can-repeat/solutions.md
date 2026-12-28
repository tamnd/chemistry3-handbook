---
title: Solutions
---

## Check yourself

::: answer chk:aga-agreement
1. No. The gap between a narrow and a wide curve grows on both sides of the lowest place. On a screen you can set it in @fig:aga-two-curves.
2. A and D. Sentence B is wrong for silver, and the programs agree on it. Sentence C is wrong too: one program has a gap of 0.5 or 6.5 meV, and the set of potentials decides. For D there are many pairs closer than 1 meV, so 10 meV cannot come from the equations.
3. If the third one stands with one of the two, you have a suspicion about the other. You have no proof, since two programs can share a mistake or a set of potentials. And you learn nothing about the measured crystal.
4. It is the second way, *rebuilt*. She has shown that your files hold all that is needed. She has not shown that your settings are good, that the program has no mistake, or that nature agrees.
:::

::: answer chk:aga-holes
1. Which functional ("common"). Which library of potentials, and which version. How high the energy of the plane waves went. How dense the grid was. Which volumes, and how many. What kind of curve. Which program, and which version. If the volume is one at absolute zero or in a warm room. That makes eight, and with the word "standard" you may count nine.
2. You can get the energy and the structure of each shape again, because the coordinates are there. You cannot test the claim that there is no lower shape.
3. The table can be made again in a second, so you lost nothing. Without the raw output you have numbers and no way to check them, or you must run all again.
4. The program would stop if a needed value were missing. What you did not set can still be open, and then the usual value of that version is taken. The input also does not say which version it was, and not why.
:::

::: answer chk:aga-folder
1. There is `input-a.txt`, but no input for program B. The stranger can still make the table from the raw outputs. She cannot run program B again with the same settings, unless its raw output prints them.
2. Harmless: somebody added a fourth run and forgot the list. Or a run with an error was kept, and nobody wrote it down. Not harmless: a run that did not fit was left out of the table, and nobody said so.
3. It says `changed` for the first page and counts one hole. That is right, because the file is another one. You make a new list, and in the history you write what you changed and why.
4. Because the list shows that nobody changed the table with a pencil. If the table is made again and comes out different, you want to know which of the two is the one of the first day.
:::

::: answer chk:aga-decimals
1. The total energy: −79.71235 hartree, with five decimals, since the sixth is in the scatter. The gap: 3.4 kJ/mol. The share: 71 ± 8 percent, or better "about 70 percent". A change of 1 kJ/mol in $G$ moves a share $p$ by about $p(1-p)/RT = 0.71 \times 0.29/2.479 = 0.08$.
2. The second one. The tenth is rounding. The second decimal is 26 kJ/mol, so another functional, basis or usual value is behind it.
3. Which program and which version, since there are two forms of B3LYP. If there was a correction for dispersion. And which structure the energy belongs to.
4. The density does not change any more from step to step, and the energy fits the input. You do not know if another start would lead to a lower energy, and also not if the method is good.
:::

::: answer chk:aga-study
1. A, C and E. C has room to spare: these shapes lie 20 to 25 kJ/mol up, and an error of 2 does not bring them back. B has three digits, and one kilojoule moves the first one (@ex:aga-one-kilojoule). D is wrong: the jet was cold, and most shapes had slid into other valleys before anybody looked.
2. A share at 298 K comes from $G$ and not from the energy at rest. With $G$ the family of II has 29 of 100, and shape I has 50. The sentence does not say which energy was used, and the bar is missing, too.
3. No. The constants hang on the places of the atoms, and they test the shape. A method can have good shapes and poor energies.
4. It is not wrong as long as it says how it searched. It is now known to be incomplete, and the shares must be made again if the new shape lies low.
:::

## First steps

::: solution exr:aga-read-the-methods
*(a)* It names the functional. It names the program with its version. It gives the temperature and the pressure. The structures are there as numbers, we hope.

*(b)* For example: which triple-zeta basis; if there was a correction for dispersion; the grid; how the four shapes were found, and if there are more; if the waves were computed with the same method, and how slow waves were treated; when the walk stopped.

*(c)* The correction for dispersion, if one shape is folded and the other is open. The two shapes have the same bonds, so much of the error of the basis goes out of the gap. But the attraction between parts of the molecule that touch is there on one side only. The treatment of a slow wave is a good answer, too.

*(d)* Basis, dispersion, grid and stop rule stand in the input, and most programs print them in the raw output. The way to the shapes stands on the first page or in the input of the search, with its seed.
:::

::: solution exr:aga-pencil-sum
*(a)* Plain: $7 + 0 + 2 + 8 + 4 + 8 + 2 + 1 + 3 = 35$. Counted: $7 + 0 + 6 + 32 + 20 + 48 + 14 + 8 + 27 = 162$.

*(b)* The plain sum is 35 again. The counted one is $7 + 0 + 6 + 32 + 20 + 48 + 14 + 24 + 9 = 160$. Only the counted sum finds it. The plain one cannot find any exchange of places.

*(c)* The two changes must take away as much as they add. Make the 8 at place 4 smaller by 2, which takes away 8. Make the 1 at place 8 larger by 1, which adds 8. The digits 7 0 2 6 4 8 2 2 3 have the counted sum 162 as well.

*(d)* Two files with the same counted sum are easy to find, and by chance many pairs have one. For a sum of 64 signs nobody knows how to find a second file, and an accident will not do it.
:::

::: solution exr:aga-digits
*(a)* $-323.4567798 - (-323.4567835) = 0.0000037$ hartree, or 0.0097 kJ/mol.

*(b)* Five decimals are safe: −323.45678. The sixth is already in the scatter.

*(c)* No. A gap has the scatter of two energies, about 0.01 kJ/mol, and that is ten times smaller than the digit you print.

*(d)* Nothing. They are the same again on every machine, and they belong to this basis and this method. The true energy is somewhere else, and a better basis has moved the *second* decimal by nine.
:::

::: solution exr:aga-order-the-arrows
*(a)* Question, input, versions, run, table, figure, sentence, sums. The versions can be written before or after the run, but on the same day. The figure can come before the table, because both are made from the raw output. The sums come last, when nothing changes any more.

*(b)* By hand: the question, the input and the sentence. All others are work for a program, and a good program prints its version by itself.

*(c)* It lies right after the run. Table and figure stand on the side of the command, and the numbers in the sentence should come from there as well.

*(d)* All that come after it: run, table, figure, sentence and sums. Look at the versions again too, because the program may be a newer one by now. The question stays.
:::

## Two ideas, or a graph

::: solution exr:aga-two-widths
*(a)* $E_1 - E_2 = (k_1 - k_2)x^2$. The mean of $x^4$ from $-w$ to $w$ is $\frac{1}{2w}\cdot\frac{2w^5}{5} = w^4/5$. The root gives $\Delta = |k_1 - k_2|\,w^2/\sqrt5$.

*(b)* $2/2.236 = 0.89$ meV.

*(c)* The shifted curves have 2.3 meV, which is larger. From the lowest places you would have seen only the shifted ones. The gap of (b) does not show there at all.

*(d)* The stiffness itself, and all that hangs on it: how far a crystal gives way under pressure, or how fast its atoms shake.
:::

::: solution exr:aga-old-version
*(b)* a: $-0.01234 \times 2625.5 = -32.4$ kJ/mol. b: the same. c: $-0.01221 \times 2625.5 = -32.1$ kJ/mol.

*(c)* From a to b: 1.2 kJ/mol with both versions. From a to c: 6.2 with version 1 and 6.6 with version 2.

*(a)* It is not a catastrophe. The total energies have moved by 32 kJ/mol, and the gaps by 0.0 and 0.3. The usual values of the program were changed, and the shapes feel it nearly alike.

*(d)* $(-323.41302 + 323.40112) \times 2625.5 = -31.2$ kJ/mol. The shape that was 1.2 *above* is now 31 *below*. Nothing in the two outputs looks wrong. She can only see it in the line with the version.

*(e)* "All energies that are subtracted from each other come from one version with one set of settings."
:::

::: solution exr:aga-two-tables
*(a)* b: 1.2. c: 5.4. d: 6.1. e: 9.8 kJ/mol.

*(b)* In line c the paper is right. In line d the paper is right. In line e nobody can say it from five decimals. $0.00375 \times 2625.5 = 9.85$, and the end of it was cut off.

*(c)* Line c: 5.4 and 4.5, two digits have changed places. So a hand typed this table. Line d: $6.1/4.184 = 1.5$, so the number is in kcal/mol. Line e: a rounding. One of the two tables was made from an output with more decimals.

*(d)* All three. The table made again from the raw output is not equal to the one in the folder. The program says only `ANOTHER ONE`. It prints the new table, and you find the lines yourself. It would complain about the rounding in line e as loudly as about the unit in line d.
:::

::: solution exr:aga-what-may-go
*(a)* The figures in a second, with file 6. The files with the functions by running again, from the structures at the end of the walks. The raw outputs also only by running again, and then their last digits will be others. Inputs, structures, versions and the program were made once.

*(b)* File 3. You win 9 GB, and all the others together have less than 10 MB.

*(c)* Four starts ended badly, and this is a result about the method. The next person who takes the same start will thank you. And without the file nobody can tell if you left them out because of an error or because of the number.

*(d)* About 3.3 MB without the figures, as much as one photograph. There is no reason to give less.
:::

::: solution exr:aga-one-library
*(a)* Without sharing there are two chains that touch only at the question. With the library both chains run through one box, and a fault in the box reaches both numbers.

*(b)* 1 in 50. A fault in the library spoils both in the same way, and the two numbers agree.

*(c)* Each chain has a fault with a chance of about $1/50 + 1/20 = 0.07$. Both have one with $0.07^2 \approx 0.005$, or 1 in 200. And two separate faults will hardly give the same wrong number, so you would *see* it.

*(d)* If they share potentials, functions or parts of the code. A small gap between two relatives is a weaker sign than one between two strangers.
:::

::: solution exr:aga-no-seed
*(b)* $(1 - 0.06)^{50} = 0.045$, about 1 in 22.

*(c)* $0.94^{10} = 0.54$. He misses it more often than not.

*(d)* With the seed he gets the same 50 starts and the same three finds. That shows that your files are complete. He does not learn if there is a still lower shape that all 50 starts missed.

*(e)* For example: "The lowest shape was found by 3 of 50 random starts (seed 7)." Then the reader can do the sum of (b) himself.
:::

## Three stars

::: hint exr:aga-write-the-paragraph
Begin with what you wanted to know, and not with the program.
:::

::: solution exr:aga-write-the-paragraph
*(a)* One answer of 106 words. "How warm is a box of argon after its crystal has fallen apart? We put 108 balls in the order of a crystal into a box that goes on at its walls. Two balls attract and repel each other by the rule of Lennard and Jones, which is enough for round atoms without charge. Each ball got a push that belongs to 400 K. We let them move for 10 ps in steps of 10 fs and took the mean temperature from 5 to 10 ps. Three runs with the seeds 1, 2 and 3 gave 208, 209 and 203 K. Inputs, versions, raw output and the program for the table are in the folder argon-207."

*(b)* Marks 2, 3 and 5 have no meaning here, because there is no functional, no correction and no solvent. In place of them stands one line about the rule for the pairs, with its two numbers. Mark 4 has none either, since nobody looked for a minimum.

*(c)* Our text does not give the size of the box. Did you miss it? Then it belongs in.

*(d)* No answer from us. Change the sentence that he names.
:::

::: hint exr:aga-how-many-seeds
For small $p$, $\ln(1 - p) \approx -p$. And $\ln 0.05 = -3.0$.
:::

::: solution exr:aga-how-many-seeds
*(a)* $(1 - p)^n$.

*(b)* $n\ln(1 - p) = \ln 0.05 = -3.0$, and with $\ln(1 - p) \approx -p$ this gives $p \approx 3/n$.

*(c)* For $n = 3$ the short formula is too rough. $(1 - p)^3 = 0.05$ gives $p = 0.63$. So more than half of all seeds could give another answer, and you would still meet three that agree once in 20 times.

*(d)* About 300.

*(e)* "How much do the runs scatter, and how well is their mean known?" The standard deviation of the three is 3.3 K, and the standard uncertainty of the mean is $3.3/\sqrt3 = 1.9$ K. So write 207 ± 2 K, and remember that three runs give only a rough idea of the scatter (Chapter 12).
:::

::: hint exr:aga-delta-from-size
Write $E_2 = \frac{B_0}{2V_0}(x - \delta)^2$ with $x = V - V_0$, and leave out the term with $\delta^2$.
:::

::: solution exr:aga-delta-from-size
*(a)* $E_1 - E_2 = \frac{B_0}{2V_0}\bigl(x^2 - (x - \delta)^2\bigr) = \frac{B_0}{2V_0}(2x\delta - \delta^2) \approx \frac{B_0\delta}{V_0}x$. In the second term of $B_0/(2V_0)$ the small change of $V_0$ was left out as well.

*(b)* The mean of $x^2$ from $-w$ to $w$ is $w^2/3$, with $w = 0.06\,V_0$. So $\Delta = \frac{B_0\delta}{V_0} \cdot \frac{0.06\,V_0}{\sqrt3} = 0.0346\,B_0\,\delta$.

*(c)* $f = 0.0346 \times 6.24 \times B_0 = 0.216\,B_0$.

*(d)* Silver: $0.216 \times 90 = 19.5$. Magnesium: $0.216 \times 36 = 7.8$ meV/Å³. The table has 20 and 8.

*(e)* $\delta = 1/19.5 = 0.051$ Å³. Of 17.85 Å³ this is 0.3 percent.

*(f)* The bend of the curve goes with $1/V_0$, so the curve of a large atom is flatter. But the range of 6 percent is wider for it, by the factor $V_0$. The two go out against each other.
:::

::: hint exr:aga-repair
A run with one seed gives the same output again, if the program and its version are the same.
:::

::: solution exr:aga-repair
*(a)* Seed 2 gave a run with an error. The colleague took it out, ran seed 5 in its place, and added the 5 to the input. Then he left, before he had made a new table and a new list.

*(b)* Seed 2 gave a number that he did not like. He ran other seeds until one gave a better number. Seed 4 is not in the folder, and nobody knows what it gave.

*(c)* The history of the folder, or a copy on another computer. If there is none, run seeds 2 and 4 again and look at what comes out.

*(d)* `sums.txt`. It still has the sum of `raw/seed-2.txt`. If the new file has the same sum, it is the old one to the last sign.

*(e)* First make a copy of all as it is. Then run seed 2, compare the sum, and put the file back. Run seed 4 as well, and write into the first page what you found. Make the table from *all* runs. Make a new list at the end. The new list must not be the first step, because then all holes are closed and nobody will see them again.
:::

::: hint exr:aga-stranger-gap
A Gibbs energy moves by $RT\ln$ of something, by a slow wave, or by a correction.
:::

::: solution exr:aga-stranger-gap
*(a)* $\mathrm{e}^{0.8/2.479} = 1.38$.

*(b)* For example: the correction for dispersion was left out or is another one (mark 3). A slow wave was treated in another way, so the entropy of one shape is different (marks 4 and 9). Her version has another form of the functional or another grid (marks 8 and 9). The step from 1 bar to 1 mol/L is *not* a cause, because it moves both shapes alike.

*(c)* Compare the two gaps in $E$, without the waves. If they are equal, the cause sits in the waves or in the entropy. Compare the total energies of one shape: if they differ in the second decimal, functional, basis or version is another one. Compare the first lines of the two outputs, where the version stands.

*(d)* *Rebuilt*. She used your files. It is still open if another program gives the same with the same method, and if the method is good for this molecule.

*(e)* Perhaps none. If the paragraph leaves the correction open, both are answers to a question that was not clear. Which one is nearer to nature is a question for a measurement or for a better method.
:::
