---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute, and write the guess down. All levels are given as $x$, so $\alpha + x\beta$ is the energy. All of this is work on paper.

## First steps

::: exercise exr:huc-ring-with-a-tail {level=1 kind=computation}
Three carbon atoms, 1, 2 and 3, are a ring. A fourth one hangs at atom 1.

- *(a)* Write the table of zeros and ones. How many ones has it?
- *(b)* Somebody claims that $x = 2.170$ is a level, with the coefficients 0.612, 0.523, 0.523 and 0.282 for the atoms 1 to 4. Test it at each atom with the rule of the neighbours.
- *(c)* The other levels are 0.311, −1 and −1.481. What is the sum for four electrons, and what is the gain against two double bonds?
- *(d)* Can you star this molecule? What do you see in the levels?
:::

::: exercise exr:huc-ring-of-nine {level=1 kind=computation}
Find the levels of a ring of nine atoms, with a compass or with @eq:huc-ring. How many electrons fill it up to a whole pair? Which charge has the ring then? Compute the sum for 8, 9 and 10 electrons.
:::

::: exercise exr:huc-which-ring-gains {level=1 kind=computation views=true}
Which of these ions is filled up to a whole pair, and which is not?

- *(a)* the ring of three with one minus charge;
- *(b)* the ring of four with two plus charges;
- *(c)* the ring of five with one plus charge;
- *(d)* the ring of seven with one minus charge;
- *(e)* the ring of nine with one minus charge.

Now change the view. For (c) and (d) draw the polygon in its circle and put the electrons on the corners. Then change it once more. Say in words what the *molecule* can do with its atoms if its last pair is not full.
:::

::: exercise exr:huc-red-to-blue {level=1 kind=data}
Put rings of six side by side in a row. The model gives these gaps at the border: 2 for one ring, 1.236 for two, 0.828 for three, 0.590 for four and 0.439 for five, all in units of $\beta$. Three rings are anthracene. It takes in light of up to about 375 nm [@wikipediaanthracene2026], and you see a white powder.

- *(a)* Which size of $\beta$ in eV fits this?
- *(b)* With it, which wavelengths do you expect for four and for five rings? Which colour does each of them take out of white light (@fig:huc-problem-red-to-blue)?
- *(c)* Four rings are yellow to orange [@wikipediatetracene2026], and five are dark blue [@wikipediapentacene2026]. Where is the model right?
:::

::: figure fig:huc-problem-red-to-blue {fig=q1-12-problem-red-to-blue width=1}
For @exr:huc-red-to-blue. Molecules with three, four and five rings in a row, their gaps from the model, and the colours of the light that your eye can see.
:::

## Two ideas at once

::: exercise exr:huc-chain-of-five {level=2 kind=derivation}
A chain has five atoms. Do not use @eq:huc-chain. Use the mirror in the middle.

- *(a)* The functions that change their sign in the mirror have $c_3 = 0$, $c_4 = -c_2$ and $c_5 = -c_1$. Find their two levels with the rule of the neighbours.
- *(b)* The others have $c_4 = c_2$ and $c_5 = c_1$. Find their three levels.
- *(c)* The chain has five electrons. Where is the one without a partner? Give its probability at each atom.
- *(d)* Compare with a drawing with two double bonds and one dot. At which atoms can the dot stand?
:::

::: exercise exr:huc-benzyl {level=2 kind=computation}
Take benzene and put one more carbon atom at a corner. This is the frame of benzyl, with seven atoms. Star the atom outside and every second one after it.

- *(a)* How many atoms have a star? What follows for the levels?
- *(b)* In a function at $\alpha$ each atom has a sum of neighbours that is zero. Begin with the coefficient $a$ at the corner opposite to the outer atom, and walk through the molecule. Find all seven coefficients.
- *(c)* Make the sum of the squares 1.
- *(d)* The cation has no electron in this function. Where is its plus charge, and how much of it is there? Do you need a computer for this?
:::

