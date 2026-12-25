---
title: Problems
---

Unless the text says something else, one chance $p$ holds for all arms of a sort, and there are no rings. The Avogadro constant is $6.022\times10^{23}$ for one mole. All work here is on paper.

## Short ones {#sec:gel-short-ones}

::: exercise exr:gel-arms-of-four {level=1 kind=computation views=true}
Give the number of arms: glycerol with an acid, hexanedioic acid with an alcohol, propane-1,3-diamine with an epoxide, and ethanol with an acid. Draw each molecule as a dot with its arms. Which two of the four can make a net together? Draw a small piece of it.
:::

::: exercise exr:gel-critical-values {level=1 kind=computation}
Compute the conversion at the gel point for units with three, five and eight equal arms. Then compute it with a partner that has two arms, in balance and with $s = 0.9$. What happens to the differences between the three when the number of arms gets large?
:::

::: exercise exr:gel-net-or-not {level=1 kind=context}
Which of these are nets with bonds, which are nets with weak links, and which are no nets: a rubber band, a bottle for water, a dessert with gelatine, a glue of two parts after a day, a thread of nylon, honey? Give for each one a fact from daily life that fits.
:::

::: exercise exr:gel-mean-number {level=1 kind=computation}
A mixture has 2 molecules of glycerol, 1 of ethane-1,2-diol and 4 of hexanedioic acid. Are the two sorts of groups in balance? What is the mean number of arms? At which conversion does the older estimate expect a gel? Does the real gel come before this or after it?
:::

## Two ideas in each {#sec:gel-two-ideas}

::: exercise exr:gel-two-hardeners {level=2 kind=computation}
**Two hardeners.** @fig:gel-problem-two-hardeners shows two molecules with two nitrogen atoms each. Each of them meets a resin with two epoxide rings. How many arms has each one? Which one can make a net? For this one, compute the gel point in balance and with only 0.6 arms for each ring. Below which balance does the net fail?

Somebody who uses a glue of two parts follows the label for the mixture. The numbers of this chapter are for understanding and not for changing it.
:::

::: figure fig:gel-problem-two-hardeners {fig=m1-06-problem-two-hardeners width=1}
Two amines, V and W.
:::

::: exercise exr:gel-loose-mass {level=2 kind=data}
**Washed out.** Three-armed units have joined with each other. A good solvent takes 20 percent of the mass out of the sample, and the rest stays in one piece. Read the conversion from @fig:gel-problem-loose-mass. Then compute it. Which share of the arms is still free? A second sample loses 2 percent. Is its conversion ten times nearer to 100 percent?
:::

::: figure fig:gel-problem-loose-mass {fig=m1-06-problem-loose-mass width=1}
The loose share of the mass after the gel point for units with three equal arms. Computed.
:::

::: exercise exr:gel-older-too-high {level=2 kind=derivation}
Units have $f$ equal arms. Show that the older estimate $2/f$ is above $1/(f-1)$ for each $f$ above 2. How large is the number average at the gel point? Test your formula with $f = 3$. What does it say for a very large $f$, and what does this mean in words?
:::

::: exercise exr:gel-two-samples-swell {level=2 kind=context views=true}
Two pieces of a net are made from the same chains, and each has a mass of \qty{1}{g} when dry. In pure water piece A becomes \qty{200}{g} and piece B becomes \qty{40}{g}. Which one has more knots? Draw both nets, dry and swollen. Which piece is firmer when it is swollen? What do you expect in salt water? The chains carry negative charges.
:::

::: exercise exr:gel-rings-share {level=2 kind=data}
**Links that are wasted.** Three mixtures have knots with a partner with two arms, in balance. Knots with exactly four arms became a gel at 0.62. Knots with three arms and a stiff partner became a gel at 0.71. Knots with three arms and a short flexible partner became a gel at 0.80. The numbers are invented. For each mixture compute which share of the reacted arms was wasted in rings. Order the three.
:::

