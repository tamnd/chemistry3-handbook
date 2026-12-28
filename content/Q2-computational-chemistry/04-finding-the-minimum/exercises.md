---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute, and write the guess down. Use 1 bohr = 52.918 pm and 1 $E_\mathrm{h}$ = 2625.5 kJ/mol. All of this is work on paper.

## First steps

::: exercise exr:min-one-step {level=1 kind=computation}
You stand at (0.500, 0.500) on the test surface. The height is −35.63, and the slopes are $g_x = 164.2$ and $g_y = 138.9$.

- *(a)* In which direction does the step go: to the right or to the left, up or down on the map?
- *(b)* Where do you stand after one step with the factor 0.0002?
- *(c)* By how much should the height fall? The program gives −44.28 for the new place.
- *(d)* In which direction must you go from the start so that the height does not change at first?
:::

::: exercise exr:min-count-directions {level=1 kind=derivation}
A shape of $N$ atoms has $3N - 6$ free numbers, and one on a straight line has $3N - 5$.

- *(a)* Say in one sentence each where the 3, the $N$ and the 6 come from.
- *(b)* Count the free numbers of $\ce{H2O}$, $\ce{CO2}$, $\ce{CH4}$, ethanol $\ce{C2H5OH}$ and alanine $\ce{C3H7NO2}$.
- *(c)* A molecule of two atoms: which of the two formulas holds, and what is its one free number?
- *(d)* Two water molecules lean on each other. How many free numbers has the pair? How many of them did the two molecules bring with them, and what do the others describe?
:::

::: exercise exr:min-which-walk {level=1 kind=data}
@fig:min-problem-walks shows three walks from the same start on the test surface. One takes the slope times a fixed factor, one looks along the line, and one learns the curvature.

- *(a)* Which walk is which? Give one reason for each.
- *(b)* Which of the three walks knows most about the valley when it arrives?
- *(c)* A fourth person says, "I take the step of Newton with the true curvatures at each place." From this start the true table has one curvature below zero. What can happen?
:::

::: figure fig:min-problem-walks {fig=q2-04-problem-which-walk width=1}
For @exr:min-which-walk. Three walks from (−1.00, 0.80) to the left valley.
:::

::: exercise exr:min-price-by-differences {level=1 kind=estimation}
Alanine has 13 atoms. Say one energy takes 40 seconds and all slopes together another 40 seconds.

- *(a)* How many energies do you need for all slopes by differences, with one point on each side?
- *(b)* How long does one step of the walk take with differences, and how long with the slopes of the program?
- *(c)* The walk has 25 steps. Compare both ways.
- *(d)* You also need the table of all curvatures at the end. Make it from differences of *slopes*. How long does it take, compared with the walk?
:::

## Two ideas, or a graph

::: exercise exr:min-best-factor {level=2 kind=derivation}
A bowl has two main curvatures, a small one $b_1$ and a large one $b_2$. You walk with a fixed factor $t$.

- *(a)* Start from @eq:min-one-factor and show that the walk settles only if $t < 2/b_2$.
- *(b)* Each step multiplies the two distances by $1 - tb_1$ and $1 - tb_2$. The best factor makes the two equally good, one with a plus and the other with a minus. Show that it is $t = 2/(b_1 + b_2)$.
- *(c)* Show that each step then multiplies the distance by $(b_2 - b_1)/(b_2 + b_1)$.
- *(d)* Compute this number for the left valley (410 and 4068), and for a molecule in which a stretch is 300 times stiffer than a twist. How many steps does each need to make the distance 1000 times smaller?
:::

::: exercise exr:min-bottom-between {level=2 kind=computation}
One $\ce{O-H}$ bond of water is pulled. The program gives the slopes −0.00773 $E_\mathrm{h}$/bohr at 94 pm and +0.01523 $E_\mathrm{h}$/bohr at 96 pm.

- *(a)* Compute the curvature in $E_\mathrm{h}$/bohr².
- *(b)* Where is the lowest place? The curve itself has it at 94.64 pm.
- *(c)* In @ex:min-two-slopes the same was done with 90 and 100 pm and gave 95.5 pm. Why is the new value better?
- *(d)* The slopes at 100 and 110 pm are 0.0527 and 0.1100. Do it again with these two. What goes wrong, and what does it say about a walk that starts far away?
:::

::: exercise exr:min-flat-ammonia {level=2 kind=data}
A walk of ammonia began with all four atoms in one plane. It settled after four calculations. The list at the end is −972, 1668, 1668, 3801, 4036 and 4036 cm⁻¹, by HF/cc-pVDZ. (The gas burns skin and eyes and is toxic to breathe [@pubchemammonia2026]. Here it is a shape on paper.)

- *(a)* Is the count right? Is the end a minimum?
- *(b)* Two numbers stand twice. What does this tell you about the shape?
- *(c)* What do the atoms do in the motion with the minus? Think of an umbrella.
- *(d)* What do you do next, and how many minima will you find?
- *(e)* Straight water had two numbers with a minus, and flat ammonia has one. Which of the two ends is a pass between two valleys?
:::

::: exercise exr:min-walk-in-feet {level=2 kind=derivation views=true}
A friend measures lengths in feet, and you measure in bohr. You both start at the same place of the same land. For her, all numbers for lengths are smaller by a factor $q$, so $x' = x/q$.

- *(a)* In a picture: draw the same valley on her paper and on yours. How does the *number* of the slope change?
- *(b)* In numbers: you take $s = -tg$ with $t = 0.5$ in your units, and she takes 0.5 in hers. Show that her step, brought back to bohr, is $q^2$ times as long as yours.
- *(c)* Show that the step $s = -g/b$ is the same for both of you.
- *(d)* What follows for a molecule in which some coordinates are lengths and others are angles? Which kind of walk can stand such a mixture?
:::

