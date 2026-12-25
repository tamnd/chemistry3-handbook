---
title: Problems
---

Use $k = 1.381\times10^{-23}$ J/K, $h = 6.626\times10^{-34}$ J s and $u = 1.661\times10^{-27}$ kg. $RT$ is 2.479 kJ/mol at 25 °C and 5.820 kJ/mol at 700 K.

## First steps

::: exercise exr:top-three-walkers {level=1 kind=computation}
**Count it first.** A line lies across a path. Four people are near it at the start of the clock. Ann is 3 m to the left of it and walks to the right with 1 m/s. Binh is 5 m to the left and walks to the right with 2 m/s. Chi is 3 m to the left and walks to the right with 0.5 m/s. Dung is 1 m to the left and walks to the *left*.

*(a)* Who has crossed the line after 4 seconds?

*(b)* For each of them, how near must one be at the start to cross within 4 seconds?

*(c)* Now 100 m of the path hold 40 people. Half of them go to the right, all with 1.5 m/s. How many cross to the right in one minute?

*(d)* Two paths have the same traffic. In one the people walk twice as fast. What else is different?
:::

::: exercise exr:top-kt-over-h-500 {level=1 kind=computation}
A molecule falls apart at 500 K. The top lies 100 kJ/mol higher than the valley. Both have the same number of open states.

*(a)* Compute $kT/h$ at 500 K.

*(b)* Find the rate constant.

*(c)* The top gets ten times as many open states. What happens to the rate constant?

*(d)* Go back to equal states, and heat to 600 K. By which factor does $kT/h$ grow, and by which factor the price?
:::

::: exercise exr:top-three-tops {level=1 kind=context views=true}
@fig:top-three-tops shows three molecules in the valley and at the top. X loses a piece, Y closes to a ring, and in Z one atom moves over to its neighbour.

*(a)* Order the three tops from loose to tight. Say for each one which motion is won or lost.

*(b)* The three factors $A$ are $10^{11}$, $10^{13}$ and $10^{16}$ in a second. Which one belongs to which? Compare with $kT/h$.

*(c)* *Change the view.* Draw for each one two ladders of levels, one for the valley and one for the top, as in @fig:top-two-ladders. Where are the steps close together?
:::

::: figure fig:top-three-tops {fig=p6-14-problem-three-tops width=1}
For @exr:top-three-tops. Above, the molecule in its valley. Below, the same molecule at the top. Invented molecules.
:::

::: exercise exr:top-helium-wall {level=1 kind=estimation}
Two equal vessels hold helium and nitrogen, both at 25 °C and 1 bar. Each has a hole that is far smaller than the way from one touch to the next. Outside there is nothing.

*(a)* Which gas gets out faster, and by which factor? Use only the masses, 4.00 u and 28.0 u.

*(b)* @ex:top-nitrogen-wall has the traffic of nitrogen. Estimate how many molecules of nitrogen go through a hole of 10 nm by 10 nm in a second.

*(c)* The vessel holds one litre. About how long does it take until a large part is gone?
:::

## Two ideas at once

::: exercise exr:top-water-into-nothing {level=2 kind=computation}
Over water at 25 °C the vapour in balance has 3170 Pa [@nistwatervapour2026]. In a balance as many molecules leave the water as arrive.

*(a)* How many molecules arrive on one square metre in a second? The mass is 18.0 u.

*(b)* All vapour is taken away at once, and each arriving molecule would have stayed. How many kilograms leave one square metre in a second?

*(c)* A dish in a quiet room loses 2 mm of water in one day, an invented number. How many times slower is this than (b)?

*(d)* Where do the other molecules go? Which fault of the count in @sec:top-over-and-back is this like?
:::

::: exercise exr:top-two-turns-lost {level=2 kind=computation}
A stiff top takes away two turns of the partners. Each turn has 10 open states in the valley. Each shake that takes its place has 1.6.

*(a)* By which factor is the reaction slower than with a loose top of the same height?

