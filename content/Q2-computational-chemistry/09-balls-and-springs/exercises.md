---
title: Problems
---

Use $R = 8.314$ J/(mol K). The balls are argon with $m = 39.95$ g/mol, $\sigma_\mathrm{LJ} = 0.3486$ nm and $\varepsilon_\mathrm{LJ} = 0.981$ kJ/mol, and 1 nm³ has 21.25 of them. If a problem does not say it, a molecule has the springs of Section 2.

::: exercise exr:spr-rahmans-pairs {level=1 kind=computation}
The first run of this kind on a liquid had 864 balls [@rahman1964].

*(a)* How many pairs are there? How many times more than in our box of 108?

*(b)* A ball has about 46 others within 0.8 nm. How many pairs of the box are nearer than this, and what part of all pairs is it?

*(c)* How long is the side of such a box?

*(d)* A program looks at all pairs in each step. Another one keeps a list of the near ones. You make the box ten times as large. By how much does each of them slow down?
:::

::: exercise exr:spr-price-of-a-shape {level=1 kind=computation}
In some shape of propane one CC bond has 156.0 pm, the angle of the three carbon atoms is 117°, and one end is turned to $\varphi = 40°$. For the bond take the constants of ethane, for the twist $V_3 = 12.25$ kJ/mol, $V_1 = V_2 = 0$.

*(a)* What does each of the three terms cost?

*(b)* Which opening of the angle costs as much as a bond that is 5 pm too long?

*(c)* Compare the sum with $RT$ at 300 K. Would you be surprised to meet such a shape in a warm gas?
:::

::: exercise exr:spr-flat-ring {level=1 kind=computation}
Somebody draws cyclohexane as a flat hexagon.

*(a)* Which terms of @eq:spr-terms are high in this shape?

*(b)* What do the six angles of the ring cost? Take the constants of propane.

*(c)* Each of the six CC bonds is now in the shape of ethane at the top of its hill. What do the twists cost together, if each hill is 12.25 kJ/mol high?

*(d)* The real ring folds into a chair. Which of the two costs does it get rid of?
:::

::: exercise exr:spr-three-waves {level=1 kind=computation}
Take a tenth of a period as the longest step.

*(a)* Find the periods of a CH stretch at 3000 cm⁻¹, a C=O stretch at 1700 cm⁻¹ and a slow bend at 200 cm⁻¹.

*(b)* In the program you exchange each H for D. The CH stretch falls to about 2200 cm⁻¹. How much longer may the step be?

*(c)* How many steps of 1 fs has a run of one nanosecond? How long does it take if one step takes a millisecond?

*(d)* Many people hold the CH bonds stiff. What do they win, and what can such a run no longer tell?
:::

::: exercise exr:spr-all-alike {level=1 kind=computation}
At the start of a run all 108 balls have the same speed, 250 m/s, in directions by chance, and the box as a whole stands still.

*(a)* How large is the energy of the motion of the box?

*(b)* What is its temperature by @eq:spr-temperature?

*(c)* Your friend writes $N$ in place of $N - 1$. How wrong is she? And with a million balls?

*(d)* How do the speeds look after some picoseconds?
:::

::: exercise exr:spr-guess-three-errors {level=2 kind=estimation}
**Guess the error first.** MMFF94 has no electrons. How wrong is it, in kJ/mol, for the hill of ethane, for the gauche valley of butane, and for the hill of butane at 0°? Write down three guesses. Then read on.

*(a)* For ethane MMFF94 gives 13.45 kJ/mol, and the hill from measurements is 12.25 (@fig:trn-ethane-curve). For butane look at the table in @sec:spr-trust. Were your guesses too kind or too hard?

*(b)* At 298 K, which part of the molecules is gauche with 2.8 kJ/mol, and which with 3.3? There are two gauche shapes. Count only the energy.

*(c)* The speed of a turn has the factor $\mathrm{e}^{-E/(RT)}$, with $E$ for the height of the hill. By which factor is it wrong when the hill is 5.2 kJ/mol too high?

*(d)* So the same force field is good for one question and poor for another. Say for which.
:::

::: exercise exr:spr-push-from-the-curve {level=2 kind=derivation}
*(a)* Derive @eq:spr-push from @eq:spr-pair.

*(b)* At which distance is the pull strongest? Find it as a multiple of $\sigma_\mathrm{LJ}$, and then for argon.

*(c)* How strong is it there?

*(d)* What is the difference between the place of the strongest pull and the place of the lowest energy?
:::

::: exercise exr:spr-floor-of-the-valley {level=2 kind=derivation}
*(a)* Show that the lowest point of @eq:spr-pair lies at $2^{1/6}\sigma_\mathrm{LJ}$, and that the energy there is $-\varepsilon_\mathrm{LJ}$.

*(b)* Show that the second derivative at this point is $k = 72\,\varepsilon_\mathrm{LJ}/(2^{1/3}\sigma_\mathrm{LJ}^2)$. (So near the floor the energy is $\tfrac12k$ times the square of the way.)

*(c)* Two balls swing at this floor. The mass that counts is $m/2$. Find the period for argon.

*(d)* A tenth of this period is 130 fs, and the box broke at 80 fs. Why does the floor of the valley not tell the whole story?
:::

::: exercise exr:spr-weak-charges {level=2 kind=estimation}
Two atoms carry the charges +0.1 and −0.1. In the units of this chapter their energy is $138.9\,q_1q_2/r$ kJ/mol, with $r$ in nm.

*(a)* Guess first: at which distance is this as much as the depth of the valley of the argon pair? Then compute it.

*(b)* At which distance has it fallen to 0.1 kJ/mol?

*(c)* A box of water has a side of 3 nm. What does (b) say about a rule that forgets all pairs beyond 1 nm?

