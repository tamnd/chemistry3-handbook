---
title: The Gas That Is a Triplet
---

Here is a surprise that you have known for a long time without its name. In P1 a magnet held liquid oxygen, and you counted two single electrons in each molecule, with their spins the same way (@fig:mag-count-the-singles). Two single electrons, equal spins: this is a triplet. *The air around you is one fifth triplet, and it is not excited at all.*

Why? Oxygen has two $\pi^*$ orbitals of the same energy and two electrons for them. To put both into one orbital saves nothing. In two orbitals they can have equal spins, and you saw in the first section that this pays. So for oxygen the usual order is turned around. The *lowest* state is the triplet, and the singlets lie above.

::: figure fig:aft-oxygen {fig=p9-04-oxygen-has-two-lonely-spins width=1}
The two outer electrons of $\ce{O2}$ in its three lowest states. Bottom: the oxygen of the air, one electron in each box, equal spins. Middle: singlet oxygen, both in one box. Top: a second singlet, one in each box with opposite spins. Energies above the lowest state from measured bands of light [@huberherzberg2026]. The arrows are a shorthand, as in @fig:aft-same-orbitals.
:::

::: definition def:aft-singlet-oxygen (Singlet oxygen) {lean="none: a definition, with nothing to prove"}
**Singlet oxygen** is the oxygen molecule $\ce{O2}$ in its lowest singlet state. It lies 94.3 kJ/mol above the oxygen of the air. One writes ${}^{1}\mathrm{O_2}$ for it and ${}^{3}\mathrm{O_2}$ for the oxygen of the air.
:::

It is the same molecule with the same two atoms. It has nothing to do with ozone, which has three. And yet it reacts in another way, for its electrons now come as a pair.

## Two triplets meet {#sec:aft-two-triplets}

Ordinary oxygen gets on badly with most molecules of the living world, and that is our luck. Wood, sugar and you could burn in air, and they do not start by themselves. One of the reasons is the spin: they are singlets and oxygen is a triplet, and a triplet and a singlet cannot end as two singlets without a turn of a spin somewhere.

Now let a molecule in T₁ meet an oxygen molecule. A triplet meets a triplet, and suddenly there is a way that needs no turning at all.

$$ {}^{3}\mathrm{M}^* + {}^{3}\mathrm{O_2} \;\to\; {}^{1}\mathrm{M} + {}^{1}\mathrm{O_2} $$ {#eq:aft-exchange}

Look at the spins. Before the meeting there were two pairs of equal arrows. If the two pairs point in opposite directions, the sum of all four is zero. After the meeting there are two singlets, and the sum is zero as well. No spin has turned. The two molecules have *exchanged* electrons: the excited one gives its upper electron and gets one with the other spin for its lower place.

::: figure fig:aft-partners {fig=p9-04-spins-change-partners width=1 interactive=spins-change-partners}
A triplet meets oxygen. Step 1: two molecules, two pairs of equal arrows, pointing in opposite directions. Step 2: they touch, and two electrons change places. Step 3: two molecules in which each arrow has its partner. Count the arrows up and the arrows down in each step: two and two.
:::

So for this one partner the forbidden door is wide open. The energy jumps to the oxygen, the molecule is back in S₀ long before its time, and the afterglow is out.

Does each meeting succeed? No. The three states of one triplet and the three of the other can be combined in nine ways, and only one of the nine has the total spin zero. So one expects one meeting in nine to work [@dalfen2022]. For a triplet that waits for milliseconds this is no comfort, for in this time it is met thousands of times.

::: remark
*Not every meeting takes the energy.* Oxygen can also help a triplet home without taking the energy. The two spins of the oxygen then only open the door, and the energy ends as heat. How often this happens, and what happens to the glow from S₁, is counted in Chapter 6. The rule of this section, one in nine, is a first estimate and not a law.
:::

## Draw up the account {#sec:aft-account}

Can every triplet do this? It must have at least the 94.3 kJ/mol that oxygen asks for.

::: example ex:aft-oxygen (Has it enough?)
*The question.* A molecule has its T₁ at 180 kJ/mol. Singlet oxygen lies at 7882.4 cm⁻¹ above ordinary oxygen [@huberherzberg2026]. Can the molecule excite it? What becomes of the rest? And which light would singlet oxygen give by itself?

*Work.* One cm⁻¹ is 0.0119627 kJ/mol. So oxygen asks for $7882.4 \times 0.0119627 = 94.3$ kJ/mol. The triplet has 180. The rest, $180 - 94.3 = 85.7$ kJ/mol, becomes shaking of the two molecules, and then heat.

A mole of photons with 94.3 kJ has the wavelength
$$ \lambda = \frac{\qty{119627}{}\ \mathrm{kJ\,nm/mol}}{\qty{94.3}{}\ \mathrm{kJ/mol}} = 1269\ \mathrm{nm} . $$

*Look back.* This is in the infrared, and no eye sees it. Most of the singlet oxygen in a liquid gives no light at all. But the few photons at 1270 nm are its signature, and chemists use them to prove that it was there.
:::

::: figure fig:aft-where-94 {fig=p9-04-where-94-kilojoules-go width=1}
The account of @ex:aft-oxygen. The triplet pays 180 kJ/mol. Oxygen takes 94.3 of it into its electrons, and 85.7 become heat at once. Later the singlet oxygen pays its 94.3 as well, in most cases as heat, or in a reaction.
:::

## What it does next {#sec:aft-next}

Singlet oxygen does not live long in a liquid. In water it has about three microseconds, in the gas much more [@dalfen2022; @wikipediasingletoxygen2026]. In this time it meets many molecules. If one of them has a double bond of the right kind, the two can react, for now a pair of electrons meets a pair, and no spin is in the way.

You have seen the result. A coloured cloth fades in the sun, a plastic chair becomes brittle, and light is one of the reasons why oil in a clear bottle spoils. In each of them a molecule has taken up light, has become a triplet and has handed the energy on to the oxygen. A green leaf has the same trouble, since its chlorophyll can form triplets too. The leaf keeps orange carotenoids close to the chlorophyll, and they take the energy away from both, from the chlorophyll and from the singlet oxygen [@wikipediasingletoxygen2026]. Chapter 14 comes back to this.

Here we stop. How chemists use singlet oxygen on purpose belongs to Chapter 13, and this book does not treat its use in medicine.