::: exercise exr:huc-two-rings-one-bond {level=2 kind=computation}
Before you compute: two rings of benzene are joined by one bond. In a flat molecule all functions of the cloud can touch, so flat should be best. Do you expect to find it flat?

The model gives $16.383\beta$ for the flat molecule with twelve electrons. The bond between the rings has the order 0.370. If the rings are turned against each other by an angle $\theta$, the coupling of this one bond is $\beta\cos\theta$.

- *(a)* What is the gain against two molecules of benzene, in kJ/mol, with $\beta$ from the heat of benzene?
- *(b)* What is the sum at $\theta = 90°$?
- *(c)* In the gas the molecule is found with $\theta$ = 44°. To make it flat costs 6.0 kJ/mol, and to turn it to 90° costs 6.5 kJ/mol [@wikipediabiphenyl2026]. What does the model not know?
- *(d)* How long should the bond between the rings be?
:::

::: exercise exr:huc-test-the-length-rule {level=2 kind=data}
Azulene was not among the molecules that made the line in @fig:huc-order-against-length. So it can test the line. Here are the bond orders from the model and the measured lengths [@nistgeometry2022]. The atoms 3a and 8a are the two that both rings share.

| Bond | Order | Length, pm |
| --------- | ------ | ------ |
| 1 to 2 | 0.656 | 140.5 |
| 3 to 3a | 0.596 | 141.4 |
| 3a to 4 | 0.586 | 137.7 |
| 4 to 5 | 0.664 | 140.7 |
| 5 to 6 | 0.639 | 139.8 |
| 3a to 8a | 0.401 | 148.4 |

- *(a)* Compute the six lengths from @eq:huc-length. What is the largest miss?
- *(b)* Which bond is the longest by the model? And by the measurement?
- *(c)* A friend uses the line to say which of the five bonds round the edge is the shortest. Would you let her?
:::

::: exercise exr:huc-twins {level=2 kind=computation views=true}
You hang a group on one atom $r$ of a molecule. It pulls electrons, and the model takes this in with one change: at atom $r$ the diagonal has $\alpha + 0.2\beta$. For a small change each level moves by the change times the square of its coefficient at $r$.

- *(a)* In naphthalene both border functions have the square 0.181 at C1. What happens to the gap of $1.236\beta$?
- *(b)* In azulene the filled border function has the square 0.295 at C1, and the empty one 0.004. At C6 the squares are 0 and 0.261. The gap is $0.878\beta$. What happens to it if the group sits at C1? And at C6?
- *(c)* Now change the view: what happens to the *wave* that is taken in, and in which direction does the colour move? Then change it again and find both cases in @fig:huc-why-azulene-is-blue, without a number.
:::

::: exercise exr:huc-fullerene {level=2 kind=data}
The ball $\ce{C60}$ in @fig:huc-problem-fullerene has 60 atoms with three neighbours each. It is not flat, so the model has no full right here. A computer gives these levels. The number after the point says how many functions have the same level.

3 · 1, 2.757 · 3, 2.303 · 5, 1.820 · 3, 1.562 · 4, 1 · 9, 0.618 · 5, −0.139 · 3, −0.382 · 3, −1.303 · 5, −1.438 · 3, −1.618 · 5, −2 · 4, −2.562 · 4, −2.618 · 3

- *(a)* Fill in 60 electrons. Is the last level full? How large is the gap?
- *(b)* Compute the energy for each atom. Benzene has 1.333, and an endless flat sheet has 1.575.
- *(c)* How many electrons can the ball take up before it has to open the next but one level?
- *(d)* The levels do not lie in pairs. What does this tell you about the rings?
- *(e)* The 30 bonds between two hexagons have the order 0.601, and the 60 bonds at the pentagons 0.476. Test this with your sum from (b). Which bonds are shorter?
:::