*(b)* A chemist finds another top. It is stiff too, but its hill is lower. By how many kJ/mol must it be lower to make up for (a), at 25 °C?

*(c)* Will it make up for (a) at 700 K as well?
:::

::: exercise exr:top-heavy-half {level=2 kind=computation}
A bond to hydrogen is broken at the top. The lowest shake of this bond costs 18.0 kJ/mol. With deuterium it is 13.2 kJ/mol. These are invented numbers of the usual size.

*(a)* How much faster can the light molecule react at 25 °C, if the whole difference is lost at the top?

*(b)* And if half of it is lost?

*(c)* Somebody measures a ratio of 1.0. What does it say about the top?

*(d)* Somebody else measures 30. What do you suspect, and how do you test it?
:::

::: exercise exr:top-power-of-t {level=2 kind=derivation}
Leave the price out and ask how the rest of @eq:top-rate goes with $T$. The state of flying of one partner goes with $T^{3/2}$ for each unit of volume, one turn with $T^{1/2}$, a stiff shake with $T^0$ and a soft one with $T^1$.

*(a)* Show that two balls give $T^{1/2}$.

*(b)* Two molecules in a line, such as two HI, meet in a stiff bent top. Show that this gives $T^{-1}$.

*(c)* Now all the shakes that replaced turns are soft. How many are there, and what is the power now?

*(d)* Between 556 and 781 K, by which factor does $T^1$ grow? Can the nine constants of 1899 tell (a) from (b)?
:::

::: exercise exr:top-forward-and-back {level=2 kind=derivation}
The reaction $\ce{A + B <=> C + D}$ goes over one top.

*(a)* Write @eq:top-rate for both directions. Say for each energy of the top from where it is counted.

*(b)* Divide the two, and get @eq:top-both-ways.

*(c)* Somebody computes both constants with a wrong $q^\ddagger$. Is his quotient wrong too?

*(d)* Paths that return make the count too large. Must they do so by the same factor in both directions? Use what you know about $K$.
:::

::: exercise exr:top-old-unit {level=2 kind=data}
**Is this a test?** A reader puts the numbers of 1899 into his computer without a change of unit. He finds a hill of 185.7 kJ/mol and $A = 2.36\times10^{11}$. This $A$ is in Bodenstein's own unit and counts the molecules of HI.

*(a)* Why does the hill come out right?

*(b)* Bring his $A$ into L/(mol s) for turns of the equation. Use the factor of @lab:top-bodenstein-counted.

*(c)* He puts his hill and his $A$ back into the formula and finds the constant of 700 K within 10 %. "So the theory of the top is confirmed." Is this a test?

*(d)* Name something that *would* be a test of the count.
:::

::: exercise exr:top-wrong-line {level=2 kind=estimation views=true}
Three people have the same map of a reaction. Each puts a line across the way at another place. They count 50, 20 and 35 million crossings to the right in a second, for the same gas.

*(a)* All three trust Newton. What do they know together about the true rate?

*(b)* May the true rate be 15 million? May it be 25?

*(c)* An experiment gives 28 million. Name three things that may be wrong.

*(d)* *Change the view.* Draw a hill and put in three lines that fit these three counts. How much lower than the best line do the other two lie, in $kT$, if only the energy matters?
:::

## An evening each

::: exercise exr:top-discs {level=3 kind=derivation}
Hard discs slide on a plane, as two coins on a table do. The pair touches when the centres are at the distance $d$. Find $k_\mathrm{r}$ from the count. Its unit is now m²/s.

*(a)* How many states of flying does the pair lose for each unit of area, compared with the two partners?

*(b)* The pair at the touch has one direction of turning. How many open states is this?

*(c)* Put it together and show $k_\mathrm{r} = 2\pi d\sqrt{kT/(2\pi\mu)}$.

*(d)* Read the result as a traffic. Over which line?

*(e)* Compute it for $\mu = 0.672$ u, $d = 0.2$ nm and 300 K.
:::

