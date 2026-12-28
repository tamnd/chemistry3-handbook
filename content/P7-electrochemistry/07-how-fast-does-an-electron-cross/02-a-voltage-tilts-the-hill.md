---
title: A voltage tilts the hill
---

An electron is on one side and an ion on the other, less than a nanometre apart. Why do they not meet at once? Because something has to happen first. The ion wears a coat of water, and a part of it must come off or stretch. An atom has to find its place in the metal. All this costs energy before it gives any back. It is a hill, as in each reaction of Volume P4.

## A hill with two equal sides {#sec:btv-hill}

Take the plainest case that there is: one step, one electron.
$$ \mathrm{Ox} + \ce{e-}\,(\text{metal}) \rightleftharpoons \mathrm{Red}. $$ {#eq:btv-one-electron}
Ox can be a silver ion and Red a silver atom, or Ox and Red can both be ions that stay in the water. On the left of the hill are Ox and the electron in the metal. On the right is Red. Volume P4 tells how fast a crowd gets over a hill of the height $\Delta G^\ddagger$ (@law:pas-eyring): the rate goes with $\mathrm{e}^{-\Delta G^\ddagger/RT}$.

At rest the two directions are equally fast. So the hill looks equally high from both sides, if we measure the heights from where the crowds stand, with their concentrations counted in. Let us call this height $\Delta G^\ddagger_0$. Each of the two currents is then the exchange current, and
$$ j_0 = \text{a constant} \times \mathrm{e}^{-\Delta G^\ddagger_0/RT}. $$ {#eq:btv-hill-at-rest}

::: figure fig:btv-hill-at-rest {fig=p7-07-hill-at-rest width=1}
The hill at rest. Left stands the oxidized form with its electron still in the metal, right the reduced form. From both sides it is equally high, here 50 kJ/mol. The shape of the curve is drawn by us.
:::

## Where does the voltage pull? {#sec:btv-where-it-pulls}

Now make the metal more positive by $\eta$. Which of the three places of @fig:btv-hill-at-rest notices it?

The *left* side does. There the electron is still in the metal. It has a charge of −1, so in a more positive metal its energy is lower. For one mole of electrons the change is $-F\eta$. With 0.1 V that is −9.65 kJ/mol. The ion is outside, and nothing has changed for it.

The *right* side does not. There the electron has left the metal. It sits on Red, in the water.

::: figure fig:btv-electron-in-the-metal {fig=p7-07-electron-in-the-metal width=1}
The electrons in the metal at three potentials. The step that the electron has to join in the water stays where it is. A metal that is more positive holds its electrons lower. The three pictures are drawn to one scale of energy.
:::

We assume here that the whole step $\eta$ lies between the metal and the place where Ox and Red stand. In water with much salt this is a good assumption, because nearly all of the change falls over the hard layer (@sec:btv-what-we-assumed). In thin salt water it is a bad one.

## And the top? {#sec:btv-top}

Between the two sides stands the top. What does the voltage do there? The electron is neither in the metal nor on Red. It is somewhere on its way, and the coat of water is half off. So the top should go down too, but by less than the left side.

*By how much less* is the only thing that we do not know. We give the unknown a letter. When the left side goes down by $F\eta$, the top goes down by a part of it, $(1-\alpha)F\eta$. If $\alpha = 0.5$, the top moves by half of what the left side moves (@fig:btv-tilt-the-hill).

::: figure fig:btv-tilt-the-hill {fig=p7-07-tilt-the-hill width=1 interactive=p7-tilt-the-hill}
The hill at three overpotentials, with $\alpha = 0.5$. At −0.2 V the left side stands 19.3 kJ/mol higher, at +0.2 V 19.3 lower. The top moves by half of this. The right side does not move. The numbers are the heights of the hill from each side, in kJ/mol.
:::

Now read off the two heights. Seen from the right, from Red, the hill is lower by what the top went down:
$$ \Delta G^\ddagger_\text{ox} = \Delta G^\ddagger_0 - (1-\alpha)F\eta. $$ {#eq:btv-height-ox}
Seen from the left, the top went down by $(1-\alpha)F\eta$ and the ground under your feet by $F\eta$. So the hill is *higher* by the difference:
$$ \Delta G^\ddagger_\text{red} = \Delta G^\ddagger_0 + \alpha F\eta. $$ {#eq:btv-height-red}
The two changes always share $F\eta$ between them. What one side gets as help, and what the other side gets as a burden, add up to the whole.

::: definition def:btv-transfer-coefficient (Transfer coefficient) {lean="none: a definition"}
The **transfer coefficient** $\alpha$ is the part of the change $F\eta$ that appears in the height of the hill for the reduction. The part $1-\alpha$ appears in the height for the oxidation. It has no unit, and for one step with one electron it lies between 0 and 1.
:::

::: figure fig:btv-where-the-top-stands {fig=p7-07-where-the-top-stands width=1}
The same tilt with three positions of the top. When the top is close to the left side, it follows the left side, and $\alpha$ is small. When it is close to the right side, it hardly moves, and $\alpha$ is large. Heights computed, shapes drawn by us.
:::

@fig:btv-where-the-top-stands gives the letter a meaning. An $\alpha$ near zero says that at the top the electron is still much like one in the metal. An $\alpha$ near one says that it is already much like one on Red. For many reactions the measured value is not far from a half.

## Two hills make two exponentials {#sec:btv-two-exponentials}

All pieces are on the table, and @fig:btv-path-to-two-exponentials puts them in order.

::: figure fig:btv-path-to-two-exponentials {fig=p7-07-path-to-two-exponentials width=1}
From a hill to the equation. The voltage enters at one place only.
:::

::: derivation der:btv-tilted-hill (From a tilted hill to a current) {lean="none: a chain of physical assumptions, then two lines of algebra"}
**The oxidation.** Its current goes with $\mathrm{e}^{-\Delta G^\ddagger_\text{ox}/RT}$. Put in @eq:btv-height-ox. The part with $\Delta G^\ddagger_0$ and the constant in front are the exchange current of @eq:btv-hill-at-rest, and what remains is a factor:
$$ j_\text{ox} = j_0\,\mathrm{e}^{(1-\alpha)F\eta/RT}. $$

**The reduction.** In the same way, with @eq:btv-height-red and a minus for the direction:
$$ j_\text{red} = -j_0\,\mathrm{e}^{-\alpha F\eta/RT}. $$

**The sum.** The meter shows both together, $j = j_\text{ox} + j_\text{red}$.
:::

::: law law:btv-butler-volmer (The equation of Butler and Volmer)
For a step with one electron, as long as the supply at the surface is as good as in the bulk,
$$ j = j_0\left[\mathrm{e}^{(1-\alpha)F\eta/RT} - \mathrm{e}^{-\alpha F\eta/RT}\right]. $$ {#eq:btv-butler-volmer}
:::

::: lean law:btv-butler-volmer
**A computer checked this.** Lean took this equation and asked what it says. The current grows at each step to a higher $\eta$, and it is zero only at $\eta = 0$. For $\alpha$ between 0 and 1 each current, in both directions and as large as you like, belongs to exactly one overpotential. The equation itself went in as it is. It is a model, and only an experiment can test it.
:::

The **Butler-Volmer equation** has two numbers that belong to the electrode, $j_0$ and $\alpha$. The rest are constants and the temperature. The factor $F/RT$ is 38.9 for each volt at 25 °C, so one volt is a large thing in this exponent. That is the whole secret of the opening. *Heat gives the electron 2.5 kJ/mol to play with, and a tenth of a volt moves the hill by about twice as much.*

::: example ex:btv-factor-of-a-volt (What a tenth of a volt does)
How much faster does an oxidation run with $\eta = \qty{0.10}{V}$, and with 1.0 V? Take $\alpha = 0.5$ and 25 °C.

*0.10 V.* The exponent is $0.5 \times 38.92 \times 0.10 = 1.946$, and $\mathrm{e}^{1.946} = 7.0$.

*1.0 V.* The exponent is ten times as large, so the factor is $7.0^{10} = 2.8\times10^8$.

*Second way.* The hill for the oxidation is lower by $0.5 \times 9.65 = \qty{4.82}{kJ/mol}$, and $\mathrm{e}^{4.82/2.479} = 7.0$.

*Compare with heat.* Take a reaction with a hill of 50 kJ/mol. To make it seven times as fast with a flame, you must warm it from 25 to 57 °C. A tenth of a volt does it at once, and at one place only.
:::

This is why people like electrodes. A dial on a table moves a hill in the water, up or down, by any amount, and nothing gets hot. Volume P4 had no such dial.

## What did we assume? {#sec:btv-what-we-assumed}

Four things, and each of them breaks somewhere.

1. *One step, one electron.* Hydrogen needs two electrons for each molecule and oxygen four. Then one step is the slow one, and the equation still has the right shape on the branch where this step decides. But $\alpha$ and $j_0$ no longer mean what they mean here (@sec:btv-two-stories).
2. *Good supply.* We took the same concentrations at the surface as at rest. A large current eats up what is there. Chapter 9 is about the hunger that follows, and Chapter 10 about both together.
3. *The whole step falls between the metal and the reacting ion.* With 0.1 mol/L of salt and a step of 0.5 V, about 0.08 V fall in the cloud in front of the layer (Chapter 4). In thin solutions this part is larger and spoils the equation.
4. *$\alpha$ does not depend on $\eta$.* If the shape of the hill is fixed, the top glides along it when the tilt is large, and $\alpha$ changes slowly. Why the hill has its height and its shape at all is the subject of Volume P12.

Try to guess where the four assumptions hurt least. A short push, a fast look, a thick salt solution, and a reaction in which one electron goes over and nothing else happens.

::: figure fig:btv-check-which-hill {fig=p7-07-check-which-hill width=1}
For question 1. Four hills after the potential was changed. The dashed curve is the hill at rest.
:::

::: check chk:a-voltage-tilts-the-hill
1. Which hill in @fig:btv-check-which-hill belongs to an electrode at which the oxidation wins, with $\alpha$ near a half? Say what is wrong with each of the others.
2. Why does the right side of the hill stay where it is when you change the potential of the metal?
3. An electrode has $\alpha = 0.3$. You make it more positive by 0.10 V. By how many kJ/mol does each of the two heights change? Which direction is helped more than it would be with $\alpha = 0.5$?
4. Your friend says: "With $\alpha = 0.5$ only half of the electrons get over." Correct the sentence.
:::
