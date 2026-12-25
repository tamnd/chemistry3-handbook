---
title: Problems
---

Use $f = 4.32 \times 10^{-9} \int\varepsilon\,\mathrm{d}\tilde\nu$ and $f = 4.70 \times 10^{-7}\,\tilde\nu\mu^2$, with cm⁻¹ and debye. A bell has the area $1.0645 \times$ height $\times$ width at half height.

## First steps

::: exercise exr:cfl-three-spectra {level=1 kind=context}
Three solutions have one band each. A takes light from 400 to 480 nm, B from 500 to 570 nm, and C from 300 to 370 nm.

- *(a)* Which colours do they have?
- *(b)* You pour A and B together, and they do not react. Which light is left, and which colour do you expect?
:::

::: exercise exr:cfl-who-is-coloured {level=1 kind=context}
Which of these eight substances can have a colour of its own? Give a reason for each in a few words: water; cooking oil without its dyes; a chain with 3 double bonds in a row; a chain with 13 double bonds in a row; salt; a chain with 13 double bonds that all have three single bonds between them; permanganate; propanone.
:::

::: exercise exr:cfl-shadow-of-green {level=1 kind=computation}
Chlorophyll a has $\varepsilon = 111{,}700$ L/(mol cm) at 428 nm.

- *(a)* How large is the shadow of one molecule, in nm²?
- *(b)* Cobalt(II) with water has 4.8 at 510 nm. How large is its shadow, and how many times smaller is it?
:::

::: exercise exr:cfl-share-that-passes {level=1 kind=computation}
A glass has the absorbance 0.40 for a certain light.

- *(a)* Which part of the light passes?
- *(b)* Which part passes through three such glasses, one behind the other?
- *(c)* Somebody says: "One glass takes 60 percent, so two glasses take 120 percent." What does he do wrong?
:::

## Two ideas

::: exercise exr:cfl-triangle {level=2 kind=computation}
A band looks like a triangle. It begins at 18,000 cm⁻¹, has its top of 30,000 L/(mol cm) at 20,000 cm⁻¹, and ends at 23,000 cm⁻¹.

- *(a)* Find the strength $f$ of the band.
- *(b)* Compare with the fast rule, which divides the height by 70,000. Is the rule good here?
- *(c)* Find the wavelength of the top. Which colour does the solution have?
:::

::: exercise exr:cfl-dipole-of-a-dye {level=2 kind=computation}
A dye has a band at 18,000 cm⁻¹ with $f = 0.90$.

- *(a)* Find the transition dipole in debye.
- *(b)* Give it as a length for one charge.
- *(c)* A second dye has the same dipole and its band at 25,000 cm⁻¹. Which of the two has the larger $f$? Say in one sentence why.
:::

::: exercise exr:cfl-two-dyes-one-glass {level=2 kind=data}
@fig:cfl-mixture shows a glass with two dyes, the carrot dye and chlorophyll a. The table has the part that passes, for a glass with only one of them.

| Light | only carrot dye | only chlorophyll a |
| --- | ---: | ---: |
| 450 nm | 0.10 | 0.94 |
| 550 nm | 0.98 | 0.94 |
| 660 nm | 0.99 | 0.17 |

- *(a)* Which part passes when both are in one glass, each in the same amount as before?
- *(b)* Which colour do you expect? Which of the two dyes makes it a green?
- *(c)* The amount of chlorophyll is doubled. What does this do to each of the three lights?
:::

::: figure fig:cfl-mixture {fig=p5-09-colour-of-a-mixture width=1 interactive=colour-of-a-mixture}
Two dyes in one glass. The parts that pass multiply at each wavelength. Computed from the measured spectra. On the screen you choose the two amounts and see the colour.
:::

::: exercise exr:cfl-second-leaf {level=2 kind=context}
A lamp sends the same number of photons at 450 nm and at 550 nm. One layer of the model leaf passes 0.13 of the first and 0.89 of the second.

- *(a)* Which part of all these photons does one layer take? Which part do two layers take?
- *(b)* Why are two layers not twice as dark?
- *(c)* For which kind of light would two layers take nearly twice as much as one?
:::

::: exercise exr:cfl-two-solvents {level=2 kind=data}
A substance has a weak band with $\varepsilon = 20$. In hexane it is at 330 nm and in water at 310 nm. It also has a strong band at 240 nm in hexane and at 246 nm in water.

- *(a)* Compute both shifts in cm⁻¹ and in kJ/mol. One cm⁻¹ is 0.01196 kJ/mol.
- *(b)* Which jump belongs to each band? Give two reasons.
- *(c)* Does the substance have a colour in one of the two solvents?
:::

::: exercise exr:cfl-colour-a-drop {level=2 kind=estimation}
How many molecules of a strong dye does a drop of water need, so that you can just see its colour on white paper? Choose the size of the drop, how thick it is, and which absorbance the eye still notices. Say for each choice how sure you are.
:::

