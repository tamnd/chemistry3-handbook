---
title: Volts and Tonnes
---

Most plants of this volume buy a raw material and burn some fuel. This one buys electricity. For a works with cells the bill from the power company is the largest bill of all. So it pays to know exactly what one buys with a volt, and what with an ampere. They are two different goods.

## Amperes make chlorine, volts cost money {#sec:brn-law}

Faraday's law says it (@eq:cor-faraday): each mole of chlorine takes two moles of electrons. How much chlorine a cell gives depends on the *charge* and on nothing else. A higher voltage does not give one gram more.

::: example ex:brn-current (One cell, one day)
A current of 100,000 A flows through a cell for a day. How much chlorine does it give?

The charge is $10^5 \cdot 86400 = \qty{8.64e9}{C}$. Divide by $2F$, and you have $8.64 \cdot 10^9/(2 \cdot 96485) = 44{,}800$ mol of chlorine. Times 70.90 g/mol this is \qty{3.17}{t}.

*Look back.* A hundred thousand amperes is a huge current. The kettle in your kitchen takes ten. And all of it makes three tonnes a day, one small truck. That is why a works has many cells, one behind the other. The same current goes through all of them, and it makes chlorine in each.
:::

And the voltage? A charge that goes through a voltage costs energy, the product of the two. With this we can write down the most useful line of the chapter.

::: law law:brn-energy-per-tonne (The electricity for one tonne) {lean="none: it follows from Faraday's law and the work of a charge in a voltage"}
A cell runs at the voltage $U$, and the share $f_I$ of the current makes the product. If one mole of the product with the molar mass $M$ takes $z$ moles of electrons, the electricity for each unit of mass is