## Longer ones {#sec:gel-longer-ones}

::: exercise exr:gel-loose-share-of-four {level=3 kind=derivation}
Derive the loose share for units with *four* equal arms. Begin with one arm, as in @der:gel-loose-share. Show that the chance $u$ follows from $p\,u^2 + p\,u = 1 - p$. Where does the net begin? How large is the loose share at $p = 0.5$? Compare with three arms at the same conversion.
:::

::: hint exr:gel-loose-share-of-four
With three further arms the equation is $u = (1-p) + p\,u^3$. One root is $u = 1$. Divide by $u - 1$. At the gel point the other root is also 1.
:::

::: exercise exr:gel-six-arm-drop {level=3 kind=computation}
A mixture of units with two arms gives lines only. Somebody adds a little of a unit with six arms. All arms can join with each other. Let $\rho$ be the share of all *arms* that sit on units with six arms. Show that the gel point is at $p\,(1 + 4\rho) = 1$. Compute it for 1, 5 and 10 percent. How many molecules with two arms stand beside one with six arms at 5 percent? Why does such a small guest have such a large effect?
:::

::: hint exr:gel-six-arm-drop
You come into a unit by one of its arms. The chance that this unit has six arms is the share of the *arms*, $\rho$, and not the share of the molecules. How many arms lead on in each case?
:::

::: exercise exr:gel-knots-in-a-band {level=3 kind=estimation}
**Count the chains.** A rubber band has a mass of \qty{1}{g}. Between two knots there are about 100 units of $\ce{C5H8}$. Four pieces of chain meet at each knot. How many pieces are in the band, and how many knots? Forget the sulfur and the loose ends. Before you compute, guess: are there more knots in the band than grains of sand in a truck?
:::

::: hint exr:gel-knots-in-a-band
Compute the molar mass of one piece first. Each piece has two ends, and four ends make one knot. A grain of sand has a mass of about \qty{1}{mg}, and a truck carries about \qty{10000}{kg}.
:::

::: exercise exr:gel-no-net-below {level=3 kind=derivation}
Knots with $f$ arms meet a partner with two arms. Show that no net can form when the balance $s$ is below $1/(f-1)$. Do it twice: once from @eq:gel-critical-partner, and once with a count for the end of the reaction, when all scarce arms have reacted and the *knots* are the scarce ones. Test with $f = 4$: how many partners has each knot at this border, and what do the finished molecules look like?
:::

::: hint exr:gel-no-net-below
At the border $sp^2(f-1) = 1$ with $p = 1$. For the picture think of knots whose arms all hold a partner. Of the far ends of the partners only a share $s$ holds a next knot.
:::

::: exercise exr:gel-how-much-thinner {level=3 kind=computation}
A maker wants a thick liquid and no gel. Her units with three arms react until 90 percent of all arms have reacted. She thins them with units that have two arms, and all arms can join with each other. How many units with two arms does she need for each unit with three? What happens if the reaction goes to 95 percent by mistake?
:::

::: hint exr:gel-how-much-thinner
Use the same step as in @exr:gel-six-arm-drop with three arms in the place of six. You find the share of the arms first. Then turn it into numbers of molecules.
:::

::: exercise exr:gel-apart-again {level=3 kind=context}
**A net that can be undone.** The mixture of @sec:gel-one-measured is a gel at \qty{70}{\celsius}. When it was heated slowly, the paper found the border between gel and liquid near \qty{97}{\celsius}. Explain with $p$ and $p_\mathrm{c}$ what happens in the heat. Is any chain cut? What would a chemist gain if a tyre were such a net? What would go wrong on a hot road? Compare with a cured glue and with a dessert.
:::

::: hint exr:gel-apart-again
Each link opens and closes all the time. The share of closed links, $p$, is an equilibrium. The link gives off heat when it forms. What does warming do to it?
:::