*(d)* Two *neutral* molecules with charges on their atoms feel each other much less than (b) suggests. Why?
:::

::: exercise exr:spr-a-run-that-heats {level=2 kind=data}
A colleague shows you @fig:spr-heats. Nobody touched the box, and it had the density and temperature of the quiet run.

*(a)* What should the line look like?

*(b)* Name three different faults that could make a line like this.

*(c)* Which single test tells you if the step is to blame?

*(d)* At the start half of an added energy goes into the motion and half into the places. By how many kelvin does the box warm up in the first picosecond?

*(e)* The colleague says: "I set the speeds back every half picosecond, so the temperature is fine." What do you say?
:::

::: figure fig:spr-heats {fig=q2-09-problem-a-run-that-heats width=1}
The total energy of a box of 108 balls over one picosecond, own run.
:::

::: exercise exr:spr-two-programs {level=2 kind=estimation views=true}
Program A has $k_r(r-r_0)^2$ for a bond, and program B has $\tfrac12k_r(r-r_0)^2$. You copy $k_r = 0.131$ kJ/(mol pm²) and $r_0 = 152.3$ pm of ethane from A into B.

*(a)* What does each program say for a bond that is 10 pm too long?

*(b)* Which $k_r$ belongs into B?

*(c)* *Formula, balls, spectrum.* Draw the two curves of energy. Draw the balls of A and of B at a moment when each bond has 5 kJ/mol. Then say how the wave of the CC stretch would be shifted in B.

*(d)* No program printed a warning. Which small test would have found the mistake?
:::

::: exercise exr:spr-is-the-twist-needed {level=2 kind=context}
A student writes: "When ethane or butane turns, the atoms at the ends come near and push each other. The far pairs have this push already. So the twist term is not needed, and I set it to zero."

*(a)* Use the table of @ex:spr-read-terms. Which height would the student find for the hill of butane at 120°?

*(b)* And for the hill at 0°? Why does this one suffer less?

*(c)* Could the student make the far pairs stronger instead? What else would change in a liquid of butane?

*(d)* The student is right about one thing. Which one?
:::

::: exercise exr:spr-read-the-methods {level=2 kind=context}
**Read the methods paragraph.** This one is invented, and no group has written it.

> "We simulated 500 molecules of a liquid with a common force field at 300 K. The time step was 4 fs and the run was 1 ns long. Forces beyond 1 nm were neglected. The density was 0.7813 g/cm³. Because of the long run this value is exact."

*(a)* Which facts would you need to repeat this work? Find at least five that are missing.

*(b)* What must be true of the bonds with hydrogen atoms, for the step to be possible?

*(c)* What do you ask about the sentence on 1 nm?

*(d)* Correct the last two sentences.
:::

::: exercise exr:spr-error-of-a-long-run {level=3 kind=derivation}
Use the units of @der:spr-second-order: the step is $h$, and a swing takes $2\pi$.

*(a)* With the simple rule each step multiplies the energy by $1 + h^2$. Show that after the time $t$ the energy is larger by the factor $\mathrm{e}^{ht}$, if $h$ is small.

*(b)* So the error of *one step* goes with $h^2$. With which power does the error of a run of fixed length go? Look for it in @fig:spr-square.

*(c)* You allow an error of 1 % after ten swings. How many steps for each swing does the simple rule need?

*(d)* How many does the better rule need for the same 1 %?

*(e)* What happens to both numbers if you want a thousand swings?
:::

::: exercise exr:spr-seven-points {level=3 kind=data}
MMFF94 gives these energies for butane above the anti shape, own calculation:

| $\varphi$ | 0° | 30° | 60° | 90° | 120° | 150° | 180° |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| kJ/mol | 21.80 | 12.80 | 3.52 | 8.22 | 16.56 | 8.22 | 0 |

*(a)* Find $V_1$, $V_2$ and $V_3$ from the points at 0°, 60° and 120°, as in @ex:spr-butane-by-terms.

*(b)* What do your heights give at 30°, 90° and 150°?

*(c)* A computer fits all seven points and finds 5.73, −1.89 and 16.13. Compare its errors with yours: the largest one, and the root of the mean square.

*(d)* MMFF94 has its own heights for this twist, and they are not these. Why?
:::

::: exercise exr:spr-how-many-at-the-wall {level=3 kind=estimation}
A ball counts as "at a wall" if it is within 0.37 nm of one.

*(a)* How many balls does a box without copies need, so that only 1 % of them are at a wall?

*(b)* Look at a round drop in place of a box. Which part of the atoms is at the surface of a drop of 10 nm across, and of one that is 1 µm across?

*(c)* So for a real drop of 10 nm copies would be wrong. Why?

*(d)* What can a box with copies and a side of 1.7 nm not show, although no ball feels a wall? Name two things.
:::

::: exercise exr:spr-time-runs-back {level=3 kind=derivation views=true}
Stop a run, turn all speeds round, and go on.

*(a)* Take one ball and one step of @eq:spr-verlet. Show that a step after the turn brings the ball back to its old place exactly, with the old speed turned round.

*(b)* Does the simple rule do this too?

*(c)* We did it with the box of 108 balls. After 0.5, 3, 5 and 10 ps we turned the speeds round and went back for the same time. The balls missed their start by $1.0\times10^{-15}$, $5.8\times10^{-14}$, $1.5\times10^{-12}$ and $3.4\times10^{-9}$ nm. Where does the miss come from, if (a) is exact? After which time would it be 0.1 nm?

*(d)* *Glass, balls, rule.* You see a film of a drop of ink that spreads in water, played backwards. You know at once that it is wrong. Would you know it for a film of the 108 balls? And for the rule? Give one sentence for each.
:::
