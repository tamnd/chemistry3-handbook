---
title: Take away travel and turn
---

$3\mathrm{A_1} + \mathrm{A_2} + 2\mathrm{B_1} + 3\mathrm{B_2}$: nine patterns of water stand in this line, and only three of them are vibrations. Which three? You cannot see it from the numbers. But you know the other six by name. Three carry the molecule along $x$, $y$ or $z$, and three turn it. Find their rows, cross them out, and what you have left is the answer.

## The rows of travel {#sec:wig-travel}

When the whole molecule goes one step along $x$, all atoms take the same small arrow. So the pattern "travel along $x$" behaves under each move as one arrow $x$ does. You need no computation, because the table has it at its right side: in $\mathrm{C_{2v}}$ the arrow $z$ is in the row $\mathrm{A_1}$, $x$ in $\mathrm{B_1}$ and $y$ in $\mathrm{B_2}$ (@fig:wig-tables). Travel has the characters of three arrows, and for water they are 3, −1, 1, 1.

## The rows of turning {#sec:wig-turning}

A turn about $z$ is no arrow. It is a sense of going round, so draw it as a bent arrow. How does it behave under a move? Take a wheel that spins on its axle and look at it in a mirror.

If the mirror lies flat below the wheel, so that the axle stands upright on it, the wheel in the mirror spins the same way. If the mirror stands upright beside the wheel and holds the axle, the wheel in the mirror spins the other way. For a straight arrow along the axle it is the other way round: the flat mirror turns it upside down, and the upright one leaves it as it is.