$$ e = \frac{z F U}{M f_I}. $$ {#eq:brn-energy}
:::

::: derivation der:brn-energy (Where the line comes from)
For the mass $m$ one needs $m/M$ moles of product and so $z m/M$ moles of electrons, with the charge $zFm/M$. Only the share $f_I$ of all charge that flows does this work. So the charge that flows is larger, $Q = zFm/(M f_I)$. Its energy is $QU$. Divide by $m$, and @eq:brn-energy stands there.
:::

The time is not in it, and neither is the size of the cell. That is good news: you can check the claim of any maker with two numbers from his own page.

::: example ex:brn-one-volt (What does one volt cost?)
Take one volt and a perfect use of the current, $f_I = 1$. For chlorine $z = 2$ and $M = \qty{70.90}{g/mol}$:

$$ e = \frac{2 \cdot \qty{96485}{C/mol} \cdot \qty{1}{V}}{\qty{70.90}{g/mol}} = \qty{2722}{J/g} = \qty{2.722}{GJ/t} = 756\ \text{kWh/t}. $$

One kilowatt-hour is 3.6 MJ, hence the last step. So *each volt costs 756 kWh for a tonne of chlorine*. At the least voltage of 2.19 V these are 1656 kWh, and at 3.0 V they are 2268 kWh. The least is 73 percent of the real one.

For a tonne of caustic soda the same volt costs less, because more than one tonne comes with the chlorine: $756/1.128 = 670\ \text{kWh/t}$.

*Look back.* One cell, one bill, and two numbers for it. Whoever says "2000 kWh for a tonne" must say *of what*. In this trade most reports count for one tonne of caustic soda.
:::

Try it on a real cell. A paper from 2014 gives for a modern one 3.10 V and 2130 kWh for a tonne of sodium hydroxide [@botte2014]. With one hundred percent of the current it would be $3.10 \cdot 670 = 2077\ \text{kWh}$. So $f_I = 2077/2130 = 0.975$. Of forty electrons one is lost. Here you see the few hydroxide ions that push through the wall the wrong way (@sec:brn-choose). Nobody told us their number. We found it in two others.

## Where do the volts go? {#sec:brn-volts}

A voltage pays for a climb. How high must it be at least? Take the Gibbs energy of @eq:brn-cell. With the ions in water, the salt drops out:

$$ \ce{2Cl- + 2H2O -> Cl2 + H2 + 2OH-}, \qquad \Delta G^\circ = +\qty{422}{kJ}. $$ {#eq:brn-gibbs}

The tables give this number [@wagman1968]. With $\Delta G = -zFE$ the climb is $422{,}000/(2 \cdot 96485) = \qty{2.19}{V}$. Below it a cell gives nothing at all, however long you wait.

(In Volume P2 the climb was 1.77 V, in @fig:cor-which-ion-first. There the water was neutral. In a real cell the hydrogen forms in strong caustic soda. Each step of the pH costs 0.059 V, and seven steps are 0.41 V. $1.77 + 0.41 = 2.18$, and the two agree.)

A real cell takes about three volts. What is the rest?

::: figure fig:brn-where-volts {fig=t4-07-where-the-volts-go width=1}
The voltage of two cells in three parts: the climb that nature asks for, the loss in the metal, and everything else (electrodes, salt water, wall). Computed from the two losses and their shares in [@botte2014]. We found no open source that splits the last part.
:::

- *The metal.* The current runs through bars, bolts and plates, and each has a resistance. In a cell with a membrane this part was 0.37 V, or 12 percent [@botte2014]. It makes nothing but heat.
- *The electrodes.* A reaction does not run for nothing, not even downhill. It wants an extra push, the overpotential (@def:btv-overpotential). In the 1950s a tonne of caustic soda took about 4000 kWh, and in 1998 about 2500 [@botte2014]. Better electrodes had a large part in this, and a better design of the cell the rest.
- *Water and wall.* The ions must swim from one plate to the other, and through the plastic. The nearer the plates, the shorter the way.

The second and the third part grow with the current. So a cell has a choice that a director feels in his wallet: run fast and pay more for each tonne, or run slowly and pay less for each tonne, but need more cells.

::: figure fig:brn-slide {fig=t4-07-volts-against-current interactive=volts-and-gap width=1}
The voltage of a cell against its current for each square metre. Model: $U = 2.40 + j\,(0.10 + 0.017\,d)$, with $j$ in kA/m² and the gap $d$ in mm. We chose the two slopes so that a cell without a gap has 3.10 V at 7 kA/m², like the one in [@botte2014]. In the online book two sliders move the current and the gap.
:::

::: check chk:brn-read-meter (Read the meter)
::: figure fig:brn-check-meter {fig=t4-07-check-read-the-meter width=1}
Three cells and the meters on them. All three have the same size, and in all of them the whole current is used.
:::

1. Which cell makes the most chlorine in an hour?
2. Which one needs the least electricity for a tonne of chlorine? Compute it.
3. Cell C belongs to somebody who said: "I turned up the volts, so I get more." He does get more than A. What is the true reason?
:::

## A customer that can wait {#sec:brn-grid}

How much is this for the whole world?

::: example ex:brn-world (All cells of the world)
Take 112 million tonnes of chlorine for 2025 [@wikipediachlorine2026] and about 2500 kWh for a tonne of caustic soda [@wikipediachloralkali2026]. With the chlorine come $112 \cdot 1.128 = 126$ million tonnes of soda. They need $126 \cdot 10^6 \cdot 2500 = 3.16 \cdot 10^{11}$ kWh, or 316\ \text{TWh} in one year. That is a power of 36 gigawatts, all day and all night, as from three dozen large power stations.

*Look back.* This is our round number and no count. Not all chlorine comes from such cells, and the newer ones take less than 2500 kWh. It says how large the thing is, within some tens of percent.
:::

Such a customer matters to a power grid. When the wind blows at night there is too much electricity, and it is cheap. On a still evening it is dear. A cell can follow this in part. It can run between a low and a high current, and chlorine and soda are the same in both. Is it worth the trouble?

::: figure fig:brn-grid {fig=t4-07-follow-the-grid width=1}
A day with cheap, middle and dear hours, and two ways to run a cell: always at 5 kA/m², or at 7, 5 and 3. Both make the same amount in the day. Prices invented, voltages from the model of @fig:brn-slide.
:::

Compute it for a tonne of soda. The steady cell has 2.90 V all day, so $2.90 \cdot 670 = 1943\ \text{kWh}$, at a mean price of 77 euros for a megawatt-hour: 149 euros. The other cell has 3.10 V in the cheap hours, 2.90 V in the middle and 2.70 V in the dear ones. Most of its soda is made in the cheap hours, though. Its mean voltage, weighted by the current, is 2.95 V, and so it takes 1979 kWh, which is *more*. But it pays only 115 euros.

So the cell that follows the grid wastes 2 percent of its electricity and saves 23 percent of its money. There is a limit: chlorine is not stored in large amounts, so whoever takes it must be able to follow, too. And the plates and the wall must bear the up and down for years. Chapter 13 comes back to plants that follow the grid.
