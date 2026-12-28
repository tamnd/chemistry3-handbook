---
title: Four Electrons for Oxygen
---

## A guest who is hard to please {#sec:rsp-slow-start}

The air is full of oxygen, and yet the books in your shelf do not burn. Oxygen takes electrons, that is true: +0.82 V is the lowest rung of our ladder. But how does it take them? Look at the books of the way in halves.

$$ \ce{O2 + 2 e- + 2 H+ -> H2O2}, \qquad E^{\circ\prime} = +\qty{0.30}{}\ \mathrm{V} $$ {#eq:rsp-peroxide}

$$ \ce{H2O2 + 2 e- + 2 H+ -> 2 H2O}, \qquad E^{\circ\prime} = +\qty{1.34}{}\ \mathrm{V} $$ {#eq:rsp-peroxide-water}

The first value is in our table [@wikipediahalfreactions2026]. Where does the second one come from? You can compute it. Four electrons at 0.82 V must be worth as much as two at 0.30 V and two more at $x$. So $4 \times 0.82 = 2 \times 0.30 + 2x$, and $x = 1.34$ V.

::: example ex:rsp-two-halves (The poor half and the rich half)
Cytochrome *c* stands at +0.25 V. What are the four electrons worth, pair by pair?

*Solution.* The first pair falls $0.30 - 0.25 = 0.05$ V. It is worth $2 \times 96.485 \times 0.05 = 9.6$ kJ for a mole of $\ce{O2}$. The second pair falls $1.34 - 0.25 = 1.09$ V and is worth 210 kJ.

*Check.* The sum is 220 kJ for a mole of $\ce{O2}$. Four electrons at one go give $4 \times 96.485 \times 0.57 = 220$ kJ. It agrees. (It is also the number for two electrons from NADH to oxygen. That is chance: twice the electrons, half the fall.)
:::

So nearly all the worth sits in the *second* half. A machine that let go after two electrons would throw away 210 of 220 kJ. And the first electron of all is worse still: to put a single electron on $\ce{O2}$ goes uphill [@shimada2023]. Oxygen is a guest who refuses the first bite and then eats the whole table.

This is why your books do not burn, by the way. The start is hard. Most substances have their electrons in pairs, and a single electron finds no welcome.

## The closed pocket {#sec:rsp-closed-pocket}

What would *you* do as a machine? You collect everything first. You let $\ce{O2}$ in only when enough electrons are ready, and then you give them at once.

Complex IV has four places for electrons: a pair of copper atoms that share one, a first haem, a second haem, and a single copper atom beside it. Each place holds one electron [@shimada2023]. The second haem has a free seat, unlike cytochrome *c*. Its iron and the single copper atom look at each other, 4.99 Å apart [@tsukihara2003]. Between them is the pocket.

::: figure fig:rsp-four-at-once {fig=b2-10-four-at-once width=1}
The pocket of Complex IV, with the books. Two electrons are ready when $\ce{O2}$ comes in, and four are given nearly at once. Then the empty places are filled again, one after the other. The drawing says which electrons are where, and not how the atoms move.
:::

@fig:rsp-four-at-once has the round in three pictures.

1. **Ready.** The iron and the copper of the pocket are both loaded. Only now does $\ce{O2}$ bind.
2. **Given.** The next state that people have seen has no bond between the two oxygen atoms any more. $\ce{O2}$ has got all four electrons. The iron gave two and the copper one. The fourth probably came from an amino acid of the pocket, a tyrosine, but the review says that this is not proved [@shimada2023].
3. **Filled again.** Four cytochromes *c* come, one after the other. Each brings an electron. For each of them one H⁺ goes from inside to the pocket, and another one is pumped out. Two molecules of water leave.

Do you see the trick? The $\ce{O2}$ sees four electrons at one go. Cytochrome *c* sees a machine that takes one at a time. The pocket translates between them, as a flavin does between two and one (@sec:nad-flavin).

The books of this machine are

$$ 4\,\text{cyt}\,c\,(\ce{Fe^2+}) + \ce{O2} + 8\,\ce{H+}_\text{inside} \longrightarrow 4\,\text{cyt}\,c\,(\ce{Fe^3+}) + 2\,\ce{H2O} + 4\,\ce{H+}_\text{outside} . $$ {#eq:rsp-four}

Of the eight H⁺ from inside, four end in water and four go through the wall [@wikipediaoxidase2026].

## One electron too early {#sec:rsp-superoxide}

And if one electron goes astray? The road is long, and on it stand many carriers that have a single electron to give. Now and then an $\ce{O2}$ bumps into one of them in the wrong place, and an electron jumps over:

$$ \ce{O2 + e- -> O2^{.-}} . $$

The product has an old name, *superoxide*. You met it in a salt (@def:alm-superoxide). It has an electron without a partner, so it is a radical (@def:rad-radical). This word is chemistry and no alarm. It says how the electrons are counted.

::: figure fig:rsp-one-too-early {fig=b2-10-one-electron-too-early width=1}
One electron in the wrong place, and two enzymes that clean up. No carrier is needed for it: two of the same kind share their electrons.
:::

Cells have two enzymes for this case (@fig:rsp-one-too-early). *Superoxide dismutase* lets two superoxides settle it between themselves [@wikipediasod2026]:

$$ \ce{2 O2^{.-} + 2 H+ -> O2 + H2O2} . $$

*Catalase* does the same with the peroxide [@wikipediacatalase2026]:

$$ \ce{2 H2O2 -> 2 H2O + O2} . $$

Nobody gets work out of it. The electrons have fallen past the machines, and their worth is heat.

### A number that ran away {#sec:rsp-runaway-number}

How often does this happen? For many years one could read: "One to two percent of the oxygen that you breathe becomes superoxide." The number has a source. It was measured on mitochondria outside a cell, under special conditions that make much of it. It was never meant for a living body. All the same it went from paper to paper. A review of 2009 says so in plain words, and it gives other values: 0.12 and 0.15 percent for mitochondria outside a cell with ordinary fuels [@murphy2009].

Are the small numbers the right ones for you, then? No! They are mitochondria in a glass, too. What the review teaches is something else. A number belongs to an experiment, and it does not travel well without it. How much it is in a living person nobody can say well.

::: check chk:rsp-oxygen
@fig:rsp-check-oxygen has five lines of books for oxygen. Atoms, electrons and charge must agree on both sides.

1. Which line does not close?
2. What is missing in it?
3. Which line is the work of Complex IV?
:::

::: figure fig:rsp-check-oxygen {fig=b2-10-check-oxygen width=1}
For @chk:rsp-oxygen. One of the five lines does not close.
:::
