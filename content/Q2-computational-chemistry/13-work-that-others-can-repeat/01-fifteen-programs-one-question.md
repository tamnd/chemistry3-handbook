---
title: Fifteen programs, one question
---

Here you open the list of the fifteen programs. You learn how two of them are compared with one number, and what you may say when that number is small.

## What each program gives {#sec:aga-what-each-gives}

Squeeze a crystal a little, and its energy goes up. Pull it a little wider, and the energy goes up again. In between there is a lowest place. That is the volume the crystal takes when nobody touches it. And if the curve is narrow around the lowest place, the crystal is hard to squeeze.

::: figure fig:aga-energy-volume {fig=q2-13-energy-against-volume width=1}
The energy of silver against the room for one atom, by one program. The lowest place gives the size. The bend gives the stiffness.
:::

Each program computed the energy at a few volumes near the lowest place and laid a smooth curve through the points. The whole exam consists of such curves, one for each crystal. In the public folder of the study a curve is stored as three numbers: the volume $V_0$ at the lowest place, the stiffness $B_0$ there, and a third one for how the stiffness changes under pressure [@deltacodes2020]. For silver and the program WIEN2k the line says 17.85 Å³, 90 GPa and 5.4.

What about the height of the curve? Nobody compares it. Some programs count all electrons. Others leave out the inner ones and put a prepared *potential* in their place, so their energies have another size altogether. You know the way out from every chapter of this volume: an energy says nothing until you subtract another one. So each curve is moved up or down until its lowest place stands at zero.

## One number for two curves {#sec:aga-one-number}

Now you have two curves for silver, from two programs. They lie nearly on top of each other. How far are they apart? You could compare the two volumes. But then two programs with equal volumes and different stiffness would look the same. It is better to look at the whole gap between the curves.

