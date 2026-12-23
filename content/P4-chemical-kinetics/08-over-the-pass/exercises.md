---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up. If no temperature is given, take 25 °C, with $k_\mathrm{B}T/h = \qty{6.21e12}{1/s}$ and $RT = \qty{2.479}{kJ/mol}$.

## First steps

::: exercise exr:pas-one-hour {level=1 kind=computation}
A substance falls apart with a half-life of one hour. How high is its pass, in $\Delta G^\ddagger$? How high would it be for a half-life of ten hours? Do the second one without a new logarithm.
:::

::: exercise exr:pas-two-years {level=1 kind=estimation}
The label of an invented medicine says that after two years at 25 °C at least 90 percent must still be there. It falls apart in a step of first order. How high must the pass be at least? Say first whether you expect more or less than 100 kJ/mol.
:::

::: exercise exr:pas-read-a-map {level=1 kind=context views=true}
Use the map of @fig:pas-surface-as-a-map.

- *(a)* The last atom is held at $b$ = 74 pm, and the other atom comes from far away down to $a$ = 93 pm. How much energy does this cost, about? Why is it more than the height of the pass?
- *(b)* Where on the map are the points at which all three atoms have the same distance from their neighbour?
- *(c)* Draw on a copy of the map a molecule $\ce{H2}$ that swings strongly while the third atom is far away. Which way does the point move?
:::

::: exercise exr:pas-four-signs {level=1 kind=context views=true}
Give the sign of $\Delta S^\ddagger$ and one sentence with the reason. All are single steps in a gas.

- *(a)* Two $\ce{NO2}$ join to $\ce{N2O4}$.
- *(b)* $\ce{N2O4}$ falls into two $\ce{NO2}$.
- *(c)* A chain of six atoms closes to a ring.
- *(d)* One end of a molecule turns round against the other, and both ends stay on.
:::

::: exercise exr:pas-one-stair {level=1 kind=derivation}
Show from @eq:pas-height that a factor of ten in the constant is worth $RT\ln 10$ in the height, and that $k_\mathrm{B}T/h$ drops out. How large is this stair at 0 °C, at 100 °C and at 1000 K? Why do explosions, engines and stars care so little about a few kJ/mol?
:::

## Two ideas at once

::: exercise exr:pas-draw-the-line {level=2 kind=data}
A step of one molecule has these constants.

| $T$, K | 280 | 290 | 300 | 310 |
| --- | --- | --- | --- | --- |
| $k$, 1/s | 0.0359 | 0.0950 | 0.248 | 0.585 |

Draw the line of Eyring. Read $\Delta H^\ddagger$, $\Delta S^\ddagger$ and $\Delta G^\ddagger$ at 300 K. Is the pass tight or loose? Give the errors, too.
:::

::: exercise exr:pas-both-slopes {level=2 kind=derivation}
Somebody plots $\ln k$ against $1/T$, reads the slope, and calls it $-\Delta H^\ddagger/R$.

- *(a)* How large is the error in $\Delta H^\ddagger$ near 300 K, and which sign has it?
- *(b)* The same person now computes $\Delta S^\ddagger$ from this $\Delta H^\ddagger$ and from the right $\Delta G^\ddagger$ at 300 K. Show that the entropy is wrong by exactly $R$.
- *(c)* A line of $\ln k$ against $1/T$ that is perfectly straight cannot give a perfectly straight line of $\ln(k/T)$. Why does nobody notice?
:::

::: exercise exr:pas-other-factor {level=2 kind=computation}
Two steps of one molecule have the same activation energy, 95 kJ/mol. The first has $A = \qty{2e13}{1/s}$ and the second $A = \qty{5e10}{1/s}$. Find both entropies of activation at 25 °C and both half-lives. By how much do the heights $\Delta G^\ddagger$ differ? Which of the two steps could close a ring?
:::

::: exercise exr:pas-from-bar-to-litre {level=2 kind=derivation}
A table gives $\Delta G^\ddagger_p$ for a step of $m$ partners in a gas, with a standard of 1 bar for each partner. You want $\Delta G^\ddagger_c$ for 1 mol/L. Show that
$$ \Delta G^\ddagger_c = \Delta G^\ddagger_p - (m - 1)\,RT\ln\frac{RT\,c^\circ}{p^\circ}. $$
What is the number at 25 °C for $m$ = 1, 2 and 3? At which temperature is there no difference at all?
:::

::: exercise exr:pas-how-sure {level=2 kind=data}
A paper has three constants, at 290, 300 and 310 K. Each is good to 5 percent. It says: "$\Delta S^\ddagger = \qty{-12}{J/(K.mol)}$, so the pass is tight."

- *(a)* Find the standard error of this entropy with @eq:pas-band.
- *(b)* What would you say to the authors?
- *(c)* They can make one more measurement. Where should they put it, and what do four points at 280, 300, 320 and 340 K bring?
:::

