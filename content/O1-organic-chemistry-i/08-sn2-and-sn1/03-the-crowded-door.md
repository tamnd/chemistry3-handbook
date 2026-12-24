---
title: The Crowded Door
---

The nucleophile must come from behind. So there must be room behind the carbon atom. What happens to the rate if something stands in the way?

In 1946, Dostrovsky and Hughes compared five bromides with the same partner, the ethoxide ion in dry ethanol, at 55 °C [@dostrovsky1946]. All five have bromine at the end of a chain, on a carbon atom with two hydrogen atoms, or three in the case of bromomethane. Only the rest of the molecule is different. @fig:sub-methyl-to-neopentyl shows the rates.

::: figure fig:sub-methyl-to-neopentyl {fig=o1-08-methyl-to-neopentyl width=1}
The constants $k_2$ of five bromides with ethoxide at 55 °C. Each step on the axis is a factor of ten. The numbers beside the points give the rate as a multiple of that of bromoethane.
:::

Such an axis hides how large the differences are, so let us turn the constants into times.

::: example ex:sub-half-life
**From seconds to years.** *Each bromide gets the same large amount of ethoxide, 1 mol/L, at 55 °C. How long would the half-life of each be if no other reaction ran beside this one?*

*Solution.* With much more ethoxide than bromide, its amount stays nearly the same, and @eq:sub-second-order becomes a law of the first order with the constant $k_2 c_\mathrm{Nu}$. The half-life is $0.693$, divided by $k_2 c_\mathrm{Nu}$. For bromomethane, $k_2 = \qty{0.0344}{L/(mol.s)}$, and so
<!-- chb:allow U003 the numbers stand without their units, which cancel to seconds -->
$$ t_{1/2} = \frac{\qty{0.693}{}}{\qty{0.0344}{} \times 1} = \qty{20}{s}. $$
In the same way bromoethane needs 6 minutes, 1-bromopropane 21 minutes, 1-bromo-2-methylpropane 3.3 hours, and 1-bromo-2,2-dimethylpropane 2.7 years.

*Check.* The constant of the last one is $8.26 \times 10^{-9}$ L/(mol s), and this is 4.2 million times smaller than the first one. And 20 seconds times 4.2 million are $8.4 \times 10^{7}$ s, or 2.7 years.

These times are computed, and nobody waited for years. The constant of the slowest bromide was measured at 95 and 125 °C, and the authors calculated the value for 55 °C from it. With 1-bromo-2-methylpropane a second reaction runs beside the substitution and makes an alkene. At 95 °C it takes 58 % of the molecules. The constants here count the substitution only, and Chapter 9 has the other reaction.
:::

From 20 seconds to 2.7 years: the same bond breaks, and the same bond is made. What makes this difference?

## Look from behind {#sec:sub-from-behind}

@fig:sub-doors shows the five molecules from the side on which the ethoxide ion arrives. Look for the carbon atom that has the bromine. It is green. How much of it can you see?

::: figure fig:sub-doors {fig=o1-08-door-models width=1 interactive=door-models}
Five bromides seen from behind, with each atom drawn as large as the room that it takes. The bromine is hidden on the far side. Each chain is turned to the staggered shape that leaves the door most open.
:::

In bromomethane the green atom is open. In bromoethane one group stands at the side of the door. In 1-bromo-2,2-dimethylpropane a methyl group stands in the door itself.

Here is a point that is easy to get wrong. Count the carbon neighbours of the green atom. In bromoethane it is one, and in the slowest molecule it is one too. Both are primary bromides. The three branches that shut the door are not at the green carbon atom. They are one atom farther away.

Why, then, is 1-bromo-2-methylpropane so much faster than the slowest one? It has two branches at the next atom, and the slowest one has three. @fig:sub-one-away has the answer. The chain can turn round its bond.

::: figure fig:sub-one-away {fig=o1-08-branch-one-away width=1}
The view along the bond between the first two carbon atoms, for three bromides. The nucleophile comes from the side opposite to the bromine atom, below. With one or two branches, the chain can turn until a hydrogen atom stands there. With three it cannot.
:::

With one branch or two branches the chain turns until only a hydrogen atom stands at the door. With three branches there is no such turn. In each staggered shape one methyl group is in the way.