::: figure fig:huc-problem-fullerene {fig=q1-12-problem-fullerene width=0.9}
For @exr:huc-fullerene. The ball of 60 carbon atoms. Dark green lines are bonds between two hexagons, and grey ones belong to a pentagon.
:::

## Problems for an evening

::: exercise exr:huc-one-electron-each {level=3 kind=derivation}
Prove the last sentence of @law:huc-pairing. The molecule is alternant, each of its $N$ atoms brings one electron, and $N$ is even with no level at $\alpha$. Show that $q_r = 1$ for each atom. Then say what changes if some levels lie at $\alpha$ and each of them holds one electron. Which bond orders must be zero if you compute $\sum_j n_jc_{jr}c_{js}$ for two atoms that both have a star?
:::

::: exercise exr:huc-gain-dies {level=3 kind=derivation}
Rings of $N$ atoms with $N$ electrons, $N$ even.

- *(a)* Show that the sum of $x$ over the electrons is $4/\sin(\pi/N)$ for $N = 4n + 2$ and $4/\tan(\pi/N)$ for $N = 4n$.
- *(b)* For the open chain it is $2/\sin\frac{\pi}{2(N+1)} - 2$. Show that for large $N$ both kinds of rings gain $2 - 4/\pi = 0.727$ against the chain.
- *(c)* How fast does the *difference* between the two kinds vanish? From which $N$ on is it below 0.1?
- *(d)* What does this say about the sentence "a ring with 30 electrons is aromatic because 30 is $4 \cdot 7 + 2$"?
:::

::: exercise exr:huc-overlap-back {level=3 kind=derivation}
Put the overlap $s$ of neighbours back. The equation is $\mathsf H c = E\,\mathsf S c$ with $\mathsf H = \alpha\,\mathsf 1 + \beta\,\mathsf A$ and $\mathsf S = \mathsf 1 + s\,\mathsf A$.

- *(a)* Show that each eigenvector of $\mathsf A$ solves it, and find @eq:huc-overlap.
- *(b)* Compute both levels of ethene for $s = 0.25$. What happens if you put four electrons into them? What does this say about two atoms of helium?
- *(c)* Compute the gain of butadiene and of benzene again. Is the ratio of the two gains the same as before?
- *(d)* Does this repair the two values of $\beta$ from the heats?
:::

::: exercise exr:huc-gap-that-stays {level=3 kind=data}
Butadiene, hexatriene and octatetraene take in light of 217, 252 and 304 nm [@wikipediaconjugated2026].

- *(a)* Show that a chain with an even number $N$ has the gap $4\sin\frac{\pi}{2(N+1)}$ in units of $\beta$.
- *(b)* Draw the three energies in eV against this gap, and put a line through them. What does it give for an endless chain?
- *(c)* The dye of the carrot has a chain of 22 carbon atoms and takes in light of about 470 nm [@clark2023]. What does your line say? What does a line through zero and through the point of butadiene say, and which colour would a carrot have?
- *(d)* Where does the energy come from that stays when the chain gets endless?
:::

::: exercise exr:huc-triangles {level=3 kind=context}
Cut triangles out of a sheet of hexagons, as in @fig:huc-problem-graphene-edge. The first is benzene, the next has 13 carbon atoms and the third 22.

- *(a)* Star them. How many atoms with and without a star has each?
- *(b)* How many levels lie at $\alpha$, at least? How many electrons sit there?
- *(c)* What would you expect for the spins in the third triangle?
- *(d)* On which atoms do these electrons sit, those with or those without a star? Look at the edge: what kind of atom does each side of the triangle show?
- *(e)* The molecule with 22 atoms was first made and seen on a surface in 2017 [@wikipediatriangulene2026]. Why was it hard to put it into a bottle?
:::

::: figure fig:huc-problem-graphene-edge {fig=q1-12-problem-graphene-edge width=1}
For @exr:huc-triangles. Three triangles of hexagons with 6, 13 and 22 carbon atoms. The edges run in zigzag.
:::