::: exercise exr:pas-warm-and-cold {level=2 kind=context}
An invented substance has $\Delta H^\ddagger = \qty{105}{kJ/mol}$ and $\Delta S^\ddagger = \qty{+20}{J/(K.mol)}$ for the step in which it falls apart. How long is its half-life at 37 °C, at 25 °C, and at 5 °C in a refrigerator? By how much did $\Delta G^\ddagger$ change between the coldest and the warmest? What made the difference then?
:::

::: exercise exr:pas-rings {level=2 kind=context views=true}
Two chains close to rings, one of five atoms and one of eight (@fig:pas-problem-ring-closing). In the chain for the ring of five, four bonds between the ring atoms turn before and stand still at the pass. In the chain for the ring of eight there are seven. The collection of 1970 says that a turn that stops at a pass can cost at most about 33 J/(K mol), and that the measured entropies of one kind of ring closing are about half of that [@benson1970]. Take 17 J/(K mol) for each turn.

- *(a)* By which factor does the ring of five close faster, if both have the same $\Delta H^\ddagger$?
- *(b)* How many kJ/mol is this at 25 °C?
- *(c)* A ring of three would lose even less. Why is it not the fastest of all?
:::

::: figure fig:pas-problem-ring-closing {fig=p4-08-problem-ring-closing width=1}
For @exr:pas-rings. Two chains and their rings of five and of eight atoms. The marked bonds turn in the chain and stand still at the pass.
:::

## A long evening

::: exercise exr:pas-no-strip {level=3 kind=derivation}
Do the count without any strip.

- *(a)* Molecules with the momentum $p$ on a line pass a mark with the speed $p/m$. There are $\mathrm{d}x\,\mathrm{d}p/h$ states, each filled with the share $\mathrm{e}^{-p^2/2mk_\mathrm{B}T}$. Write the flow to the right through the mark as an integral over $p$, and solve it. Where did the length go?
- *(b)* Which mass is $m$ for a way on which three atoms move at once? Do you need to know?
- *(c)* Put your mark a little beside the pass, where the energy is lower by $\Delta$. How much larger is the count now? Is the true rate larger? Say why the pass is the best place for a mark, and what this has to do with $\kappa$.
:::

::: exercise exr:pas-tie {level=3 kind=data}
The five constants of @lab:pas-eyring-1921, each time without one of them, gave five pairs of $\Delta H^\ddagger$ and $\Delta S^\ddagger$.

- *(a)* Show that the line of the best fit always goes through the point $(\bar{x}, \bar{y})$. Then show: if the noise turns the line about this point, a change $\delta H$ comes with $\delta S = \delta H\,\bar{x}$. What is the slope of $\Delta H^\ddagger$ against $\Delta S^\ddagger$?
- *(b)* Compute $\Delta G^\ddagger$ at 317.5 K for the five pairs. How much do they scatter?
- *(c)* A paper shows twelve similar reactions, all measured between 290 and 330 K. $\Delta H^\ddagger$ against $\Delta S^\ddagger$ gives a line with the slope 308 K and a correlation of 0.98. Which plot would you ask for before you believe in a law?
:::

::: exercise exr:pas-heavy-hydrogen {level=3 kind=computation}
Replace all three atoms of $\ce{H + H2}$ by deuterium, with twice the mass. The surface stays the same, because the electrons do not care about the mass of a nucleus.

- *(a)* How does each factor of @ex:pas-hydrogen change? All frequencies fall by the root of 2. The number of turning states grows with the mass.
- *(b)* Find the threshold $E_0$ for deuterium from the numbers of @sec:pas-threshold.
- *(c)* Which ratio of the constants, light over heavy, does the count give at 300 K and at 1000 K?
- *(d)* A flask shows a larger ratio at 300 K than your count. What does this suggest?
:::

::: exercise exr:pas-a-pass-that-moves {level=3 kind=derivation}
A bond breaks, and the energy only rises: $V(x) = D\,(1 - \mathrm{e}^{-x})$, where $x$ is how far it is stretched, in some unit. While the halves go apart, they get more room. Say that the entropy grows as $S(x) = \sigma x$, with $D = \qty{370}{kJ/mol}$ and $\sigma = \qty{20}{J/(K.mol)}$.

- *(a)* Write down $G(x) = V(x) - TS(x)$ and find the place $x^\ddagger$ where it is highest. Is there such a place in $V$?
- *(b)* Which way does the pass move when it gets warmer?
- *(c)* Show that $\Delta S^\ddagger = \sigma\ln\frac{D}{T\sigma}$, first from $S(x^\ddagger)$ and then from $-\mathrm{d}\Delta G^\ddagger/\mathrm{d}T$. Why do both ways agree, although the pass moves?
- *(d)* Compute $x^\ddagger$ and $\Delta S^\ddagger$ at 300 K and at 1500 K. Is the pass tighter or looser when it is hot?
:::
