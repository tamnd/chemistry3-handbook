---
title: Problems
---

One star is a first step. Two stars need two ideas, or a drawing. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. One hartree is 27.2114 eV. "One determinant" always means the best one.

## First steps

::: exercise exr:mis-rest-of-lithium {level=1 kind=computation}
The three electrons of a lithium atom cost 5.392, 75.640 and 122.454 eV, one after the other [@kramida2024]. One determinant with a large set gives $-7.4327\ E_\mathrm{h}$.

- *(a)* What is the measured energy of the whole atom, in $E_\mathrm{h}$?
- *(b)* How large is the rest, in eV? How many percent of the whole is it?
- *(c)* Helium has a rest of 1.14 eV. Why does the third electron add so little?
- *(d)* You used a measured energy, and @def:mis-correlation-energy asks for the exact one without relativity. For lithium this one is $-7.47806\ E_\mathrm{h}$ [@puchalski2006]. How large is the difference in eV? Does it matter here?
:::

::: exercise exr:mis-dodge-or-decide {level=1 kind=context}
Dodge or decide? Say for each case which kind of rest is the important one, and give a reason in one sentence.

- *(a)* A neon atom.
- *(b)* A molecule of $\ce{N2}$ with its nuclei 400 pm apart.
- *(c)* A methane molecule at rest.
- *(d)* An atom with two electrons in a level, and an empty level only a little above it.
- *(e)* Ethene that is turned by 90° about its double bond, so that the two p orbitals do not overlap.
:::

::: exercise exr:mis-small-counts {level=1 kind=computation}
Half of the electrons are up and half are down.

- *(a)* How many determinants are there for 2 electrons in 4 orbitals, for 4 in 8, for 6 in 12, and for 8 in 16?
- *(b)* By which factor does the number grow from each case to the next?
- *(c)* The two cases of @fig:mis-ways-to-place have only as many orbitals as electrons. By which factor does the number grow from the one to the other? Is it larger or smaller than your factors, and why?
- *(d)* Does the factor itself stay the same?
:::

::: exercise exr:mis-order-the-errors {level=1 kind=context views=true}
Four changes:

- *A*: $\ce{HF -> H + F}$
- *B*: $\ce{C3H8 + CH4 -> 2 C2H6}$
- *C*: $\ce{H2 + F2 -> 2 HF}$
- *D*: one end of an ethane molecule turns by 60° against the other end.

*(a)* Draw a line for each pair of outer electrons, on both sides of each change. Count the lines. *(b)* Sort the four by the error that one determinant makes for their energy, from the smallest to the largest. *(c)* For which two would you believe the result without a second thought? Now look at your sorting from the other side: what would have to be true for A to have *no* error?
:::

## Two ideas at once

::: exercise exr:mis-h2-at-four {level=2 kind=computation}
*Before you compute:* at 1.4 bohr the second configuration brought 0.56 eV. The nuclei of $\ce{H2}$ are now 4 bohr apart. Will it bring less, about the same, or more?

In the smallest set the numbers at this distance are $E_1 = -0.7611$, $E_2 = -0.5590$ and $K_{12} = 0.2651\ E_\mathrm{h}$.

- *(a)* Compute the energy of the mixture with @eq:mis-two-by-two.
- *(b)* How much does the second configuration bring, in eV?
- *(c)* Two atoms in this set have $-0.9332\ E_\mathrm{h}$. Is the molecule bound at 4 bohr, by one determinant and by two?
- *(d)* $K_{12}$ is only one and a half times as large as at 1.4 bohr. Why is the gain nearly nine times as large?
:::

::: exercise exr:mis-three-shares {level=2 kind=computation}
The share of the second configuration in the lower state of a table of two by two is
$$ w_2 = \frac12\Bigl(1 - \frac{d}{\sqrt{d^2 + K_{12}^2}}\Bigr), \qquad d = \frac{E_2 - E_1}{2} . $$

- *(a)* Compute it for $\ce{H2}$ in the smallest set:

| $R$, bohr | $E_1$, $E_\mathrm{h}$ | $E_2$, $E_\mathrm{h}$ | $K_{12}$, $E_\mathrm{h}$ |
| --- | --- | --- | --- |
| 1.4 | −1.1167 | 0.4606 | 0.1813 |
| 4 | −0.7611 | −0.5590 | 0.2651 |
| 10 | −0.5960 | −0.5958 | 0.3373 |

