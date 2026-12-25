---
title: The Electrons Decide
---

Two ions stand out of the row by many powers of ten, Cr³⁺ and V²⁺. They have a charge of three and a charge of two. They have different sizes. What they share is the number three: three d electrons.

## Who pushes, and who keeps a door open {#sec:exg-push}

Go back to the five orbitals between six ligands (@sec:cfs-sorted). Two of them point at the ligands, the other three point between them.

::: figure fig:exg-push {fig=i2-12-electrons-that-push width=1}
Left, an electron in an orbital that points at the ligands. It stands where the pair of the ligand wants its room, and the bond gets longer and looser. Right, an orbital that points between them. If it is empty, a newcomer has a side on which no electron meets it. If it is taken, the newcomer is pushed back.
:::

Now think of the two ways in which a ligand can be exchanged. Either an old one has to loosen its bond, or a new one has to come close.

- An electron on the *upper* shelf loosens the bonds. That helps the old one to go.
- An *empty* place on the lower shelf lets a new one come near. That helps the newcomer.

If a complex has neither, it is stuck. All three lower orbitals must be taken, and both upper ones must be empty. Count which numbers of electrons do that.

::: law law:exg-inert-counts (The slow counts) {lean="none: a rule from many measured ions, with a reason in a model"}
A metal ion with six neighbours is slow in exchanging them if each of its three lower d orbitals holds at least one electron and both upper ones are empty. That is the case for d³, and for d⁴, d⁵ and d⁶ if the ion has low spin. All others with six neighbours are fast.
:::

This is the rule that Taube found in 1952, when he sorted all that was known by the number of electrons [@taube1952; @taube1983]. Here the d electrons explain not a colour and not a magnet, but a *speed*. Taube told his reason in the language of his time, with bonds and not with shelves. In 1952, he said later, he did not yet understand the field of the ligands [@taube1983]. The rule was right all the same.

::: figure fig:exg-table-inert {fig=i2-12-table-of-inert width=1}
The two shelves for d⁰ to d¹⁰, and which counts are slow. From d⁴ to d⁷ there are two fillings. The slow ones have a full row of three below and nothing above.
:::

Try it on the ions that you know. Copper(II), d⁹, has three electrons above: fast. Nickel(II), d⁸, two above: fast. Manganese(II), d⁵ with high spin, two above: fast. Vanadium(III), d², has a free place below: fast, if you call two thousandths of a second fast. Chromium(III), d³: slow. The green salt of 1893 has cobalt(III), d⁶ with low spin (@sec:spn-no-comparison): slow. And iron with six cyanide has low spin with d⁵ and with d⁶: slow, and strong as well.

Note the words *with six neighbours*. Nickel in $\ce{[Ni(CN)4]^2-}$ has d⁸ with low spin and four neighbours in a square. Above and below the square there is open space. A fifth ligand can sit down there before any of the four has gone, and it does: the complex goes through $\ce{[Ni(CN)5]^3-}$ [@monlien2002]. No rule about six neighbours can speak about it.

::: check chk:exg-labile-or-inert
@fig:exg-check-labile shows five ions with six neighbours each.

1. Which are inert after the rule?
2. For each of the labile ones say what helps: electrons above, or an empty place below?
3. The third ion has the same number of electrons as another one in the figure. Why is it faster or slower?
:::

::: figure fig:exg-check-labile {fig=i2-12-check-labile-or-inert width=1}
For @chk:exg-labile-or-inert.
:::

## What does it cost to lose a neighbour? {#sec:exg-loss}

A rule is good. A number is better. The field that sorts the shelves is made by the ligands (@def:cfs-crystal-field-splitting). If one of six ligands goes away, the shelves shift. For some counts the electrons get a better place, for others a worse one. Those that lose must pay on the way.

::: example ex:exg-loss-of-field (The loss on the way to five)
*The question.* Take one ligand off the top of an octahedron and leave the other five where they are, a pyramid on a square. How much do the electrons lose, in a model with charges?

*The levels.* In units of $\Delta/10$, the usual tables have, for six ligands, −4 for the three lower orbitals and +6 for the two upper ones. For five they are −4.57 twice, −0.86, +0.86 and +9.14. The computer of this chapter gets the same values by adding up single ligands.

*Chromium, d³.* With six: $3 \times (-4) = -12$. With five: $-4.57 - 4.57 - 0.86 = -10$. The loss is 2 units, that is $0.2\,\Delta$. With $\Delta = 17{,}400\ \mathrm{cm^{-1}}$ [@libretextscrystalfield2022] it is $3480\ \mathrm{cm^{-1}}$ or 42 kJ/mol.