::: definition def:aga-delta (The gap between two energy curves) {lean="none: a definition, with nothing to prove"}
Two programs give the curves $E_1(V)$ and $E_2(V)$ for one crystal, both with zero at their own lowest place, in meV for each atom. Let the volume go from 6 percent below to 6 percent above the mean of the two volumes $V_0$. The number
$$ \Delta = \sqrt{\text{mean of } \bigl(E_1(V) - E_2(V)\bigr)^2 \text{ over these volumes}} $$ {#eq:aga-delta}
is the gap between the curves.
:::

For two *programs* one takes the mean of $\Delta$ over all crystals. The authors of the study brought this number into use in 2014 [@lejaeghere2014]. It is a root mean square, like the one in Chapter 12, but it runs over volumes and not over molecules.

A meV for each atom is small. One mole of atoms makes 0.096 kJ out of it. So a $\Delta$ of 1 meV is one part in 26 of the $RT$ of a warm room.

::: example ex:aga-two-curves (Two curves by hand)
*Two invented programs give, for an invented crystal, $E_1 = 10\,(V - 16.0)^2$ and $E_2 = 10\,(V - 16.2)^2$, with $V$ in Å³ and $E$ in meV. How large is $\Delta$ between 15 and 17 Å³?*

*Make the gap.* Write $x = V - 16$. Then $E_1 - E_2 = 10x^2 - 10(x - 0.2)^2 = 4x - 0.4$. The square has gone, and a straight line is left.

*Cut the range into four strips* of 0.5 Å³ and take the middle of each.

| $V$ | 15.25 | 15.75 | 16.25 | 16.75 |
| --- | ---: | ---: | ---: | ---: |
| gap, meV | −3.4 | −1.4 | +0.6 | +2.6 |
| its square | 11.56 | 1.96 | 0.36 | 6.76 |

*Take the mean of the squares and the root.* The mean is $20.64/4 = 5.16$, and its root is 2.3 meV.

*Look back.* With a thousand strips it is also 2.3. The two volumes differ by one part in 80, and that makes a gap of 2 meV. The gap has two signs. A plain mean would let them cancel, and that is why the squares are there.
:::

::: figure fig:aga-two-curves {fig=q2-13-two-curves-one-number width=1 interactive=two-curves-one-number}
The two curves of @ex:aga-two-curves, and the gap between them below. On a screen you move the second curve and watch the number.
:::

## The list is open {#sec:aga-list-open}

Fifteen programs make 105 pairs. We took the newest entry of each program from the public folder and computed $\Delta$ for all pairs ourselves.

::: figure fig:aga-pairs {fig=q2-13-table-of-pairs width=1}
Each square is a pair of programs, and its shade is their $\Delta$, the mean over all crystals that both have computed. The program in the last line stands apart from all others. Computed by us from the curves in the public folder [@deltacodes2020].
:::

Look along the lines of @fig:aga-pairs before you read the numbers. Nearly the whole table is light. Of the 105 pairs, 41 are closer than 1 meV and 83 are closer than 2 meV. In the middle stands 1.2 meV. Think of what these people have in common. They do not share the grid, the functions, the way to treat the inner electrons or the language of the program. They share the question and the functional. It was not always so. A later paper with many of the same authors says that ten years earlier the common programs did not agree like this [@bosoni2023].

And one line is dark. The program DACAPO is about 6 meV away from *every* other one. Now you see what a table of pairs is good for. If you have two programs that differ, you do not know who is wrong. If you have fifteen, and fourteen of them stand together, you have a suspicion. It is only a suspicion. Fourteen could share a mistake.

The abstract of the paper says it more politely: recent methods agree well, and older ones less so [@lejaeghere2016]. But "older" does not have to mean the program. Look at @fig:aga-old-and-new.

::: figure fig:aga-old-and-new {fig=q2-13-old-and-new width=1}
One program, CASTEP, with the eight sets of potentials that are in the public folder. Each point is the $\Delta$ against the same reference program. The name of the program is the same in all eight lines.
:::

All eight entries come from the program CASTEP. The oldest set of potentials gives 6.5 meV. For one family of sets we can follow the work over the years: 3.4, then 2.5, then 0.5 and 0.5. The program that adds up stayed the same, and its potentials were made again. This work is still going on. In 2023 one common library changed its potentials for fourteen elements, among them sodium, copper and iodine, after such a comparison [@bosoni2023]. So the exam did more than give marks.

It also tells you something for your next report. "We used CASTEP" is not a full sentence. With one set of potentials it means 0.5 meV and with another 6.5.

## Agreement and truth {#sec:aga-agreement-truth}

Now back to the piece of silver on the table. For the room of one atom the fifteen programs give numbers between 17.74 and 17.98 Å³. They agree within 1.4 percent. You could be proud of such a result.

The measured value is 16.85 Å³.

::: figure fig:aga-same-and-wrong {fig=q2-13-same-and-wrong width=1}
The volume for each atom in six crystals: open circles for the fifteen programs, a line for the measured value, and the distance in percent. For each crystal all fifteen stand on the same side of the line.
:::

*All* fifteen are too large, by 5 to 7 percent. For gold it is 6 to 8 percent. The reason is not in any program. It is in the question. All of them were asked to use the functional PBE, and PBE makes the atoms of most crystals take a little too much room, 3.6 percent in the mean [@lejaeghere2014]. Fifteen honest clerks have added up the same wrong price list.

In the language of F3, the study tests how close the answers lie to each other, and not how close they lie to the truth. Against the measured crystals fourteen of the programs have a $\Delta$ between 22 and 24 meV. That is about twenty times the gap between two of them.

::: misconception mis:aga-agree-right (If all programs agree, the number is right)
"Fifteen programs from fifteen groups say the same. What more do you want?" It sounds right, because fifteen *people* who saw the same thing are good witnesses. But these witnesses did not look at the silver. They all worked out the same equations, and they show that the equations were solved well. An error that sits in the equations is in all fifteen answers, with the same size. For silver it is 1 Å³, and you can work it out yourself for five other crystals in @lab:aga-one-page-of-2016. F5 has the same trap for a single analysis (@mis:onc-rebuilt-is-true). We found no study that asked people about this idea.
:::

Then what is the exam good for? For a great deal. Suppose your program and the measurement disagree. There are two suspects, the program and the functional. If your program has passed the exam, one suspect is gone, and you know where to look. That is why the bug hunters go first and the chemists second.

## Three ways to do it again {#sec:aga-three-ways}

"Repeat it" can mean three things, and people quarrel because they mean different ones. We give each a plain name.

::: definition def:aga-three-words (Again, rebuilt, another way) {lean="none: a definition of words, with nothing to prove"}
- *Again*: the same person makes the number a second time, with the same files on the same machine.
- *Rebuilt*: another person makes it from the same files, on another machine.
- *Another way*: another person gets only the question. He takes his own program and his own settings.
:::

Each step finds something that the one before it cannot find. If "again" fails, something is loose: a seed, a clock, a race between threads. If "rebuilt" fails, something was only in your head or only on your computer. If "another way" fails, there is a mistake in one of the programs, or the question was not as clear as you thought. The fifteen programs are a test of the third kind.

And after the third step you still have not asked nature. That is a fourth step, and it needs a measurement (Chapter 12).

Be careful with the long words. Journals write *repeatable*, *reproducible* and *replicable*, and they do not agree on which is which. In F3 the reproducibility of a method is a standard deviation between laboratories (@def:tru-conditions). F5 says *rebuild* for the same files and the same output (@sec:onc-same-or-true), and so do we. If you find one of the long words in a paper, look which files the second person had.

::: check chk:aga-agreement
1. Two programs have the same $V_0$ for a crystal, but one curve is narrower. Is $\Delta$ zero?
2. Which of the four sentences in @fig:aga-check-agreement does the study of the fifteen programs support?
3. You have two programs and they differ by 10 meV for one crystal. You may ask one more program. What can you learn, and what not?
4. A friend runs your input file on her machine and gets your number to the last printed digit. Which of the three ways is it, and what has she shown?
:::

::: figure fig:aga-check-agreement {fig=q2-13-check-agreement-shows width=1}
For the check: four sentences about the fifteen programs.
:::