- *(b)* What do you get when $d$ is much smaller than $K_{12}$? And when it is much larger?
- *(c)* At 1.4 bohr the share is one part in 80. Why does it still lower the energy by 0.56 eV?
:::

::: exercise exr:mis-row-of-ions {level=2 kind=data}
Atoms and ions with two electrons, computed with a large set that was fitted to each nucleus:

| Ion | $Z$ | One determinant, $E_\mathrm{h}$ | All configurations, $E_\mathrm{h}$ |
| --- | --- | --- | --- |
| $\ce{H-}$ | 1 | −0.4879 | −0.5276 |
| $\ce{He}$ | 2 | −2.8616 | −2.9032 |
| $\ce{Li+}$ | 3 | −7.2363 | −7.2792 |
| $\ce{Be^2+}$ | 4 | −13.6110 | −13.6546 |
| $\ce{B^3+}$ | 5 | −21.9858 | −22.0298 |
| $\ce{C^4+}$ | 6 | −32.3606 | −32.4049 |

- *(a)* Compute the rest of each, in eV. How does it change along the row?
- *(b)* How does the whole energy change along the row?
- *(c)* Find a reason. In a cloud that is $Z$ times as small the electrons are closer, so the push is larger. What else is larger?
- *(d)* The energy of $\ce{H}$ is $-0.5\ E_\mathrm{h}$. What does one determinant say about the second electron of $\ce{H-}$, and what is true?
- *(e)* *What does this number not say?* The rest is nearly the same for all six. Can you conclude that one determinant is equally good for all six?
:::

::: exercise exr:mis-pair-of-beryllium {level=2 kind=data views=true}
Two beryllium atoms: each has a full 2s orbital, so nobody would draw a bond between them. For decades calculations disagreed about this molecule. More than a hundred of them had been published when its spectrum was measured in 2009 and settled the matter [@merritt2009]. The molecule exists.

::: figure fig:mis-problem-bond-of-a-metal-pair {fig=q1-14-problem-bond-of-a-metal-pair width=0.95}
For @exr:mis-pair-of-beryllium. The energy of two beryllium atoms against their distance, by one determinant and by all configurations of the four outer electrons, set cc-pVTZ. The dots are computed, and lines join them. Zero is two separate atoms.
:::

- *(a)* What does one determinant say about the bond?
- *(b)* Read the place and the depth of the lowest point of the other curve. Compare the depth with the bond of $\ce{H2}$, 4.75 eV.
- *(c)* The full curve has a strange shape on its right side. What is strange?
- *(d)* Count the pairs on both sides. By the rule of @sec:mis-does-not-cancel the error should be small. Why is the rule no help here?
- *(e)* Look at the drawing once more. Suppose somebody had measured only the part beyond 400 pm. Which wrong value for the depth could he have guessed?
:::

::: exercise exr:mis-any-angle {level=2 kind=derivation}
Two orbitals $s$ and $p$ are turned by an angle $\theta$:
$$ a = \cos\theta\ s + \sin\theta\ p, \qquad b = -\sin\theta\ s + \cos\theta\ p . $$

- *(a)* Show that $a$ and $b$ are at right angles to each other and normalized, when $s$ and $p$ are.
- *(b)* Show that $a^2 + b^2 = s^2 + p^2$ at each point.
- *(c)* Show that the determinant of $a$ and $b$ is equal to the one of $s$ and $p$ for every angle.
- *(d)* Now only $s$ is filled, with one electron, and $p$ is empty. Which of these statements still holds?
:::

::: exercise exr:mis-why-too-short {level=2 kind=context}
In the smallest set the second configuration lowers the energy of $\ce{H2}$ by 0.0206 $E_\mathrm{h}$ at 1.4 bohr and by 0.0393 $E_\mathrm{h}$ at 2 bohr.

- *(a)* Sketch a valley, and below it a second curve that is lowered in this way. On which side of the old lowest point is the new one?
- *(b)* What happens to the stiffness of the bond? In which direction do you expect the vibrations of one determinant to be wrong?
- *(c)* Explain to a friend, without a formula, why the gain grows with the distance.
- *(d)* A larger set makes most bonds a little shorter. One determinant makes them too short. What can happen when both errors meet, and why is that dangerous?
:::

## Three stars

::: exercise exr:mis-one-half {level=3 kind=derivation}
Two hydrogen atoms are far apart, so A and B do not overlap. Then $\psi_1 = (\mathrm{A} + \mathrm{B})/\sqrt2$ and $\psi_2 = (\mathrm{A} - \mathrm{B})/\sqrt2$.

