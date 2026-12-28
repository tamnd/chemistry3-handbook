---
title: Four Steps, One Electron
---

A double bond between two carbon atoms can lie in a bottle for months and do nothing. Bring a single electron near it, and it opens. What comes out has a single electron again. That is all of the chemistry of this chapter. The rest is counting.

## Birth {#sec:rdc-birth}

Where does the first single electron come from? From a molecule with a weak bond.

::: definition def:rdc-initiator (Radical initiator) {lean="none: a definition"}
A **radical initiator** is a substance that breaks into radicals when it is warm or in light, and whose radicals start chains. It is used up by this, and its pieces stay at the ends of the chains.
:::

There are two large classes, the peroxides and the azo compounds. The paper of this chapter used one of the second class, azobisisobutyronitrile, which everybody calls AIBN [@alghamdi2024]. (AIBN is harmful when it is swallowed or breathed in. Warmed by itself it gives off gas and heat, so it can catch fire, and one of its products is a strong poison [@pubchem2026; @wikipediaaibn2026].)

::: figure fig:rdc-birth {fig=m1-07-birth-of-two-radicals width=1}
AIBN breaks into three pieces, a molecule of nitrogen and two radicals. The half arrows show one electron each. The two radicals start their life in one cage.
:::

Look at @fig:rdc-birth. Two C$-$N bonds break evenly (@def:rad-homolysis), and the two nitrogen atoms go away together as $\ce{N2}$. This molecule is one of the most stable that exist, and it pays for the break. At 60 °C half of the AIBN is still there after 17.5 hours. So the birth is slow, and this will matter.

Not each of the two radicals starts a chain. They are born side by side, with a wall of liquid around them (@def:cro-cage). Some of them find each other before they get out, and then both are lost. The share that gets out and starts is the *efficiency* $e$. For AIBN at 60 °C it is 0.64 [@alghamdi2024]. (Many books write $f$ for it.)

## The start {#sec:rdc-start}

The radical that got out meets a styrene molecule.

::: figure fig:rdc-start {fig=m1-07-the-start width=1}
The start. One electron of the radical and one of the double bond make the new bond. The other electron of the double bond stays behind, at the carbon atom with the ring.
:::

Count the electrons in @fig:rdc-start. Three of them move: the single one of the radical and the two of the π bond. So there are three half arrows, and none of them is a full arrow. After the step a σ bond has two of these electrons, and the third stands without a partner at the other carbon atom.

Why at *this* one? The radical could add at either end of the double bond. If it adds at the $\ce{CH2}$ end, the single electron stands beside the ring, and it can spread over it (@sec:rad-beside). If it adds at the other end, the electron stands on a $\ce{CH2}$ group and has nothing to spread over. The radical takes the end where it finds more room, and it leaves the better radical behind. It is the same rule as for hydrogen bromide and peroxide in Volume O1 (@sec:rad-bromine-first).

::: figure fig:rdc-head-to-tail {fig=m1-07-head-to-tail width=1}
Two places for the electron. Left: beside the ring, where it can spread. Right: on a $\ce{CH2}$ group. Each new unit adds in the way on the left, so there is a ring at every second carbon atom.
:::

Call the end with the ring the head and the other end the tail. Then each unit puts its tail to the head of the one before. This is the reason why polystyrene has its rings in a regular distance (@fig:rdc-head-to-tail). Nobody ordered them. The electron did.

## Growth {#sec:rdc-growth}

::: figure fig:rdc-one-more {fig=m1-07-one-more-unit width=1}
One more unit. On the right stands the same thing as on the left, only longer by one unit. The wavy line is the rest of the chain.
:::

Now read @fig:rdc-one-more from the left to the right, and then once more. The product is a radical of the same kind as the one that went in. So the step can happen again, and again, ten times or ten thousand times. You know this as the wheel of a chain reaction (@def:rad-chain-reaction). But there is a difference to the wheel of Volume O1. There each turn threw out a finished small molecule. Here each turn *stays on the wheel*. The turns are the units of the molecule.

::: definition def:rdc-chain-growth (Chain growth) {lean="none: a definition"}
In a **chain-growth polymerization** a few growing ends take up monomers, one after the other. Only a growing end can join with a monomer. Two monomers do not join with each other.
:::

In step growth each molecule can join with each other one. That one sentence is the whole difference between the two flasks on the first page.

## The end {#sec:rdc-end}

A radical can be at rest in one way only: its electron needs a partner. When two growing chains meet, both electrons can find one.

::: figure fig:rdc-two-ends {fig=m1-07-two-ways-to-end width=1}
Two ways to end. Above: two chains join and become one. Below: one takes a hydrogen atom from the carbon atom beside the radical of the other. Two chains come out, and one of them ends in a double bond.
:::

In the first way the two electrons make a bond, and two chains become *one*. In the second way one radical pulls a hydrogen atom off the other. Then *two* chains come out. The books call the two ways combination and disproportionation. The second word is long, and we say "a hydrogen atom is handed over".

Which way is taken? Both, in a share that depends on the monomer. Keep the letter $\lambda$ for the share of the deaths in which a hydrogen atom is handed over. For styrene it is 0.1, for methyl methacrylate 0.63 [@alghamdi2024]. (The paper took these two values from other laboratories.) The second monomer is the one of acrylic glass. (Methyl methacrylate catches fire easily, irritates the airways, and can make the skin allergic [@pubchem2026].)

In both ways something important happens. The death needs *two* living chains. A birth needs one molecule of the initiator, and a start or a step of growth needs one radical. This little number, two against one, gives the square roots on all the next pages.

## Four hills {#sec:rdc-hills}

::: figure fig:rdc-hills {fig=m1-07-hill-of-each-step width=1}
How high each step has to climb, for styrene and AIBN, as activation energies in kJ/mol. The value of the end holds for the short chains of the paper. Data from Alghamdi and Russell.
:::

The four steps are not alike in their hills (@fig:rdc-hills). The birth breaks a bond, so it climbs 130 kJ/mol. The growth climbs 32.5. Two radicals that meet have almost nothing to climb. What costs them something is the way through the liquid, for each of them drags a coil behind it. The start we leave out of all sums. We take it to be about as fast as a step of growth. A birth takes hours, so nobody waits for the start.

Here is the plan of the reaction on one line:

| Step | What happens | Its rate |
| --- | --- | --- |
| birth | I → 2 R• | $k_\mathrm{d}[\mathrm{I}]$ |
| start | R• + M → chain with 1 unit | starts: $2ek_\mathrm{d}[\mathrm{I}]$ |
| growth | chain + M → chain with one more | $k_\mathrm{p}[\mathrm{M}][\mathrm{M}\bullet]$ |
| end | two chains → one or two dead ones | deaths: $2k_\mathrm{t}[\mathrm{M}\bullet]^2$ |

Here $[\mathrm{M}\bullet]$ is the concentration of *all* living chains, short and long together. We act as if a chain with ten units and one with a thousand grew at the same speed and died at the same speed. For the growth this is a good picture, for the end only a rough one, and the paper says so.

Be careful with the factor 2 in the last line. Each death takes two radicals, and there are books that put this 2 into their $k_\mathrm{t}$. If you take a value from a table, look for the equation beside it.

::: check chk:rdc-which-step (Which step is it?)
::: figure fig:rdc-which-step {fig=m1-07-check-which-step width=1}
Three steps without their names.
:::

1. Which step of the four does each of the three drawings in @fig:rdc-which-step show?
2. How many radicals are there before and after each of them?
3. In which of the four steps does the *number of living chains* change?
:::