::: exercise exr:cfl-there-and-back {level=2 kind=context}
A friend gives you two riddles.

- *(a)* "My molecule has a ring with a group $\ce{C=O}$, no metal, and no other double bond. What does its spectrum look like above 200 nm, and which colour does it have?"
- *(b)* "My substance has one band at 420 nm with $\varepsilon = 60{,}000$ and no metal. What can you say about its structure, and what can you not say?"
:::

::: exercise exr:cfl-lycopene-in-a-box {level=2 kind=computation}
Lycopene, the red dye of the tomato, also has 11 double bonds in a row [@wikipedialycopene2026].

- *(a)* What does the free box of @ex:cfl-box-for-a-carrot say about its first band? What does @eq:cfl-gap-that-stays say, with $E_\infty = 1.91$ eV and $b = 8.60$ eV?
- *(b)* In the box the dipole of the jump from level $n$ to level $n + 1$ is, for one electron, $\frac{8L}{\pi^2}\,\frac{n(n+1)}{(2n+1)^2}$ times its charge. Two electrons sit in the level, and this makes the dipole of the jump $\sqrt2$ times as large. Find it for $n = 11$, as a length for one charge.
- *(c)* Compare with the 320 pm of the carrot dye from the lab. What does the comparison say about the box?
- *(d)* Lycopene and beta-carotene have the same number of double bonds, and lycopene is redder. In beta-carotene the two outer double bonds lie in rings, which are turned out of the plane of the chain. Explain the direction of the difference.
:::

## An evening with a problem

::: exercise exr:cfl-all-lines-of-one-electron {level=3 kind=derivation}
All strengths of one electron add up to 1. Test it with a flat box of the length $L$. For an electron that moves along a line and for light that swings along this line, the strength of the jump from level $m$ to level $n$ is
$$ f_{mn} = \frac{8\pi^2 m_\mathrm{e}}{h^2}\,(E_n - E_m)\,x_{mn}^2. $$
For levels of which one is even and the other odd,
$$ x_{mn} = -\frac{8L}{\pi^2}\,\frac{mn}{(m^2 - n^2)^2}, $$
and otherwise it is zero.

- *(a)* Show that $f_{1n} = \frac{64}{\pi^2}\,\frac{n^2}{(n^2 - 1)^3}$ for $n = 2, 4, 6 \ldots$
- *(b)* Compute the first three strengths and their sum.
- *(c)* The electron begins in level 2. Compute the strengths of the jumps to 1, 3 and 5. What does the sign of the first one mean? What is the sum?
- *(d)* A dye has 22 electrons in one long row, and its molecules point in all directions. How large can the sum of all $f$ be? Compare with the 2.5 of the carrot dye.
:::

::: exercise exr:cfl-the-gap-a-chain-keeps {level=3 kind=data}
Use the table of the seven chains in @sec:cfl-the-row-grows.

- *(a)* Draw the photon energy against $1/q$. Lay a straight line through the points, and read its two numbers.
- *(b)* Now leave out the chains with 11, 12 and 15 double bonds, and foretell their bands from the other four. How far off are you, in nm?
- *(c)* Draw the energy against $1/(2q + 1)$ too. Is the line as good? What does it say for a chain without an end?
- *(d)* What do *(b)* and *(c)* say about the number $E_\infty$?
:::

::: exercise exr:cfl-width-and-height {level=3 kind=derivation}
A dye has a band with $f = 1$ at 20,000 cm⁻¹, with the shape of a bell.

- *(a)* Find the height at the top for the widths 1000, 2000, 4000 and 8000 cm⁻¹.
- *(b)* A lamp sends only the wavenumber of the top. Which of the four dyes takes the most light, at the same small concentration?
- *(c)* A lamp sends all visible light in equal parts for each cm⁻¹. The glass is so thin that the absorbance is everywhere below 0.05. Show that all four dyes take the same number of photons.
- *(d)* Now the glass is thick: each dye would have the absorbance 3 at the top of the narrowest band. Which dye takes the most photons now? Explain it with the word "overlap" or without it.
:::

::: exercise exr:cfl-eye-cannot-tell {level=3 kind=computation}
The table has the weights of the three receivers of the standard eye at three wavelengths, from an open formula [@wyman2013]. The three answers of the eye are called X, Y and Z.

| | X | Y | Z |
| --- | ---: | ---: | ---: |
| 545 nm | 0.356 | 0.980 | 0.014 |
| 578 nm | 0.894 | 0.891 | 0.001 |
| 650 nm | 0.285 | 0.110 | 0.000 |

- *(a)* A yellow light has only 578 nm, with the strength 1. Mix a light of 545 nm of the strength $a$ with one of 650 nm of the strength $b$, so that X and Y are the same as for the yellow light. Find $a$ and $b$.
- *(b)* What about Z? Can the eye tell the two lights apart?
- *(c)* A sheet of paper takes all light between 560 and 600 nm and reflects the rest. How does it look in the first light, and how in the second one? Which everyday warning follows for buying clothes?
:::
