---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute, and write the guess down. 1 hartree is 2625.5 kJ/mol, and at 298 K $RT = 2.479$ kJ/mol. All of this is work on paper.

## First steps

::: exercise exr:aga-read-the-methods {level=1 kind=context}
**Read the methods paragraph.** It is invented.

"We computed four shapes of the molecule with B3LYP and a triple-zeta basis. The program was version 2.15 of PySCF. Shape 2 lies 1.4 kJ/mol above shape 1 in Gibbs energy at 298.15 K and 1 bar. The structures are in the supplement."

- *(a)* Name three things that this paragraph does better than the one in @fig:aga-holes.
- *(b)* Name five places where you must still guess.
- *(c)* Which of your five can move the 1.4 kJ/mol most? Give a reason.
- *(d)* Where in a folder would you look for each of the five?
:::

::: exercise exr:aga-pencil-sum {level=1 kind=data}
A checksum with 64 signs needs a machine. Here are two for the pencil. Write the digits of a line one after the other. The *plain sum* adds them. The *counted sum* multiplies the first digit by 1, the second by 2, the third by 3, and so on, and adds the products.

The line is 7.0, 284.8, 213, so the digits are 7 0 2 8 4 8 2 1 3.

- *(a)* Compute both sums.
- *(b)* Now 213 becomes 231. Compute both sums again. Which one finds the change?
- *(c)* Find a change of two digits that the counted sum does not find.
- *(d)* Why do programs use a sum with 64 signs?
:::

::: exercise exr:aga-digits {level=1 kind=computation}
You run the same input four times, on different machines. The energies are −323.4567812, −323.4567835, −323.4567798 and −323.4567821 hartree. (The numbers are invented.)

- *(a)* How far apart are the largest and the smallest one, in hartree and in kJ/mol?
- *(b)* How many decimals in hartree would you print?
- *(c)* You want the gap between two shapes in kJ/mol with one decimal. Do these four runs worry you?
- *(d)* With a larger basis the energy goes down by 0.09 hartree. What do the digits after the second decimal say about the true energy?
:::

::: exercise exr:aga-order-the-arrows {level=1 kind=context}
Here are eight steps of a study in the wrong order: *make the table*, *write the input*, *make the sums of all files*, *write down the versions*, *run*, *write the sentence of the report*, *draw the figure*, *write down the question*.

- *(a)* Put them in order. Two of them can stand at more than one place. Which ones?
- *(b)* Which steps may be done by hand, and which should a program do?
- *(c)* Draw the border of @law:aga-one-command into your list.
- *(d)* You find a mistake in the input. Which steps must you do again?
:::

## Two ideas, or a graph

::: exercise exr:aga-two-widths {level=2 kind=derivation}
Two curves have their lowest place at the same volume $V_0$, but one is narrower: $E_1 = k_1 x^2$ and $E_2 = k_2 x^2$ with $x = V - V_0$. The range goes from $-w$ to $+w$.

- *(a)* Write down $E_1 - E_2$ and show that $\Delta = |k_1 - k_2|\,w^2/\sqrt 5$.
- *(b)* Compute it for $k_1 = 10$ and $k_2 = 12$ meV/Å⁶ and $w = 1$ Å³.
- *(c)* The two curves of @ex:aga-two-curves have equal bends and are 0.2 Å³ apart. Which gap is larger, and could you have seen it from the lowest places only?
- *(d)* Somebody compares two programs by $V_0$ only and finds "no difference". Name a use of the curve for which this is not enough.
:::

::: exercise exr:aga-old-version {level=2 kind=data}
**Guess the error first.** A group computed three shapes of a molecule with version 1 of a program. Two years later it computes them again with version 2. The energies in hartree are invented.

| Shape | Version 1 | Version 2 |
| --- | ---: | ---: |
| a | −323.40112 | −323.41346 |
| b | −323.40068 | −323.41302 |
| c | −323.39874 | −323.41095 |

- *(a)* The first decimal that has changed is the second one. Is this a catastrophe? Guess, and write it down.
- *(b)* How far has each shape moved, in kJ/mol?
- *(c)* Compute the gaps from a to b and from a to c with both versions.
- *(d)* A student has lost the output of shape b from version 1. She takes the new one and compares it with the old energy of a. What does she find?
- *(e)* Write a rule of one line for your folder.
:::

::: exercise exr:aga-two-tables {level=2 kind=data}
@fig:aga-problem-tables shows two tables of the same study, one from the paper and one from the folder. The raw output is beside them.

- *(a)* Make the gaps from the raw output, in kJ/mol, with one decimal.
- *(b)* In three lines the two tables differ. Which table is right in each line, if one is?
- *(c)* Find a cause for each of the three differences.
- *(d)* Which of the three would the program `13-check-my-study` find, if the folder held only the second table and the raw output?
:::

::: figure fig:aga-problem-tables {fig=q2-13-problem-two-tables width=1}
For @exr:aga-two-tables. The energies of five shapes from the raw output, and two tables of the gaps. All numbers are invented.
:::

::: exercise exr:aga-what-may-go {level=2 kind=context}
Your disk is full. Your study has these files: *(1)* the inputs, 12 kB; *(2)* the raw outputs, 3 MB; *(3)* the files with all functions of all shapes, 9 GB; *(4)* the structures at the end of each walk, 40 kB; *(5)* the figures, 5 MB; *(6)* the program for the tables, 6 kB; *(7)* the outputs of four runs that stopped with an error, 200 kB; *(8)* the versions, 1 kB.