*Iron(III), d⁵ with high spin.* One electron in each orbital. The sum is zero before and after. The loss is 0.

*The test.* So chromium's barrier should be about 42 kJ/mol higher than that of iron(III), which has the same charge and nearly the same size. The table of @sec:exg-clock has $105 - 60 = 45$.
:::

<!-- chb:allow N007 computed here in the model of the example -->

::: figure fig:exg-loss {fig=i2-12-loss-on-the-way width=1}
What the d electrons lose (up) or gain (down) in the model when one of six ligands goes. A model with charges and one choice in it, no measurement.
:::

This is a hit, and a hit makes one careless. So look at *all* ions before you believe it. We take the barrier of the ion with five single electrons as the zero, Mn²⁺ for the double and Fe³⁺ for the triple charges.

| Ion | d | Loss in the model, kJ/mol | Barrier above Mn²⁺ or Fe³⁺, kJ/mol | Verdict |
| --- | --- | --- | --- | --- |
| $\ce{Cr^3+}$ | 3 | +42 | +45 | good |
| $\ce{V^2+}$ | 3 | +30 | +31 | good |
| $\ce{Ni^2+}$ | 8 | +20 | +16 | good |
| $\ce{Fe^2+}$ | 6 | −7 | +4 | wrong sign |
| $\ce{Co^2+}$ | 7 | −13 | +5 | wrong sign |
| $\ce{V^3+}$ | 2 | −26 | −3 | right sign, far too much |
| $\ce{Cu^2+}$ | 9 | −47 | −14 | right sign, far too much |

<!-- chb:allow N007 computed here in the model, and from the constants of the table in the section before -->

The model finds the slow ones and fails for the fast ones. Can one say why? In part. The gain in the model is no wall that has to be climbed, it is a slope that helps, and an ion cannot gain on the way more than it has to climb for other reasons. For copper there is one more thing. Its six ligands do not sit at equal distances. Two of them are far away from the beginning, or one is missing altogether [@helmmerbach2019], so it has made half of the way before it starts.

::: pitfall
Do not count a model by its hits. Three good lines out of seven, and the three are those for which it was invented. It is fair to say: *the model explains why d³ and d⁸ stand out. It does not explain the rest.*
:::

And low-spin d⁶? There the loss is $0.4\,\Delta$, twice that of d³ and the largest of all. For cobalt(III) with six ammonia, $\Delta = 22{,}900\ \mathrm{cm^{-1}}$ [@libretextscrystalfield2022], this would be 110 kJ/mol. Now you know why low-spin cobalt(III) holds its ligands so long, a question that Chapter 6 left open. With rhodium and iridium the gap is still larger, and there water stays for years and centuries.

## The hump of nickel, again {#sec:exg-nickel}

::: figure fig:exg-nickel {fig=i2-12-nickel-humps-again width=1}
The barrier of the exchange of water from manganese(II) to copper(II), and $\log K_1$ for the first en on the same ions (@ex:stb-row, [@phreeqcminteq2024]). The two lines do not run in step.
:::

In Chapter 10 the constants grew from manganese to copper, step by step, and copper stood highest (@law:stb-irving-williams). Look at the times. They grow up to nickel, and at copper they fall to the shortest of all. Copper binds best and lets go fastest. That is one more point for the two axes, and this one you find without any marked atoms, in two tables side by side.

## One electron more {#sec:exg-one-electron}

::: figure fig:exg-chromium {fig=i2-12-chromium-two-and-three width=1}
Chromium(III) and chromium(II). The one has three electrons on the lower shelf. The other has one more, and it has to go up.
:::

Give chromium(III) one electron. It becomes chromium(II), d⁴ with high spin. One electron is on the upper shelf now, and the ion has become fast, by a factor of at least $5 \times 10^{13}$.

::: figure fig:exg-trick {fig=i2-12-trick-with-an-electron width=1}
How a slow ion is made fast. A chromium(II) ion lends an electron for a moment. The fast ion changes its ligands and gives the electron on.
:::

This opens a side door. A solution of a chromium(III) complex waits for days. But when a trace of chromium(II) is in it, electrons are passed from one ion to the next. Each chromium(III) ion is chromium(II) for a moment, changes its ligands in this moment, and gives the electron away. The chromium(II) is there again at the end. It is a catalyst (@def:cat-catalyst), and Taube tells in his lecture how he found it at work [@taube1983]. How an electron gets from one ion to the other is a story of its own. It brought him the prize, and I7 tells it.

**Look back.** Three taken, two empty: that is the picture to keep. Then ask of each ion whether an electron pushes from above or a door stands open below.