So for the turns you take the characters of the arrows and change the sign for each move that makes a left hand of a right hand:
$$ \chi_\mathrm{turn} = \chi_{xyz} \ \text{ for } E \text{ and turns}, \qquad \chi_\mathrm{turn} = -\chi_{xyz} \ \text{ for } \sigma,\ i \text{ and } S_n . $$ {#eq:wig-turn}
For water this is 3, −1, −1, −1, which is $\mathrm{A_2} + \mathrm{B_1} + \mathrm{B_2}$. Again the table has it ready: look for $R_x$, $R_y$ and $R_z$.

::: proposition prop:wig-take-away (Vibrations are what is left) {lean="none: a subtraction of characters, with der:wig-three-n-minus-six"}
$$ \Gamma_\mathrm{vib} = \Gamma_{3N} - \Gamma_\mathrm{travel} - \Gamma_\mathrm{turn} . $$ {#eq:wig-take-away}
Travel has the rows of $x$, $y$ and $z$, and turning has the rows of $R_x$, $R_y$ and $R_z$. For a straight molecule leave out the turn about its own line.
:::

::: figure fig:wig-take-away {fig=f7-08-take-away-table width=1}
Water, from nine to three. Each line of the table is taken from the one above.
:::

::: example ex:wig-water (Water shakes as 2A₁ + B₂)
*All movements* (@ex:wig-count-water): $3\mathrm{A_1} + \mathrm{A_2} + 2\mathrm{B_1} + 3\mathrm{B_2}$.

*Travel:* $\mathrm{A_1} + \mathrm{B_1} + \mathrm{B_2}$. There stay $2\mathrm{A_1} + \mathrm{A_2} + \mathrm{B_1} + 2\mathrm{B_2}$.

*Turning:* $\mathrm{A_2} + \mathrm{B_1} + \mathrm{B_2}$. There stay
$$ \Gamma_\mathrm{vib} = 2\mathrm{A_1} + \mathrm{B_2} . $$

*Check.* Three patterns, as $3N - 6$ says. No row went below zero. If you must take a row away that is not there, a character was wrong.

*What does it mean?* In two patterns of water nothing changes under any move of the molecule: the left side does at each moment what the right side does. The third one changes its sign under the half turn and under the mirror between the hydrogen atoms: what is a pull on the left is a push on the right. In the measured list both kinds are found, two lines marked $\mathrm{A_1}$, at 1595 and 3657 cm⁻¹, and one marked $\mathrm{B_2}$, at 3756 cm⁻¹ [@cccbdbfundamentals2022].
:::

::: figure fig:wig-patterns {fig=f7-08-patterns-of-water width=1 interactive=patterns-of-water}
The three patterns of water. The arrows of the hydrogen atoms are longer than the arrow of the oxygen atom, because hydrogen is so light. The true arrow of the oxygen atom is shorter still. It is drawn longer here so that you can see it.
:::

::: figure fig:wig-under-mirror {fig=f7-08-pattern-under-a-mirror width=1}
The pattern $\mathrm{B_2}$ and the mirror between the two hydrogen atoms. Each arrow comes back with the opposite sign. The pattern as a whole is multiplied by −1, and this is the character in the table.
:::

## A pair shares one place {#sec:wig-pairs}

Now ammonia, and the riddle from the beginning.

::: example ex:wig-ammonia (Ammonia: six vibrations at four places)
*All movements:* 4, 1 and 2 atoms stay, so $\chi_{3N} = 12,\ 0,\ 2$ and $\Gamma_{3N} = 3\mathrm{A_1} + \mathrm{A_2} + 4\mathrm{E}$ (@sec:wig-classes).

*Travel:* $z$ is in $\mathrm{A_1}$, and $x$ and $y$ stand together in $\mathrm{E}$. *Turning:* $R_z$ is in $\mathrm{A_2}$, and $R_x$ and $R_y$ stand together in $\mathrm{E}$.

*What is left:*
$$ \Gamma_\mathrm{vib} = (3 - 1)\,\mathrm{A_1} + (1 - 1)\,\mathrm{A_2} + (4 - 2)\,\mathrm{E} = 2\mathrm{A_1} + 2\mathrm{E} . $$

*Check:* $2 \times 1 + 2 \times 2 = 6 = 3 \times 4 - 6$.

*How many places?* Four: one for each $\mathrm{A_1}$ and one for each $\mathrm{E}$. The measured ones are 950 and 3337 cm⁻¹ for $\mathrm{A_1}$, and 1627 and 3444 cm⁻¹ for $\mathrm{E}$.
:::

Why do the two patterns of a row $\mathrm{E}$ lie at the same place? Look at one of them in @fig:wig-pair and turn the molecule by 120°. Nothing has happened to the springs, so the turned pattern is a vibration as well, and it has the same frequency. But it is not the pattern that you began with. It is a mixture of the two patterns of the pair. If the two had different frequencies, then a mixture of them would not keep its form: one part would run ahead of the other. The turned pattern does keep its form. So the two frequencies are equal.

::: figure fig:wig-pair {fig=f7-08-pair-that-mixes width=1 interactive=pair-that-mixes}
The two stretches of ammonia in the row $\mathrm{E}$, and what a turn by 120° makes of the first one: −0.50 of the first and 0.87 of the second.
:::

::: figure fig:wig-six-at-four {fig=f7-08-ammonia-six-at-four width=1}
All six patterns of ammonia, two by themselves and two pairs, over the ruler of the measured places.
:::

This is stronger than it looks. We did not know the springs, and we did not solve one equation. Still we know for certain that the two frequencies are not only close but *equal*, as long as the molecule has its threefold axis. Put another atom in the place of one hydrogen atom, and the axis is gone. Then nothing holds the pair together any longer, and it opens into two lines.

::: misconception mis:wig-pair-once (A pair of the row E is one vibration)
**The idea:** "$2\mathrm{A_1} + 2\mathrm{E}$ has four letters, so ammonia has four vibrations. But $3N - 6$ is six. So there is a mistake in the formula."

**What is true:** The letter $\mathrm{E}$ stands for *two* patterns and the letter $\mathrm{T}$ for three. The first number in the row of the table, under the move $E$, says how many. The instrument shows one place for the whole pair, because their frequencies are equal. So "how many vibrations?" and "how many places?" are two questions with two answers.

We know of no study that counted this slip. It is easy to make, because the letter comes from the row, and the row looks like one thing.

**A test for yourself.** After each count multiply each letter by the first number of its row and add up. If the sum is not $3N - 6$ or $3N - 5$, look again. @sec:wig-pairs shows both patterns of one letter.
:::

::: figure fig:wig-error-pair {fig=f7-08-error-pair-counted-once width=1}
The same count, once with each letter as one and once with the first number of its row.
:::

::: figure fig:wig-error-take-away {fig=f7-08-error-forgot-to-take-away width=1}
Another easy slip: the list of all nine movements is read as a list of vibrations. Six of the nine have no spring.
:::

## Both steps at once {#sec:wig-short-way}

If you count many molecules, you can take travel and turn away *before* you look for the rows. For a turn both have the same character, so two of the atoms that stay are used up. For a mirror kind of move the two have opposite signs, and nothing is lost:
$$ \chi_\mathrm{vib}(R) = \begin{cases} (n - 2)(2\cos\theta + 1) & \text{for } E \text{ and turns,} \\ n\,(2\cos\theta - 1) & \text{for } \sigma,\ i \text{ and } S_n . \end{cases} $$ {#eq:wig-short}
Here $n$ is the number of atoms that stay. This is for molecules that are not straight.

::: example ex:wig-sf6 (Sulfur hexafluoride in two lines)
*Who stays?* 7, 1, 1, 3, 3, 1, 1, 3, 1, 5 (@sec:wig-sf6). *With @eq:wig-short:*
$$ \chi_\mathrm{vib} = 15,\ 0,\ 1,\ 1,\ -1,\ -3,\ 0,\ 3,\ -1,\ 5 . $$
For the third class, $6C_2'$, this is $(1 - 2)\times(-1) = 1$.

*The rows.* Take the row $\mathrm{T_{2g}}$ with the characters 3, 0, 1, −1, −1, 3, 0, 1, −1, −1. The sum over the 48 moves is
$$ 45 + 0 + 6 - 6 + 3 - 9 + 0 + 18 + 6 - 15 = 48 , $$
so this row is there once. In the same way you find
$$ \Gamma_\mathrm{vib} = \mathrm{A_{1g}} + \mathrm{E_g} + \mathrm{T_{2g}} + 2\mathrm{T_{1u}} + \mathrm{T_{2u}} . $$

*Check:* $1 + 2 + 3 + 6 + 3 = 15 = 3 \times 7 - 6$. Fifteen vibrations at six places. The database has exactly six, from 347 to 948 cm⁻¹, and each with the row that you have found.
:::

::: figure fig:wig-give-the-row {fig=f7-08-check-give-the-row width=1}
For the check: three vibrations of formaldehyde. The molecule lies in the plane $yz$, and $x$ points at you. A dot in a ring is an arrow toward you, and a cross in a ring is one away from you.
:::

::: check chk:wig-take-away
1. Give each of the three patterns in @fig:wig-give-the-row its row. Use the table of $\mathrm{C_{2v}}$ in @fig:wig-tables.
2. Under the inversion, what does an arrow do, and what does a bent arrow do?
3. A molecule in $\mathrm{C_{3v}}$ has $\Gamma_\mathrm{vib} = 3\mathrm{A_1} + 3\mathrm{E}$. How many vibrations are this, at how many places, and how many atoms has the molecule?
4. Somebody finds $\Gamma_{3N}$ of a bent molecule with only one $\mathrm{A_2}$ in $\mathrm{C_{2v}}$ and takes it for a vibration. What is it?
:::
