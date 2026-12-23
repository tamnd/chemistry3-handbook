---
title: How long is a chain?
---

Two atoms of bromine come into the world when a molecule breaks. At some time two atoms meet and are gone. How many times has the wheel turned in between?

::: definition def:whl-chain-length (Chain length) {lean="none: a definition, with nothing to prove"}
The **chain length** $N_\mathrm{c}$ is the number of turns for each start. In a steady state it is a ratio of two rates:
$$ N_\mathrm{c} = \frac{\text{rate of the turns}}{\text{rate of the starts}} = \frac{r}{r_\mathrm{i}}. $$ {#eq:whl-chain-length}
:::

One start gives two carriers, so each of them makes half of the turns. And in a steady state there are as many ends as starts. So you may divide by the rate of the ends too. @fig:whl-turns shows three lengths.

::: figure fig:whl-turns {fig=p4-10-turns-for-each-start width=1}
Three chains with one start each. The first makes 3 turns and the second 12. The reaction of 1907 makes about two hundred, and they do not fit on the page.
:::

## Two hundred turns in the dark {#sec:whl-two-hundred}

How long was the chain in Leipzig? The turns are easy. At the start of the first series the law gives $r$ = $\qty{3.9e-6}{mol/(L.s)}$. For the ends you must know how often two bromine atoms meet and *stay* together. Later measurements with light gave a hint: about one in a thousand of the collisions between bromine atoms ends with a molecule [@hinshelwood1929, page 86]. The others fly apart again, because no third partner was there to take the energy.

::: estimate est:whl-two-hundred (From collisions to a length)
Atoms of bromine at 301 °C, with a diameter of 0.37 nm, have $\qty{1.4e11}{L/(mol.s)}$ as the constant of their collisions with each other. (Chapter 7 shows how to get it. We chose the diameter from the size of the atom.) One in a thousand counts, so the ends have a rate of about
$$ 1.4 \times 10^{8} \times (1.5 \times 10^{-8})^2 / 2 \approx \qty{2e-8}{mol/(L.s)}. $$
The turns are $3.9 \times 10^{-6}$. So $N_\mathrm{c} \approx (3.9 \times 10^{-6})/(2 \times 10^{-8}) \approx 200$. Read this as *some hundreds*. The one in a thousand is a round number, and so is our diameter.
:::

Two hundred turns, four milliseconds each, for two atoms: a bromine atom carries the chain for about half a second. Then it finds its partner.

If you ever wondered how so few atoms can do so much, here is the answer. Only one bromine molecule in many has to break. *The other work is done by the wheel, and the wheel costs nothing.*

## Light starts it {#sec:whl-light}

Now change the start. Let a lamp shine into the gas. A bromine molecule that swallows one portion of light, a *photon*, falls into two atoms, as in @fig:whl-light. The heat does not have to do it any more. So the gas can be cooler, and the starts obey your hand.

::: figure fig:whl-light {fig=p4-10-light-starts-it width=0.8}
One portion of light opens one molecule of bromine. The two atoms fly apart, and each of them begins to turn the wheel.
:::

What happens to the rest of the mechanism? Nothing. An atom does not remember how it was born. The turn, the brake and the end are the old ones. Only the balance of the bromine atoms is new:
$$ 2I = 2k_\mathrm{e}[\mathrm{Br}]^2, \qquad\text{so}\qquad [\mathrm{Br}] = \sqrt{\frac{I}{k_\mathrm{e}}}. $$ {#eq:whl-light-balance}
Here $I$ is the number of moles of light that one litre swallows in a second, and $k_\mathrm{e}$ is the constant of the end.

::: law law:whl-square-root-of-light (The square root of the light) {lean="none: a result of the steady state, with ends in pairs"}
In a chain that light starts and that ends when two carriers meet, the rate goes with the square root of the light, and the chain length goes with one over this root:
$$ r \propto \sqrt{I}, \qquad N_\mathrm{c} = \frac{r}{I} \propto \frac{1}{\sqrt{I}}. $$ {#eq:whl-root-light}
:::

Here is the answer to the question of @sec:chains. With four times the light the reaction is **twice** as fast. If you wrote "four times", you are in good company, and your reason was good too: four times the light does give four times the *starts*. But it does not give four times the carriers. Why not? Count the lines in @fig:whl-pairs.

::: figure fig:whl-pairs {fig=p4-10-ends-in-pairs width=1}
The same box with 4 and with 8 carriers. The lines are the pairs that could meet. There are 6 on the left and 28 on the right, more than four times as many.
:::

Because the ends come from pairs. With twice as many carriers each one meets a partner twice as often, and there are twice as many of them. So there are four times as many ends (for a crowd; in the small box of @fig:whl-pairs it is even a little more). At the double number of carriers the ends have caught up with four times the starts, and there the level stays. @fig:whl-root-light shows the rate.

::: figure fig:whl-root-light {fig=p4-10-root-of-the-light width=0.8}
The rate against the light, both as a multiple of the start value. Dashed: how it would be if each start gave the same number of turns.
:::

So a bright lamp wastes light. Its chains are short. Turn the lamp in @fig:whl-lamp and look at the three bars: the starts run ahead, the carriers follow with the root, and the chain length shrinks.

::: figure fig:whl-lamp {fig=p4-10-brighter-lamp width=1 interactive=brighter-lamp}
Light, carriers and chain length for a lamp that is 1, 4 and 16 times as bright. In the reader you turn the lamp yourself. The end is in pairs.
:::

## The test {#sec:whl-the-test}

In @sec:whl-proved we asked for a test, and here it is. If the wheel is right, light must change the upper half of the law and leave the brake as it is. Bodenstein went back to his reaction with H. Lütkemeyer and a lamp, at 160 to 218 °C. That is cool enough that the dark reaction hardly counts. Their paper came out in 1924. We read of it in the book of Hinshelwood [@hinshelwood1929, pages 85 to 88].

The rate went with the square root of the light. It was about three hundred times that of the dark reaction at the same temperature. And under the line stood the same sum, with the same bromide over bromine.

*An idea made for one set of numbers told the shape of another one, before anybody had measured it.* This is more than a fit. It is still no proof, but now it would be odd if the wheel were wrong.

::: example ex:whl-which-end-counts (What the root says about the end)
Suppose that a chain ends in another way: a carrier flies to the glass and sticks there. Then one carrier makes one end, and the balance is $2I = k_\mathrm{w}n$. Now $n = 2I/k_\mathrm{w}$, and four times the light gives four times the rate. *The order in the light tells you how the chain ends*: one half for ends in pairs, one for ends that a carrier finds by itself. You turn a lamp, and you learn who meets whom.
:::

::: check chk:turns-for-each-start
1. A chain makes $\qty{8e-6}{mol/(L.s)}$ of turns and has $\qty{2e-9}{mol/(L.s)}$ of starts. How long is it? How many turns does each carrier make, if a start gives two of them?
2. You switch the lamp off. Why does the reaction not stop at the same moment?
3. The light is divided by 100. What happens to the rate and to the chain length?
4. Look at @fig:whl-check-light. How much light do you need for the double rate, and which line has its ends in pairs?
:::

::: figure fig:whl-check-light {fig=p4-10-check-light width=0.8}
For check question 4. Two invented chains and their rates against the light.
:::