::: exercise exr:min-does-not-settle {level=2 kind=data}
@fig:min-problem-output shows the end of an output of 60 calculations. The numbers are invented, for a molecule with a long chain, but the pattern is a common one.

- *(a)* Which of the five marks are fulfilled, and which are not?
- *(b)* Describe what the walk does. Compare it with the picture of @fig:min-to-and-fro.
- *(c)* The energy changes by 0.02 kJ/mol from one calculation to the next, up and down. Give two possible reasons.
- *(d)* Your friend says, "It is good enough. I take the last structure." When is she right, and which test would she have to do?
- *(e)* Name two things that you would try before you give up.
:::

::: figure fig:min-problem-output {fig=q2-04-problem-an-optimizer-that-fails width=1}
For @exr:min-does-not-settle. The last eight of 60 calculations. The numbers are invented.
:::

::: exercise exr:min-names-of-a-ring {level=2 kind=context}
Cyclohexane, $\ce{C6H12}$, is a ring of six carbon atoms, each with two hydrogen atoms. (It is a liquid that catches fire easily [@wikipediacyclohexane2026]. Here it is a list of names.)

- *(a)* Count all bonds, all angles and all twists, as in @ex:min-count-names. Every $\ce{C-C}$ bond has three neighbours at each end.
- *(b)* How many free numbers has the shape?
- *(c)* A chain of six carbon atoms can be turned round one $\ce{C-C}$ bond, and nothing else has to change. Why is this not so in a ring?
- *(d)* A program takes a step that changes only one twist of the ring by 20° and leaves all the other names as they are. What must it do before it can go on?
:::

## Three stars

::: exercise exr:min-newton-on-a-ridge {level=3 kind=derivation}
Near a pass the land has the form $E = -\tfrac12 a x^2 + \tfrac12 b y^2$ with $a$ and $b$ above zero. You stand at $(x, y)$.

- *(a)* Compute the step of Newton. Where does it end, whatever the start?
- *(b)* Repair 1: take the size of each curvature without its sign, so $|b_i|$ in place of $b_i$. What is the new step? Does it go downhill in both directions?
- *(c)* Repair 2: add the same number $\lambda$ to all curvatures. How large must $\lambda$ be at least so that the step goes downhill?
- *(d)* What happens to the step of repair 2 when $\lambda$ becomes a thousand times larger than $a$ and $b$? Which old friend is it then?
- *(e)* You stand at $x = 0$ exactly. Does any of the two repairs help you?
:::

::: exercise exr:min-mean-error {level=3 kind=data}
**Guess the error first.** Take the column of Hartree-Fock in the table of @sec:min-of-a-method. Say you did not know the bond of $\ce{O2}$. Write down your guess for its error.

- *(a)* Take the mean error of the other seven bonds and foretell the computed length of $\ce{O2}$. How far off are you?
- *(b)* Do the same for $\ce{H2}$: leave it out, take the mean of the others, foretell. Is the miss smaller?
- *(c)* Sort the eight bonds into two groups in which the errors are more alike. Which property of a bond makes the groups?
- *(d)* Somebody corrects all computed lengths by the mean error of a table and writes "accurate to 0.1 pm". Write a better sentence, with a number from your work in (a) and (b).
- *(e)* Do it once more with the column of B3LYP. Is a mean error more useful there?
:::

::: exercise exr:min-ridge-start {level=3 kind=context views=true}
A land has two valleys of the same form, one the mirror image of the other. You start exactly on the line in the middle.

- *(a)* In a picture: draw the arrows of the force along this line. Which way can they point?
- *(b)* In a rule: say why no walk that uses only heights and slopes can leave the line, whatever its rule for the step, if it treats left and right in the same way.
- *(c)* On a real computer the walk sometimes does leave the line after many steps. Where does the push come from? Does it always go to the same side?
- *(d)* Someone runs the walk ten times and always gets the left valley. He writes, "The left form is preferred." What do you answer?
:::

::: exercise exr:min-floppy-stop {level=3 kind=estimation}
A twist has the form $E = \tfrac12 B\,(1 - \cos 3\varphi)$ with the barrier $B$ = 12 kJ/mol. The atoms that turn sit 100 pm from the axis.

- *(a)* Compute the curvature at the bottom, first in kJ/mol for each radian squared, then in $E_\mathrm{h}$/bohr². The arc is the angle times 100 pm.
- *(b)* A walk stops with a slope of 0.00045 $E_\mathrm{h}$/bohr along this arc. How many degrees may the twist be away from the bottom, and how much energy is left?
- *(c)* Do the same for a softer twist with $B$ = 0.5 kJ/mol. Is the parabola still good there?
- *(d)* You want the twist right to 1° in the second case. Which mark do you set for the slope?
:::

::: exercise exr:min-methods-paragraph {level=3 kind=context}
**Read the methods paragraph.** It is invented.

"The structure of the molecule was optimized at the B3LYP-D4/def2-TZVP level, starting from the drawing. The optimization converged. Vibrational frequencies at the HF/6-31G* level confirmed the structure as a minimum. The relative energy of the second conformer was taken from its optimization with loose criteria."

- *(a)* Find four places at which you would ask the authors a question.
- *(b)* Which of them could change the *shape*, and which one only the proof of it?
- *(c)* Write the paragraph again as it should stand there. Invent the missing facts and mark them.
:::
