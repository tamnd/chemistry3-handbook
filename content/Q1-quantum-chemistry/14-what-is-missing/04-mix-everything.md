---
title: Mix everything
---

One determinant is not enough. So take more of them. This is the most direct cure that there is, and with two it fits on a page. With all of them it is exact, for the chosen functions. The trouble is the word *all*.

## Two by two for hydrogen {#sec:mis-two-by-two}

Go back to the card of $\ce{H2}$ from Chapter 13. It has two functions, A and B, and they give two orbitals: the sum $\psi_1$, which holds both electrons, and the difference $\psi_2$, which is empty. Now you need the second one.

There are two configurations that belong together: both electrons in $\psi_1$, and both in $\psi_2$. The first has the energy $E_1$, the second a much higher one, $E_2$. What ties them?

Only the push between the electrons can. The energy of motion and the pull act on one electron at a time, and the two configurations differ in the places of *both* electrons. So a term with one electron finds nothing to connect. The push acts on a pair, and it can lift a pair.

::: proposition prop:mis-two-by-two (Two configurations of one pair) {concept=configuration-interaction lean="none: der:pic-one-mixing has the table; the integral is a definition"}
Let $E_1$ and $E_2$ be the energies of a pair in the orbital $\psi_1$ and of a pair in $\psi_2$. The two configurations are tied by the exchange integral of the two orbitals,
$$ K_{12} = \iint \psi_1(1)\,\psi_2(1)\,\frac{1}{r_{12}}\,\psi_1(2)\,\psi_2(2)\,\mathrm{d}\tau_1\,\mathrm{d}\tau_2 , $$ {#eq:mis-k12}
and the lower energy of the mixture is
$$ E = \frac{E_1 + E_2}{2} - \sqrt{\Bigl(\frac{E_2 - E_1}{2}\Bigr)^2 + K_{12}^2} . $$ {#eq:mis-two-by-two}
:::

It is the integral that you know from the triplet of helium, @eq:spi-exchange-integral. There it was the distance of two levels. Here it lets a pair jump. *One integral, two jobs.*

::: example ex:mis-h2-with-two (A part of the missing energy, by hand)
*The question.* How much does the second configuration bring at 1.4 bohr, with the numbers of the card?

*What you have.* $S = 0.6593$, $H_{11} = -1.1204$, $H_{12} = -0.9584$, and the pushes $(11|11) = 0.7746$, $(11|22) = 0.5697$, $(11|12) = 0.4441$, $(12|12) = 0.2970$ (@sec:scf-h2-one-step). We print four digits and compute with more, so your last digit may differ by one or two. One determinant has $E_1 = -1.1167\ E_\mathrm{h}$.

*Step 1. The second configuration.* In $\psi_2 = (\mathrm{A} - \mathrm{B})/\sqrt{2(1 - S)}$ one electron has the bare energy
$$ \frac{H_{11} - H_{12}}{1 - S} = \frac{-\qty{0.1620}{}}{\qty{0.3407}{}} = -\qty{0.4756}{} . $$
Two electrons in it push each other with
$$ \frac{(11|11) + (11|22) - 4\,(11|12) + 2\,(12|12)}{2\,(1 - S)^2} = \frac{\qty{0.1619}{}}{\qty{0.2322}{}} = \qty{0.6975}{} . $$
With the push of the nuclei, $1/1.4 = 0.7143$, this makes
$$ E_2 = 2 \times (-\qty{0.4756}{}) + \qty{0.6975}{} + \qty{0.7143}{} = \qty{0.4606}{}\ E_\mathrm{h} . $$

*Step 2. The tie.* Put $\psi_1$ and $\psi_2$ into @eq:mis-k12 and multiply out. Most terms cancel, and
$$ K_{12} = \frac{(11|11) - (11|22)}{2\,(1 - S^2)} = \frac{\qty{0.2049}{}}{\qty{1.1306}{}} = \qty{0.1813}{} . $$

*Step 3. The table.* Half of the distance is $(0.4606 + 1.1167)/2 = 0.7886$, and the mean is $-0.3281$. So
$$ E = -\qty{0.3281}{} - \sqrt{\qty{0.7886}{}^2 + \qty{0.1813}{}^2} = -\qty{0.3281}{} - \qty{0.8092}{} = -\qty{1.1373}{}\ E_\mathrm{h} . $$

*Read it.* The energy went down by $0.0206\ E_\mathrm{h}$, or 0.56 eV. The exact value at this distance is $-1.1745$. So there is still a miss of $0.037\ E_\mathrm{h}$, or 1.0 eV. That is the fault of a set with two functions.
:::

::: figure fig:mis-two-by-two-for-h2 {fig=q1-14-two-by-two-for-h2 width=1}
The table of two by two for $\ce{H2}$ at 1.4 bohr. Two levels, one tie, and the result, 0.0206 $E_\mathrm{h}$ below the lower level.
:::

And the shares? The second configuration enters with the number $(E - E_1)/K_{12} = -0.02056/0.1813 = -0.113$. The minus sign takes something away from the places where both electrons are at one atom, as in @sec:pic-second-function. Its square is 0.013, so its share is 1.3 percent. A share of one percent has brought half an electronvolt.

Now let the atoms go. The two orbitals become equally good, $E_2 - E_1$ goes to zero, and only the tie is left: $E = E_1 - K_{12}$. Both shares become one half. @exr:mis-one-half asks you to show it.

## All of them {#sec:mis-all-of-them}

With two functions and two electrons there is not much more to mix. With more functions there are more empty orbitals, and each way to put the electrons into the orbitals is one configuration. When you mix them all, you get the best energy that these functions can give. This is called *full* configuration interaction, and it is exact for the set.

How many ways are there? Count the two directions of spin by themselves (@fig:mis-ways-to-place).

::: figure fig:mis-ways-to-place {fig=q1-14-ways-to-place width=1}
Two electrons in two orbitals, one up and one down: 2 × 2 = 4 ways. Four electrons in four orbitals: 6 ways for the two that are up, 6 for the two that are down, 36 together.
:::

::: proposition prop:mis-growth (The number of ways) {lean="none: a count with binomial coefficients"}
A molecule has $N$ electrons, half of them up and half down, and $M$ orbitals. The number of determinants is
$$ D = \binom{M}{N/2}^2, \qquad \binom{M}{k} = \frac{M\,(M - 1)\cdots(M - k + 1)}{k\,(k - 1)\cdots 1} . $$ {#eq:mis-growth}
When the molecule and the set grow together, $D$ is *multiplied* by about the same factor for each new piece. It does not only add up.
:::

::: example ex:mis-count-for-water (One molecule of water)
*The question.* How many determinants does one water molecule have in the set cc-pVDZ, with 24 functions? And two molecules?

*The calculation.* There are 10 electrons, so
$$ \binom{24}{5} = \frac{24 \times 23 \times 22 \times 21 \times 20}{5 \times 4 \times 3 \times 2 \times 1} = \qty{42504}{}, \qquad D = \qty{42504}{}^2 = \qty{1.8}{} \times 10^{9} . $$
For two molecules with 20 electrons and 48 functions
$$ D = \binom{48}{10}^2 = (\qty{6.54}{} \times 10^{9})^2 = \qty{4.3}{} \times 10^{19} . $$

*What does it mean?* Each determinant needs its number in the memory, 8 bytes. One water molecule fills 14 gigabytes, and a good computer has them. Two water molecules fill $3.4 \times 10^{20}$ bytes. That is 340 million disks of one terabyte. And cc-pVDZ is a small set.
:::

::: figure fig:mis-explosion {fig=q1-14-explosion width=1}
The number of determinants for one to six water molecules, in two sets. Each step of the scale on the left is a factor of $10^{10}$. The dashed line marks the largest calculation that we found.
:::

How far can one go with the largest machines? A paper of 2025 reports a calculation with more than $10^{15}$ determinants, for a molecule with three atoms. It took a day and a half on a thousand computers [@shayit2025]. Two water molecules in a small set need forty thousand times as many. *The exact way is closed*, and faster machines do not open it. A machine that is a thousand times as fast does not take you even to the next molecule of water.

## Most of them are tiny {#sec:mis-most-are-tiny}

But look at what is in the great pile. For water in the small set 6-31G there are 1,656,369 determinants, and our computer can take them all. @fig:mis-most-are-tiny has their weights, sorted from the largest to the smallest.

::: figure fig:mis-most-are-tiny {fig=q1-14-most-are-tiny width=1}
The weights of all determinants of $\ce{H2O}$ in the set 6-31G, in falling order. Both scales go in factors of ten.
:::

The first one, the determinant of Chapter 13, has 95.5 percent by itself. The next one has 0.3 percent. With 106 determinants you have 99 percent of the function, and with 463 of them 99.9 percent. Of the other million and more many are exactly zero, because the symmetry of the molecule forbids them, and the rest are tiny.

So one could leave most of them out. That is true, and all practical methods live from it. But two warnings go with it.

- *Which ones?* You know the weights only after the calculation. A good method has to guess in advance which ones will count.
- *Tiny is not nothing.* A thousand small weights together can hold an electronvolt. And what you leave out must be left out *fairly*, the same for the molecule and for its pieces. @exr:mis-two-far-molecules shows a mixing that forgets this.

::: check chk:mis-growth
1. How many determinants are there for two electrons, one up and one down, in 10 orbitals? And in 100?
2. @fig:mis-check-growth has a table with one empty field. Which number belongs there, roughly?
3. Why does $K_{12}$ tie the two configurations of $\ce{H2}$, and not the energy of motion?
4. Somebody says: "In ten years computers will be a hundred times as fast, and then we shall take all configurations for benzene." What do you answer?
:::

::: figure fig:mis-check-growth {fig=q1-14-check-growth width=0.85}
For question 2. Water molecules in the set cc-pVDZ and the number of their determinants.
:::