::: exercise exr:top-best-line {level=3 kind=derivation}
Near its top a hill has the energy $V(x) = V_0\,(1 - x^2/a^2)$. On the way over, the valley at its sides gets wider: the number of open states at the place $x$ is $q_0\,\mathrm{e}^{cx/a}$.

*(a)* For $c = 0$, where is the best line?

*(b)* Find the place of the least count for any $c$.

*(c)* By which factor is the least count smaller than the count at $x = 0$? Take $c = 2$ with $V_0 = 10\,kT$, and then with $V_0 = 1\,kT$.

*(d)* The gas is heated. To which side does the best line move, to the tight or to the wide one?
:::

::: exercise exr:top-ring-opens {level=3 kind=computation}
A ring of four carbon atoms, cyclobutane, opens and falls into two halves. A collection of measured constants gives $\log_{10}(A\ \mathrm{s}) = 15.6$ near 725 K [@benson1970].

*(a)* A top with the same states as the valley, at each temperature, would have $A = \mathrm{e}\,kT/h$. Where does the factor $\mathrm{e}$ come from? Compute this $A$ at 725 K.

*(b)* How many more open states has the real top?

*(c)* Suppose that at the top some stiff shakes have become soft ones, with 100, 150, 200 and 300 cm⁻¹. The stiff ones count as 1. How many of these four do you need for (b)?

*(d)* What does the count *not* tell you about this top?
:::

::: exercise exr:top-breaks-the-bound {level=3 kind=data}
Five reactions in a gas, with the factor $A$, or $k_\mathrm{r}$ for the last one, in cm³/s. The first four are measured [@atkinson2004]. The last one is computed for 353 K, and it has no hill to speak of [@salthammer2023].

| Reaction | $A$, cm³/s | balls, cm³/s |
| --- | ---: | ---: |
| $\ce{O + O3}$ | $8.0\times10^{-12}$ | $4.2\times10^{-10}$ |
| $\ce{HO + H2}$ | $7.7\times10^{-12}$ | $1.1\times10^{-9}$ |
| $\ce{HO + O3}$ | $1.7\times10^{-12}$ | $4.1\times10^{-10}$ |
| $\ce{NO2 + O3}$ | $1.4\times10^{-13}$ | $3.0\times10^{-10}$ |
| $\ce{H3O+}$ + acetone | $3.4\times10^{-9}$ | $2.5\times10^{-10}$ |

The balls of the first four rows are factors $A$ too, with the root of e (@eq:top-hard-balls gives the constant without it). The balls of the last row are the constant itself at 353 K, because the measured side is a constant there.

*(a)* Which one breaks the bound of the balls? By which factor?

*(b)* Does it break @law:top-upper-bound? Say which of the two bounds is a law and which is only a model.

*(c)* What is different in this pair? Where is the line that is hardest to cross?

*(d)* Find the wrong step: "$\ce{NO2 + O3}$ has a small $A$, so its hill is high."
:::

::: exercise exr:top-leaves-a-surface {level=3 kind=context}
An atom of 40 u sits in a hollow of a flat surface at 100 K (@fig:top-flat-surface). There it shakes in three directions, with 40 cm⁻¹ each. To leave, it climbs straight up. At the top it flies freely along the surface, over the area of one hollow, 0.10 nm². These are invented numbers for an atom like argon.

*(a)* How many states of flying along the surface are open at the top? Compute $\Lambda$ first.

*(b)* How many states are open in the hollow?

*(c)* Find the factor before the price.

*(d)* How long does the atom stay, in the mean, if the way out costs 10 kJ/mol? And if it costs 20 kJ/mol?

*(e)* Is this top tight or loose? What would change if the atom could not fly along the surface at the top?
:::

::: figure fig:top-flat-surface {fig=p6-14-problem-flat-surface width=0.97}
For @exr:top-leaves-a-surface. An atom shakes in a hollow. Another one is at the top, where it flies along the surface over the area of one hollow. A drawing.
:::
