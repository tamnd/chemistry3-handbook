---
title: Problems
---

One star is a first step. Two stars need two ideas. Three stars can take an evening, and each of them has a hint. Guess the answer before you compute it, and write the guess down. If nothing else is said, $C = \qty{138935}{kJ.pm/mol}$, and the constants are 1.7476 for the NaCl type and 1.7627 for the CsCl type. One GPa times one cm³ is one kJ.

## First steps

::: exercise exr:hld-potash-from-the-cell {level=1 kind=computation}
**From the cell to something you can measure.** The cell of potassium chloride is a cube with the edge 629.31 pm and four formula units [@swanson1953a]. It has the pattern of salt.

- *(a)* Compute $r_0$ and the pull of the charges, in kJ/mol and in eV for one formula unit.
- *(b)* Estimate the energy with $n = 9$.
- *(c)* What is the volume of one mole, and which bulk modulus belongs to $n = 9$?
- *(d)* A clear crystal is pressed from all sides with 0.1 GPa. Which part of its volume does it lose, by your number? How much shorter does an edge of 1 cm get?
:::

::: exercise exr:hld-one-distance {level=1 kind=context views=true}
Look at @fig:hld-same-distance. A friend says: "The CsCl type has more neighbours and a larger constant, so it is always the better one." Answer from three sides. What would you measure on a crystal in order to test this? How do the ions stand in the two types? What does the formula for the pull say?
:::

::: exercise exr:hld-own-row {level=1 kind=computation}
In a single row of ions, plus and minus in turn, an ion has two neighbours at each distance 1, 2, 3 and so on. The sum $1 - \frac12 + \frac13 - \cdots$ is 0.6931.

- *(a)* What is the constant of the row?
- *(b)* Which part of the constant of salt comes from the own row, and which from the own layer (@ex:hld-layers)?
- *(c)* Write the three pulls, for the row, the layer and the crystal, in kJ/mol at 282.0 pm.
:::

::: exercise exr:hld-one-term {level=1 kind=derivation}
An ion sits at the origin of salt. Count in steps of $r_0$, so that every ion has whole numbers $(x, y, z)$.

- *(a)* Show that an ion has the other sign when $x + y + z$ is odd.
- *(b)* How many ions belong to the shell of $(2, 1, 0)$? What is its term in the sum, with the sign?
- *(c)* Do the same for $(2, 1, 1)$.
- *(d)* At the distance 3 there are two different kinds of places. Find both and give the term of the shell.
:::

## One more idea

::: exercise exr:hld-double-chain {level=2 kind=derivation}
Two rows of ions, all with the distance $r_0$ from one to the next.

- *(a)* In the first row the charges are +2 and −2 in turn. How do its constant and its pull compare with a row of +1 and −1?
- *(b)* In the second row the pattern is +2, −1, −1, and again. Sit on a +2 ion. Write the first six terms of one side, in units of $C/r_0$ for a single charge at your place.
- *(c)* Add nine terms, but look at the sum only after every third one. Why after every third one?
- *(d)* The sum of one side goes to $\ln 3 = 1.0986$. How far from it are you after nine terms?
:::

::: exercise exr:hld-two-rows {level=2 kind=computation}
@fig:hld-flat-ions shows two rows without end, one step apart.

- *(a)* What does the own row give?
- *(b)* Add the other row up to the distance $\sqrt{26}$, and count the last pair by half.
- *(c)* The full sum of the other row is 0.118. What is the constant of the pair of rows?
- *(d)* The nearest ion of the other row gives 1.00. Why does the whole row give only 0.118?
:::

::: figure fig:hld-flat-ions {fig=m2-06-problem-flat-ions width=1}
Two rows of ions. The ion with the ring is yours. Distances are in steps.
:::

::: exercise exr:hld-lithium-fluoride {level=2 kind=data}
Fill the two open boxes for $\ce{LiF}$ in the table of @sec:hld-six-salts. The volume of one mole is 9.71 cm³.

- *(a)* Compute $n$ and $\ell$.
- *(b)* Compute both energies. By how much does each miss the 1046 kJ/mol from the heats? Compare with @fig:hld-six.
- *(c)* The rule of @sec:cyc-how-sudden gives $n = 6$ for this salt, the mean of 5 and 7. Is the squeeze on the side of the table?
:::

::: exercise exr:hld-magnesia-squeezed {level=2 kind=data}
Magnesia has $r_0 = \qty{210.65}{pm}$, a pull of 4611 kJ/mol and $V = \qty{11.26}{cm^3/mol}$. The table gives $n = 7$.