- *(a)* Which files can you make again, and how long would it take?
- *(b)* Which ones go first, and how much room do you win?
- *(c)* A friend wants to throw away file 7, "because nothing is in it". What do you say?
- *(d)* How large is the folder that you give to a stranger? Compare it with one photograph from a telephone, about 3 MB.
:::

::: exercise exr:aga-one-library {level=2 kind=estimation views=true}
Two programs give the same energy. Later you learn that both call the same library for one part of the work.

- *(a)* In a picture: draw the two programs as two chains from the question to the number, once with the shared library and once without it.
- *(b)* In numbers: say that a fault that spoils the number sits in the library with a chance of 1 in 50, and in the rest of each program with a chance of 1 in 20. How large is the chance that both numbers are spoiled by the *same* fault, with the shared library?
- *(c)* Now each program has a library of its own. How large is the chance that both numbers are spoiled? Would they still agree?
- *(d)* Go back to @fig:aga-pairs. What would you like to know about two programs that are only 0.2 meV apart?
:::

::: exercise exr:aga-no-seed {level=2 kind=estimation views=true}
A random search with 50 starts found the lowest shape three times. The paper does not give the seed.

- *(a)* In a picture: draw 50 small squares, and fill those that found the lowest shape.
- *(b)* In numbers: take 3 in 50 as the chance for one start. A stranger makes 50 new starts. How probable is it that he does not find the lowest shape at all?
- *(c)* And if he makes only 10 starts?
- *(d)* What does he gain if he has the seed? What does he *not* learn then?
- *(e)* Which one sentence should stand in the paper?
:::

## Three stars

::: exercise exr:aga-write-the-paragraph {level=3 kind=context}
Write the methods paragraph for the small study of @sec:aga-small-study, in at most 120 words.

- *(a)* Write it from the folder in @fig:aga-tree and from the first page. Do not leave out why you chose what you chose.
- *(b)* Go through it with the nine marks of @fig:aga-holes. Which marks do not apply to balls of argon?
- *(c)* Strike out every word that a reader would not miss.
- *(d)* Give it to somebody, and ask which sentence he had to read twice.
:::

::: exercise exr:aga-how-many-seeds {level=3 kind=estimation}
**Guess the number first.** A result may depend on the seed. You run it with $n$ seeds, and all of them give the same answer. How large must $n$ be until you can say, "It does not depend on the seed"?

- *(a)* Let $p$ be the share of all seeds that give another answer. What is the chance that $n$ runs do not meet one of them?
- *(b)* This chance shall be 5 percent. Show that $p \approx 3/n$ for small $p$.
- *(c)* Three seeds agree, as in our small study. What do you know about $p$?
- *(d)* How many runs do you need to say "fewer than one seed in 100 gives another answer"?
- *(e)* The three temperatures of our study are not equal, 208.2, 208.8 and 202.8 K. What is the right question for a result that is a number with a scatter?
:::

::: exercise exr:aga-delta-from-size {level=3 kind=derivation}
Near its lowest place the energy of a crystal is $E = \dfrac{B_0}{2V_0}\,(V - V_0)^2$, where $B_0$ is the stiffness.

- *(a)* Two programs have the same $B_0$, and their volumes differ by a small $\delta$. Show that the gap between the curves is a straight line, $E_1 - E_2 \approx \dfrac{B_0\,\delta}{V_0}\,(V - V_0)$.
- *(b)* Take the mean of its square from 6 percent below to 6 percent above $V_0$. Show that $\Delta \approx 0.0346\,B_0\,\delta$.
- *(c)* 1 GPa·Å³ is 6.24 meV. Make $\Delta \approx f\delta$ out of it, with $f$ in meV/Å³ and $B_0$ in GPa.
- *(d)* Compute $f$ for silver, $B_0 = 90$ GPa, and for magnesium, 36 GPa. Compare with the table of @lab:aga-one-page-of-2016.
- *(e)* Two programs are 1 meV apart for silver. How far apart are their volumes, in percent?
- *(f)* The volume has gone out of the factor. Say in words why a small atom and a large atom with the same stiffness give the same $f$.
:::

::: exercise exr:aga-repair {level=3 kind=data}
A colleague has left the laboratory. You find his folder and let the program look. It says:

```text
first-page.txt   ok
input.txt        changed
raw/seed-1.txt   ok
raw/seed-2.txt   missing
raw/seed-3.txt   ok
raw/seed-5.txt   not in the list
table.txt        ok
versions.txt     ok
seed?            seed      1 2 3 5 (input.txt)
version?         version   go1.27.5 linux/amd64 (versions.txt)
table again?     ANOTHER ONE
4 holes
```

- *(a)* Tell a harmless story that explains all four holes.
- *(b)* Tell one that is not harmless.
- *(c)* What do you look at first to tell the two apart?
- *(d)* You can run seed 2 again. Which file tells you if the new output is the old one, although the old one is gone?
- *(e)* Write the order in which you repair the folder. What must *not* be your first step?
:::

::: exercise exr:aga-stranger-gap {level=3 kind=context}
A stranger repeats your gap between two shapes from your paragraph. You printed 1.9 kJ/mol, and she gets 2.7.

- *(a)* By which factor do the two gaps differ in the ratio of the shapes at 298 K?
- *(b)* Give three causes for the 0.8 kJ/mol. They should come from three different marks of @fig:aga-holes.
- *(c)* For each cause name one test that takes less than a minute.
- *(d)* She has your folder now and gets 1.9. Which of the three ways of @def:aga-three-words has worked, and what is still open?
- *(e)* Which of the two numbers is right?
:::