- *(a)* Multiply out $\psi_1(1)\psi_1(2)$ and $\psi_2(1)\psi_2(2)$. Which terms have both electrons at one nucleus?
- *(b)* Find the combination of the two in which these terms are gone. What are the two shares?
- *(c)* Find the other combination. What does it describe, and how much higher is its energy? One atom with two electrons has the extra push $(11|11)$.
- *(d)* Show with @eq:mis-k12 that $K_{12} = \tfrac12(11|11)$ here, and that @eq:mis-two-by-two gives your answers of (b) and (c).
:::

::: exercise exr:mis-next-water {level=3 kind=estimation}
From one water molecule to two in the set cc-pVDZ, the number of determinants grew from $1.8 \times 10^{9}$ to $4.3 \times 10^{19}$.

- *(a)* Assume that a computer gets twice as good every two years. How long do you wait for the second molecule? And for the third?
- *(b)* How many electrons in as many orbitals can you treat with $10^{15}$ determinants? Try 20, 24 and 28.
- *(c)* A quantum computer can hold a function of many electrons in another way: it needs about one quantum bit for each orbital and each direction of spin, and the number grows in a straight line with the set [@aspuruguzik2005]. How many does it need for one to six molecules of water? (@fig:mis-problem-quantum-computer)
- *(d)* What does the straight line in the figure *not* say? Name two things that you would ask before you order such a machine.
:::

::: figure fig:mis-problem-quantum-computer {fig=q1-14-problem-quantum-computer width=0.95}
For @exr:mis-next-water. One to six water molecules in the set cc-pVDZ: the numbers that an ordinary computer has to store (scale on the left, in powers of ten), and the quantum bits for the same function (scale on the right, in steps of 50).
:::

::: exercise exr:mis-two-far-molecules {level=3 kind=derivation}
Two $\ce{H2}$ molecules are far apart, each at 1.4 bohr, in the smallest set. Write 1 for "this molecule has its pair in $\psi_1$" and 2 for "in $\psi_2$". There are four configurations: 11, 21, 12 and 22. Let $2d = E_2 - E_1 = 1.5773\ E_\mathrm{h}$ and $K_{12} = 0.1813\ E_\mathrm{h}$, and count the energy from 11.

- *(a)* What is the gain of one molecule, and what must it be for two?
- *(b)* Somebody takes only 11, 21 and 12, because "two pairs at once are rare". Show that the gain is $\sqrt{d^2 + 2K_{12}^2} - d$, and compute it. How much is lost?
- *(c)* Do the same for 100 molecules, with $100\,K_{12}^2$. Which part of the right gain is left?
- *(d)* Show that with 22 the result is right. What is the share of 22, in terms of the shares of one molecule?
- *(e)* What do you learn for a method that adds "all changes of one pair" to a determinant, when the molecules get larger?
:::

::: exercise exr:mis-fit-the-rest {level=3 kind=data}
The rest of the first atoms, computed with coupled clusters and a large set:

| Atom | He | Li | Be | B | C | N | O | F | Ne |
| ---- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Electrons | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| Rest in eV | 1.15 | 1.23 | 2.58 | 3.30 | 4.14 | 5.06 | 6.79 | 8.69 | 10.68 |

- *(a)* Draw the rest against half the number of electrons.
- *(b)* Lay a line from the origin through helium, and one through neon. Which rests lie outside the two?
- *(c)* From boron to nitrogen the new electrons have equal spin. From oxygen to neon each new one finds a partner. Compare the steps. What do you see?
- *(d)* Make a rule of your own with *two* numbers: one for each pair of opposite spin, and one for something else. Test it on water (10.2 eV) and on $\ce{N2}$ (15 eV).
- *(e)* How large is the error of your rule beside a bond? What can such a rule be used for, and for what not?
:::

::: exercise exr:mis-card-for-a-museum {level=3 kind=context}
A museum shows the large picture of an orbital. You are asked for the card beside it: 80 words at most, for visitors of twelve years and older.

- *(a)* Write the card. It must be true, and it must not use the words *function*, *determinant* and *quantum*.
- *(b)* Give it to somebody who has not read this book. Ask what an orbital is. Write the answer down.
- *(c)* Change the card once. Which word had caused the trouble?
- *(d)* Compare your card with ours in the solutions. Find one weak point in ours.
:::
