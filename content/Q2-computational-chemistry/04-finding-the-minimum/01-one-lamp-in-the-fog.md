---
title: One lamp in the fog
---

What does the lamp show? In this section you read the forces in the output of a program and say which way each atom goes. You also see why a program can have all of them for a small price.

## One height and nine slopes {#sec:min-lamp}

Take a water molecule in a bad shape. Both bonds are 120 pm long, and the angle is 90°. The Hartree-Fock method with the set cc-pVDZ gives the energy $E = -75.94305\,E_\mathrm{h}$. That is one height, and by itself it says nothing about the way.

Now move one atom a little. The energy changes. If it rises when the atom goes to the right, then left is the good direction. A molecule has three directions for each atom, so there are $3N$ of these slopes for $N$ atoms, and for water there are nine.

::: definition def:min-gradient (Gradient and force) {lean="none: a definition, with nothing to prove"}
The *gradient* $\mathbf g$ of a molecule is the list of the $3N$ slopes of its energy, one for each coordinate of each atom. The *force* on the atoms is the same list with the other sign, $\mathbf F = -\mathbf g$. The slope points uphill, and the force points downhill.
:::

::: figure fig:min-nine-numbers {fig=q2-04-nine-numbers width=1}
The slopes of the bad water molecule as a program prints them, in $E_\mathrm{h}$/bohr. Beside them are the forces as arrows. HF/cc-pVDZ, computed here.
:::

::: example ex:min-read-forces (Read nine numbers)
*Which way does each atom of @fig:min-nine-numbers go, and how strong is the push?*

*The hydrogen atom H1.* It lies on the $x$ axis, 120 pm to the right of the oxygen atom. Its slopes are +0.1292 along $x$ and +0.0091 along $y$. So the energy *rises* when it goes to the right. The force goes to the left, back to the oxygen atom. The bond is too long.

*The small number.* Along $y$ the force is −0.0091, so H1 is also pushed down a little, away from the other hydrogen atom. The angle is too small.

*The oxygen atom.* Its slopes are −0.1383 along $x$ and along $y$. The force goes to the right and up, to the middle between the two hydrogen atoms.

*A test that costs nothing.* Add the three numbers along $x$: $-0.1383 + 0.1292 + 0.0091 = 0.0000$. All forces of a free molecule add to zero. If they did not, the molecule could fly away by its own push.

*How strong?* One $E_\mathrm{h}$/bohr is 82.4 nanonewtons. So the bond pulls with
$$ \qty{0.129}{} \times \qty{82.4}{nN} = \qty{10.6}{nN}. $$
It is a small number, but a proton has little mass. Without the rest of the molecule this force would give it $6 \times 10^{18}$ metres per second for each second.
:::

::: figure fig:min-forces-sum {fig=q2-04-forces-sum-to-zero width=1}
The three forces of the bad water molecule. Put one behind the other, they come back to the start.
:::

You see that the program has said two things about the molecule, in its own language. The bonds are too long, and the angle is too small. Both are right.

## A slope is a difference {#sec:min-slope-difference}

Where does a slope come from? You know the plain way from F1. Compute the energy a little to the left and a little to the right, subtract, and divide by the way between them.

::: figure fig:min-slope-difference {fig=q2-04-slope-as-a-difference width=1}
The energy of water while one $\ce{O-H}$ bond is pulled. Two points close together give the slope between them. HF/cc-pVDZ, computed here.
:::

::: example ex:min-slope-difference (A slope from two energies)
*One $\ce{O-H}$ bond of water is pulled along $x$, and the rest stays. The program gives −76.025691 $E_\mathrm{h}$ at 98 pm and −76.021740 $E_\mathrm{h}$ at 102 pm. How large is the slope at 100 pm?*

*The way.* One bohr is 52.918 pm. From 98 to 102 pm it is $4/52.918 = 0.07559$ bohr.

*The slope.* The energies differ by 0.003951 $E_\mathrm{h}$, so
$$ g = \frac{\qty{0.003951}{}}{\qty{0.07559}{}} = \qty{0.0523}{}\,E_\mathrm{h}/\mathrm{bohr}. $$

*Compare.* The program gives 0.0527 for the slope at 100 pm. We are off by one percent, because the curve bends between the two points. With points 0.4 pm apart the error would be a hundred times smaller. But then the two energies differ only in the fourth decimal, and the program must compute them with great care.
:::

For one bond this is fine. But water has nine slopes, and each needs two energies. That is 18 calculations for one step of the walk. Ethanol needs 54 and alanine 78. This would kill every plan.

The way out is one of the best bargains of this field. The program knows its own formula for the energy, and it can take the slope of the formula with pencil rules, piece by piece, as you do in calculus. In the Hartree-Fock method most of the work is already done when the energy is ready, so all $3N$ slopes *together* cost about as much as a few energies, however many atoms there are.

::: figure fig:min-price-of-slope {fig=q2-04-price-of-a-slope width=1}
The time of one energy and of all slopes for ethanol and butane, in two sets of functions. Beside it stands what the slopes would cost by differences. HF, computed here on one server.
:::

In the larger set, one energy of ethanol took 2.4 s of the processor and all 27 slopes together took 5.2 s. That is the price of about two energies. By differences you would pay for 54 energies, which is more than two minutes. For butane, one energy took 8.0 s and all 42 slopes 21 s, against 84 energies and eleven minutes by differences. The times are rough, because other programs ran on the same server. You can see it in the small set, where the larger molecule seems to be the cheaper one.

(Ethanol is a liquid and butane a gas, and both catch fire easily [@cameoethanol2026; @cameobutane2026]. In this chapter they are lists of places.)

## The walk has a name {#sec:min-optimization}

Now you have all that the hiker has: a height, a slope in each direction, and the freedom to take a step.

::: definition def:min-optimization (Geometry optimization) {lean="none: a definition, with nothing to prove"}
A **geometry optimization** changes the places of the nuclei step by step, until the energy does not fall any more. At each step a program computes the energy and the slopes, and a rule turns them into the next step.
:::

Two workers share this job. One is the program for the electrons. It gets the places and gives back a height and the slopes. It is slow and exact, and it remembers nothing from the last place except a good first guess for its orbitals. The other one is the walker. It knows nothing about electrons. It gets numbers and says where to go next, in a millisecond.

This is good news for you. The walker does not care if the height comes from a molecule or from a formula on a page. So you can learn everything about walking on a land that you can draw.

::: check chk:min-forces
1. A hydrogen atom has the slopes 0.000, −0.020 and 0.000. Which way is it pushed?
2. A program prints the slopes of two of the three atoms of water: (0.03, 0.00, 0.00) and (−0.01, 0.02, 0.00). What are those of the third one?
3. How many slopes has methanol, $\ce{CH3OH}$? How many energies would you need for them by differences? (Methanol is a poison that can blind and kill [@pubchemmethanol2026]. Here it is only a formula.)
4. In @fig:min-check-which-way, which arrow belongs to which mistake: a bond that is too short, a bond that is too long, an angle that is too large?
:::

::: figure fig:min-check-which-way {fig=q2-04-check-which-way width=1}
Three water molecules, each with one mistake in its shape. The arrows are the forces.
:::
