---
title: What comes out
---

You have done by hand what a program does for a molecule with a hundred electrons. Only the size is different. Now look at the results of such programs, first where the method is good and then where it can never be.

## Atoms and their shells {#sec:scf-atoms}

Take a large set of functions, so large that more of them would change nothing on this page. Then nearly all that is left is the error of the method itself. @fig:scf-atoms has the energies of the first ten atoms from one determinant, each as a share of the measured energy.

::: figure fig:scf-atoms {fig=q1-13-atoms-from-the-method width=1}
Total energies of the atoms from hydrogen to neon, one determinant with the set cc-pV5Z, as a share of the measured ones. The numbers in eV are what is missing. The measured energy of an atom is the sum of all its ionization energies [@kramida2024].
:::

For hydrogen there is only one electron and nothing is missing. For helium it is 98.6 percent, and from lithium on more than 99.3 percent. That sounds like the end of the story. But read the numbers in eV. What is missing grows from 1.1 eV for helium to 13.8 eV for neon, and a chemical bond has 1 to 10 eV. A share of 99.6 percent of a large number can still be a bad answer to a question of a chemist.

Not all that is missing is the fault of the average cloud. Near a strong nucleus an electron is so fast that relativity changes its energy, and our calculation leaves this out. A second calculation with relativity in it goes 3.7 eV lower for neon, and less than 0.1 eV lower for helium and for beryllium. So for neon the average cloud has about 10 eV of the 13.8.

The shells come out by themselves. Nobody tells the program that argon has three of them. The push and the pull and the rule of the equal spins are enough, and the radial distribution gets three hills (@fig:scf-shells).

::: figure fig:scf-shells {fig=q1-13-shells-come-out width=1}
The radial distribution of all 18 electrons of argon, from one determinant with the set cc-pVQZ. The three hills are at 0.06, 0.29 and 1.24 bohr. The area up to the first valley is 2.1 electrons, to the second 10.3 electrons, and to the end 18.
:::

## Molecules {#sec:scf-molecules}

What a chemist wants from a molecule is its form. The method gives it well. Move the nuclei until the energy is lowest, and compare.

| Molecule | One determinant, cc-pVTZ | Measured | Difference |
| --- | --- | --- | --- |
| $\ce{H2}$ | 73.4 pm | 74.1 pm | −0.7 pm |
| $\ce{HF}$ | 89.8 pm | 91.7 pm | −1.9 pm |
| $\ce{N2}$ | 106.7 pm | 109.8 pm | −3.1 pm |
| $\ce{CO}$ | 110.4 pm | 112.8 pm | −2.4 pm |
| $\ce{F2}$ | 132.9 pm | 141.2 pm | −8.3 pm |
| $\ce{H2O}$ | 94.1 pm, 106.0° | 95.8 pm, 104.5° | −1.7 pm |

The measured lengths are from the WebBook [@huberherzberg2026] and, for water, from another table of NIST [@nistgeometry2022]. Look at the last column. All computed bonds are too *short*. This is no accident. The average cloud does not notice when both electrons of a bond are at the same atom, and the orbital that would keep them apart, the antibonding one, is not used at all. A little of it would make the bond weaker and longer. You will put it in with your own hands in Chapter 14.

Bond energies are worse. For $\ce{H2}$ the best single determinant gives 3.6 eV and the measurement 4.7 eV. In the two atoms no pair of electrons has to be kept apart. In the molecule there is one, and here the method is blind. So the molecule loses more than its parts, and the difference stays in the answer. A quarter of the bond is gone. For $\ce{F2}$ it is all of it: one determinant puts the molecule above two separate atoms, and yet there is a gas with this formula. And if you pull the two atoms far apart, the single determinant goes to a wrong place altogether, as Chapter 11 has shown.

This tells you when to trust the method. A question that compares two states with the *same* pairs of electrons can get a good answer: a length, an angle, the form of a cloud, which of two shapes lies lower. A question that breaks a pair gets a bad one.

## The program, line by line {#sec:scf-program}

Here is all of @sec:scf-five-rounds as a program. The language is Python, and you do not need to know it. Lay your own page beside it, and look for each formula (@fig:scf-program-and-card).