- *(a)* Which bulk modulus belongs to $n = 7$?
- *(b)* The measured one is 160 GPa [@drummond2002]. Which $n$ and which $\ell$ belong to it?
- *(c)* Compute both energies. How far apart are they now? Compare with @ex:hld-magnesia.
- *(d)* For salt, table and squeeze agreed. Here they do not. Which input of the model would you doubt?
:::

::: exercise exr:hld-face-of-one-kind {level=2 kind=context views=true}
@fig:hld-faces shows a cut along $(111)$. Explain from three sides why salt does not split there. What would you see on the two pieces, and what do you see on real broken grains? Which ions would stand in the two faces? Which charge would each face have, and what does that do to the energy when the gap grows?
:::

::: exercise exr:hld-check-a-sentence {level=2 kind=context}
**Check a sentence.** We invented this one, but you can meet others like it. "In a salt crystal each sodium ion is bound to one chloride ion by a strong bond of 787 kJ/mol. To break the crystal, one has to break these bonds, and so salt is hard to break." Find three faults, and write two sentences that are right.
:::

## A long evening

::: exercise exr:hld-when-eight-wins {level=3 kind=derivation}
Let each contact between two unlike ions push with $b/r^n$, with the same $b$ in both types. The NaCl type has six contacts for each formula unit and the CsCl type has eight.

- *(a)* Show that the ratio of the best distances is $\dfrac{r_8}{r_6} = \left(\dfrac{8\,M_6}{6\,M_8}\right)^{1/(n-1)}$, where $M_6$ and $M_8$ are the two constants.
- *(b)* Compute it for $n = 8$. How much energy does the CsCl type lose or gain?
- *(c)* From which $n$ on would the CsCl type win? Does such an ion exist?
- *(d)* Which parts of the energy did this model leave out? Which of them helps the CsCl type?
:::

::: exercise exr:hld-one-percent {level=3 kind=estimation}
@fig:hld-energy-curve shows the bottom of the curve for salt with $n = 8$.

- *(a)* Estimate from the bend how much the energy rises if all distances are 1 % longer. Compare with the figure.
- *(b)* How much does the *pull* change for the same 1 %? Where has the difference gone?
- *(c)* A second case. Somebody measures $r_0$ with an error of 1 % and puts it into the formula of Born and Landé. What is the error of the energy now, and why is it so much larger than in *(a)*?
- *(d)* At room temperature $RT$ is 2.5 kJ/mol. By how many percent would all distances have to stretch together to cost that much?
:::

::: figure fig:hld-energy-curve {fig=m2-06-problem-energy-curve width=1}
The bottom of the energy curve of salt, for a push with $n = 8$. The whole height of the picture is 6 kJ/mol, less than one percent of the depth.
:::

::: exercise exr:hld-squeeze-into-eight {level=3 kind=estimation}
Under pressure salt changes into the CsCl type.

- *(a)* The change belongs to 26.6 GPa [@badin2021]. Read from @fig:hld-squeeze-curve which part of the first volume is left just before it. The volume then falls by another 5 %. How many cm³ are that for one mole?
- *(b)* At the change the pressure pays with $P\,\Delta V$. How many kJ/mol are that?
- *(c)* Now without a measurement. In our simple model the CsCl type costs 23 kJ/mol more at zero pressure, and its distance is 4.1 % longer. A formula unit fills $2r_0^3$ in the NaCl type and $\frac{8}{3\sqrt3}\,r_0^3$ in the CsCl type. Which pressure would make up for the 23 kJ/mol, if the volumes did not shrink?
- *(d)* Compare with the measured pressure. Judge the model in one sentence, and name one thing that it leaves out.
:::

::: exercise exr:hld-silver-for-and-against {level=3 kind=context}
Is silver chloride a salt of ions? Write a short case for it and a short case against it, three points each. Use numbers from this chapter and from @sec:cyc-too-strong. Then give your own verdict, and say which measurement would change it.
:::

::: exercise exr:hld-split-magnesia {level=3 kind=computation}
Salt and magnesia have one pattern. The split of salt costs 0.283 J/m² and that of magnesia 1.30 J/m² [@gutshall1965].

- *(a)* Show that the pull across a cut, for each square metre, goes with $z^2/r_0^3$.
- *(b)* What do you expect for magnesia, if you begin with the measured value of salt?
- *(c)* Which charge $z$ would give the measured value?
- *(d)* The bulk modulus goes with $z^2/r_0^4$, if $n$ is the same. Use 23.7 and 160 GPa and find $z$ in this way too.
- *(e)* May you now write "the ions in magnesia have the charge 1.4"?
:::
