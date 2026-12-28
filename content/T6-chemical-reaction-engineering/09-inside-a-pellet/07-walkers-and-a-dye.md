---
title: Walkers, and a dye
---

**Not yet tested by a person.** The answers of both labs were computed. If you do one of them, tell us how far you were from the numbers.

In the first lab you are the chance that pushes a molecule through a pore. In the second one you work with the numbers of a study.

::: lab lab:pel-walkers-in-a-pore (Who sees the end of the pore?) {kind=activity materials="paper 1 piece, dice 1 piece" kit=kitchen}

**The question.** A pore has one cell or four cells. How many of 30 walkers react in it? I expect ______ and ______.

::: safety
- *No child under six years and no animal* is in the room, because a die can be swallowed or block the breath. It does not go into a mouth.
- *Use a whole die* that is 12 mm wide or more, with no loose part, no magnet and no battery in it. Count it before and after, and put it away.
- *Call the emergency number at once* when somebody chokes or cannot breathe. Write it here before you start: ______
:::

**The pore.** Draw four cells in a row. The left end is open and the right end is a wall.

**The rules.** Each walker starts in the first cell. Throw for it until its story ends.

- 1: it reacts. Make a stroke under this cell, and take the next walker.
- 2 or 3: it goes one cell back. From the first cell it goes out, and you take the next walker.
- 4 or 5: it goes one cell deeper. In the last cell the wall holds it, and it stays.
- 6: it stays.

**Short pore.** Play 30 walkers in a pore of *one* cell. Then 4 and 5 mean that it stays.

**Long pore.** Play 30 walkers in the pore of four cells.

**Count.** How many reacted in each pore? How many strokes stand under each cell?
:::

::: figure fig:pel-lab-walkers {fig=t6-09-lab-walkers width=1}
The pore of four cells with its rules. The strokes under the cells are an example.
:::

No die in the house? Take these throws, made by a program. Read them line by line, first for the short pore and then for the long one.

36232 54552 51443 53642 56515 42146 63243 36256

65334 32116 64564 51112 42615 33651 63155 52116

13421 65663 66341 42213 33562 43214 13525 55224

21631 26653 66163 22413

## What you should find {#sec:pel-walkers-find}

Cover this part until you have your strokes.

*With the printed throws* 9 walkers react in the short pore and 14 in the long one. The strokes in the long one are 8, 5, 1 and 0. You use 140 of the throws.

*With your own die* you get other numbers. Here is what comes out as a mean for 30 walkers.

<!-- chb:allow H003 one table: the mean numbers for pores of several lengths -->
| cells in the pore | 1 | 2 | 3 | 4 | 8 |
| :-- | --: | --: | --: | --: | --: |
| react, of 30 | 10.0 | 13.6 | 14.7 | 14.9 | 15.0 |

With 30 walkers in the long pore, about seven of ten groups land not more than 3 strokes from the mean, and three of ten land further away. If you have a class, add all sheets, and the chance gets quieter.

*Four times the pore, and half more work.* The second cell adds 3.6 walkers, the third 1.1, the fourth 0.2. All four cells after that add a tenth of a walker. In the long pore each cell catches about half as many as the one before it. This is the curve of @fig:pel-four-profiles, made by you.

*It did not work?* If more react in the short pore than in the long one, chance did it, and 30 walkers more will mend it. If nobody ever comes out, you let the walkers in the first cell stay on a 2 or 3.

::: lab lab:pel-beads-with-enzyme (From one table to a better bead) {kind=activity materials=none}

You need a calculator with $\tanh$, or a small program. The numbers are from the study with the enzyme and the red dye [@ahmedi2015], and the typed table is the data set of this chapter.

| what | value |
| :-------------------------------- | -----------------: |
| rate constant without hindrance | $\qty{0.0014}{s^{-1}}$ |
| share that works | 0.598 |
| modulus | 1.215 |
| $D_\mathrm{eff}$ | $\qty{2.7e-6}{cm^2/s}$ |
| width of one bead | about 3.2 mm |

**Guess first.** How wide may a bead be so that 95 percent of the enzyme works? I say ______ mm.

**The units.** Bring $D_\mathrm{eff}$ into $\mathrm{m^2/s}$.

**The reach.** Compute it from $D_\mathrm{eff}$ and $k$.

**The width.** Which width belongs to a modulus of 1.215? Compare it with the last line.

**The doubt.** The width is "about" 3.2 mm. Compute $D_\mathrm{eff}$ again for 3.1 and for 3.3 mm, with the same modulus.

**The better bead.** Find the modulus at which @eq:pel-sphere-share gives 0.95. Try values between 0.2 and 0.5. Turn it into a width.
:::

::: figure fig:pel-lab-beads-with-enzyme {fig=t6-09-lab-beads-with-enzyme width=1}
The curve of a sphere with the beads of the study, and with the better bead that you look for.
:::

## What the table says {#sec:pel-dye-find}

$D_\mathrm{eff}$ is $\qty{2.7e-10}{m^2/s}$, for there are 10,000 square centimetres in a square metre. The reach is 0.44 mm, and the width is $6\times1.215\times0.44 = \qty{3.2}{mm}$.

*The doubt is small, but it counts double.* With 3.1 mm you get 2.5 and with 3.3 mm you get 2.9 times $10^{-6}\ \mathrm{cm^2/s}$. Three percent in the width are six percent in $D_\mathrm{eff}$, because the width goes in as a square.

*The better bead* has the modulus 0.30 and is 0.79 mm wide.

*What would you ask the authors?* Here is our list. Are all beads equally wide? Did you measure a second width? With beads of 1.6 mm the formula promises $\varphi = 0.61$ and a share of 0.83. Is it so? A model that has only been fitted once has not yet been in danger.