```text
from math import sqrt

S = 0.4508                                   # the card of HeH+
H11, H12, H22 = -2.6527, -1.3472, -1.7318
J1, J2, J = 1.3072, 0.7746, 0.6057           # (11|11), (22|22), (11|22)
K, A, B = 0.1773, 0.4373, 0.3118             # (12|12), (11|12), (22|12)
nuclei = 2/1.4632

P11 = P12 = P22 = 0                          # no push at the start
for number in range(1, 9):
    F11 = H11 + P11*J1/2 + P12*A + P22*(J - K/2)
    F22 = H22 + P22*J2/2 + P12*B + P11*(J - K/2)
    F12 = H12 + P11*A/2 + P22*B/2 + P12*(3*K - J)/2
    E = (P11*(H11 + F11) + 2*P12*(H12 + F12) + P22*(H22 + F22))/2
    a, b, c = 1 - S*S, F11 + F22 - 2*S*F12, F11*F22 - F12*F12
    level = (b - sqrt(b*b - 4*a*c))/(2*a)
    k = -(F12 - level*S)/(F11 - level)
    c2 = 1/sqrt(k*k + 2*k*S + 1)
    c1 = k*c2
    P11, P12, P22 = 2*c1*c1, 2*c1*c2, 2*c2*c2
    print(number, round(E, 4), round(E + nuclei, 4), round(level, 4), round(k, 3))
```

::: figure fig:scf-program-and-card {fig=q1-13-program-and-card width=1}
The parts of the program and the lines of your page. The program has no part that you have not done yourself.
:::

The first block is the card. Then all $P$ are set to zero: this is the wrong guess. The word `for` begins the circle, and all lines that stand to the right under it are done again and again. The three lines with `F` are @eq:scf-f11 to @eq:scf-f12, and the line with `E` is @eq:scf-energy-from-p. The next lines solve the square equation and make the ratio. The last line but one is the new density, and the next round starts with it. The program does eight rounds and does not ask whether three would be enough. A better one would compare and stop.

If you run it, it prints the rounds of @ex:scf-heh-round-by-round. We did, and its last line is

```text
8 -4.2274 -2.8605 -1.5974 2.381
```

A program for real molecules has the same circle. What it adds is work. It computes the integrals itself, and it has many more functions. With $N$ functions the number of different pushes grows like $N^4/8$. For water with a good set of 58 functions this is 1.5 million numbers, and with 1000 functions it is $1.3 \cdot 10^{11}$. Large programs therefore throw away the integrals that are nearly zero, and compute others again when they need them.

## What it never gives {#sec:scf-never}

Take more and more functions. The energy goes down, because a set to which you *add* functions can do all that it did before, and in practice a larger set of another kind does better too. It goes down more and more slowly, and then it stops, and it stops *above* the true energy (@fig:scf-never-gives).

::: figure fig:scf-never-gives {fig=q1-13-what-it-never-gives width=1}
Hydrogen at 1.4 bohr with sets of growing size. Blue: one determinant. Purple: all arrangements of the two electrons in the same functions. Dashed: the exact energy, −1.1745 $E_\mathrm{h}$. The blue points come to rest 0.041 $E_\mathrm{h}$ too high.
:::

The place where the blue points come to rest is the *limit* of the method. The rest that stays is 0.041 $E_\mathrm{h}$ for hydrogen, or 1.1 eV. No set of functions removes it, because it is not a fault of the functions. It comes from the first decision, the average cloud. The purple points use the same functions and drop this decision, and they go on down to the exact value.

So you have two errors with two cures, and it pays to keep them apart. If the functions are too few, take more. If the average cloud is the trouble, more functions are money thrown away. The second error is the *correlation* that Chapter 8 weighed for helium. Chapter 14 weighs it for molecules and shows what it looks like.

For our ion the same is true. The card gives −2.8607 $E_\mathrm{h}$. With a large set, one determinant gives −2.9329, and all arrangements in this set give −2.9775. Of the miss of 0.117 $E_\mathrm{h}$, the functions have 0.072 and the average cloud has 0.045.

::: check chk:scf-limit
1. You need the energy of $\ce{HeH+}$ to 0.01 $E_\mathrm{h}$. @fig:scf-check-limit has what two ways give. What would you buy, more functions or a better method?
2. A program gives a bond length of 106.0 pm for a molecule, from one determinant and a large set. Do you expect the measured bond to be longer or shorter?
3. One determinant gives 99.6 percent of the energy of neon. Why is this no proof that it gives good bond energies?
4. Which line of the program would you change to put half of the old density into the next round?
:::

::: figure fig:scf-check-limit {fig=q1-13-check-limit width=1}
For question 1 of @chk:scf-limit. The energy of $\ce{HeH+}$ at 1.4632 bohr with four sets of functions, in two ways.
:::