But then the first three should be equally fast, and they are not. Their rates are 1, 0.28 and 0.030. One reason is the number of open turns. A chain has three staggered shapes. In bromoethane a hydrogen atom stands at the door in all three, in 1-bromopropane in two of them, and in 1-bromo-2-methylpropane in only one. The other reason is a higher hill, as you will see in @sec:sub-two-reasons.

There is also a more direct way to crowd the door, with branches on the green atom itself. For three bromides with hydroxide in watery ethanol at 55 °C, the constants are 0.0214 L/(mol s) for bromomethane, 0.00171 for bromoethane and 0.0000475 for 2-bromopropane [@bateman1940]. One branch makes the reaction 13 times slower, and the second one 36 times slower again. You find these numbers beside the others in @fig:sub-two-reasons.

::: model mod:sub-crowding (Crowding slows SN2) {lean="none: a summary of measurements"}
In an SN2 reaction, each branch at the carbon atom with the leaving group makes the reaction slower: methyl, then primary, then secondary. At a tertiary carbon atom the SN2 way is too slow to be seen in most flasks. Branches on the *next* carbon atom slow the reaction too, and three of them nearly shut the door.
:::

## A higher hill or fewer good meetings? {#sec:sub-two-reasons}

A rate can be small for two reasons, and you know them from the equation of Arrhenius, $k_2 = A\,\mathrm{e}^{-E_\mathrm{a}/RT}$. The hill can be high, so $E_\mathrm{a}$ is large. Or only few of the meetings have the right direction, so $A$ is small. A crowded door could do both. The paper of 1946 gives both numbers, because each rate is known at two temperatures or more. For bromoethane they come from an older paper.

::: figure fig:sub-two-reasons {fig=o1-08-two-reasons-for-slow width=1}
Left: branches at the carbon atom itself, with hydroxide in watery ethanol. Right: how many times slower than bromomethane, split into the part of the hill and the part of the meetings, with ethoxide in dry ethanol.
:::

Take the slowest molecule. Its hill is 110 kJ/mol high (26.2 kcal/mol in the paper), and that of bromomethane is 84 kJ/mol (20.0 kcal/mol). At 55 °C the higher hill makes it 13,000 times slower. Its factor $A$ is 313 times smaller. Both together give $13{,}000 \times 313 \approx 4$ million, and that is the number that we saw above.

So most of it is the hill. In the transition state five partners stand round the carbon atom in place of four, and the atoms are pressed together. The smaller part is the direction. Of all the ways in which the two particles can meet, fewer lead through the door. The authors warn that $A$ and $E_\mathrm{a}$ come from only two temperatures, and they do not claim great accuracy.

One more doubt is left. The ions in a flask are wrapped in solvent. Perhaps the wrapping gets stuck in the door, and not the ion itself. You can test this if you take the solvent away, as in @fig:sub-gas.

::: figure fig:sub-gas {fig=o1-08-gas-tells-the-same width=1}
Cyanide ions with three iodides in a gas at low pressure, without any solvent. For the last one the paper gives only an upper limit, so its bar is open.
:::

In the gas, each cyanide ion meets one molecule and nothing else. The constants for iodomethane, iodoethane and 2-iodo-2-methylpropane are 12.8, 2.99 and less than 0.1, in $10^{-11}$ cm³/s [@hamlin2018]. The order is the same as in the flask. So the crowd is made by the molecule itself, and the solvent is not the reason.

Now a puzzle for the next section. If crowding only slowed things down, then 2-bromo-2-methylpropane, with three branches at the carbon atom, would be the slowest of all in every flask. But in watery ethanol, with no base at all, half of it is gone in less than a minute at 55 °C [@bateman1940]. In most of the molecules the solvent itself takes the place of the bromine. Such a substitution is called **solvolysis**. The back door is shut, and no strong nucleophile knocks. So how does the bromine get out?

::: check chk:sub-doors
1. Order the five skeletons of @fig:sub-check-doors from the fastest to the slowest in an SN2 reaction with the same partner.
2. Three of them are primary, and one of these is almost as slow as if the door were shut. Which one, and why?
3. A classmate says that 1-bromo-2,2-dimethylpropane is slow because its C-Br bond is stronger. Which observation in this section makes you doubt it?
4. The hills of two reactions differ by 10 kJ/mol, and their factors $A$ are the same. How many times slower is the one with the higher hill at 55 °C?
:::

::: figure fig:sub-check-doors {fig=o1-08-check-order-the-doors width=1}
Five bromides for the check questions.
:::
