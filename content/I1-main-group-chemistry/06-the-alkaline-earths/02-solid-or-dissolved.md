---
title: Solid or dissolved
---

A patient drinks a cup with barium in it and goes home well. Most other barium salts must never come near a mouth. Take barium sulfate and barium carbonate. Both are white, both contain the same ion, and both have two charges on each side. The whole difference is how much of it goes into the water. So what decides that?

## Two giants and a small rest {#sec:ear-two-giants}

You know the two ways down from the free ions (@sec:cyc-into-water). One leads into the crystal and one into the water. @fig:ear-two-large has both for calcium fluoride.

::: figure fig:ear-two-large {fig=i1-06-two-large-one-small width=1}
Two ways down for the free ions of $\ce{CaF2}$, to scale. The crystal pays 2634.7 kJ/mol and the water 2623.2. The rest at the bottom is drawn large in the circle. Data: [@wagman1982].
:::

Each way is about 2630 kJ/mol long. The difference is 11.5, less than half a percent. Everything that you see in the glass hangs on this rest.

It is like weighing a captain by weighing the ship with him and without him. An error of one percent in a lattice, and the answer is worthless. Therefore you will not compute a solubility from the sizes of two ions. But you can do something better. You can ask how the rest *changes* when you go from one metal to the next. Then most of the ship drops out.

## Down the group on two roads {#sec:ear-two-roads}

Here is what the tables say. The solubility product, from @law:sto-ksp, is large for a salt that dissolves well.

::: figure fig:ear-two-roads {fig=i1-06-two-roads-cross width=1}
The solubility products of the sulfates and the fluorides of four metals, on a scale of powers of ten. One road goes down by fifteen powers, the other goes up by three. Computed from the Gibbs energies of [@wagman1982].
:::

@fig:ear-two-roads has two roads, and they cross. Magnesium sulfate dissolves well and magnesium fluoride hardly at all. With barium it is the other way round: the fluoride is the one that dissolves better.

::: example ex:ear-two-roads (Which rest goes which way?)
Water pays *less* for a large ion. From $\ce{Mg^2+}$ to $\ce{Ba^2+}$ it pays 617 kJ/mol less, and it does so for every salt, since the anion is the same at both ends. The crystal pays less too. How much less depends on the anion. Take both from the table:

| | Crystal pays less by | Water pays less by | Rest in favour of |
| -------------- | ------- | ------- | -------------------- |
| Sulfate, $\ce{SO4^2-}$ | 500 | 617 | the crystal, 117 |
| Carbonate, $\ce{CO3^2-}$ | 568 | 617 | the crystal, 49 |
| Fluoride, $\ce{F-}$ | 604 | 617 | the crystal, 13 |
| Hydroxide, $\ce{OH-}$ | 668 | 617 | the water, 51 |

Now the entropy. The small magnesium ion holds the water around it in strict order, and the barium ion does so far less. That is worth 32 kJ/mol in favour of the water, for each of the first three rows within 2. So in Gibbs energy the rest is 85.6 for the crystal with sulfate, and 19.4 for the *water* with fluoride.

A step of 5.71 kJ/mol is one power of ten at 25 °C. So the sulfate loses 15 powers, and the fluoride gains more than 3. These are the two roads of @fig:ear-two-roads.
:::

Fluoride is the close case. Crystal and water nearly cancel, and the order of the water decides. We say this so plainly because many books give the whole credit to the lattice.

## Small likes small {#sec:ear-size-match}

Why does the crystal of a sulfate lose less than the water does? Look at @fig:ear-size-match.

::: figure fig:ear-size-match {fig=i1-06-size-match width=1 interactive=match-the-ions}
A small anion and a large one beside a small and a large metal ion. With the small anion the distance grows by 29 percent, and with the large one by 20. On the website you change both sizes and watch the two bars.
:::

The pull in a crystal goes with one over the distance, and the distance is the *sum* of two sizes. If the anion is small, the metal ion makes up much of this sum. A larger metal then costs the crystal dearly. If the anion is large, the sum is long anyway, and a larger metal adds a smaller part to it. So the crystal still loses, about 500 of our kilojoules, but less than the 617 of the water. Think of two people who hold hands. Whether the second one has long or short arms matters less when the first one has arms of two metres.

Water does not care about the anion at all in this comparison. It loses its 617 in every case. So everything depends on whether the crystal loses more than this or less.

::: model mod:ear-size-match (The rule of matching sizes) {lean="none: a rule of thumb from measured salts, not a law"}
Compare salts of one group with the same anion, on the way down.

- *With a large anion* the salts dissolve *less* and less: sulfate, and still more so the larger ones.
- *With a small anion* they dissolve *better* and better: fluoride and hydroxide.
- *With an anion in between* the order can turn round on the way: carbonate.

In one phrase: ions of like size make the more stubborn crystal, and ions of unlike size part more easily.
:::

Keep the limits of the rule in sight. It compares salts with the *same* charges. It says nothing about the first member of a row, only about the direction. And carbonate shows a turn that no rule of thumb foretells: strontium carbonate has $5.6\times10^{-10}$ and barium carbonate $2.6\times10^{-9}$, so the last one dissolves better again.

## A drink with barium in it {#sec:ear-barium-meal}

Now to the cup of the prediction. Bones stop X-rays and soft parts let them pass, so a stomach leaves no shadow. A heavy atom stops them well, and barium has 56 electrons. A cup of barium sulfate paints the inside of the gut for the picture in @fig:ear-barium-meal. An adult gets between 87 and 435 g of it [@dailymedbarium2017].

::: figure fig:ear-barium-meal {fig=i1-06-barium-meal width=0.62}
An X-ray picture of a small bowel with barium sulfate in it. The white loops are the salt and not the bowel itself. Photograph: see the list of pictures.
:::

::: example ex:ear-barium-meal (How much barium is in the water?)
For $\ce{BaSO4}$ the table gives $K_\mathrm{sp} = 1.1\times10^{-10}$. One barium ion goes with one sulfate ion, so in pure water
$$ [\ce{Ba^2+}] = \sqrt{1.1\times10^{-10}} = \qty{1.0e-5}{mol/L}. $$
With 137.3 g/mol these are 1.4 mg of barium in a litre. It does not matter if there are 87 or 435 g at the bottom of the cup. A full litre holds the same 1.4 mg.

Compare this with drinking water. The law of the United States allows 2 mg of barium in a litre, and the reason it gives is the blood pressure [@epadrinkingwater2026].
:::

So the third guess was right. The dose in the *cup* is large, and the dose in the *body* is tiny, for the crystal lets nothing go. It is not the weight of the salt. If a wall of the gut has a hole, doctors do not use it, because then the solid itself could get where it does not belong [@dailymedbarium2017].

And barium carbonate? Its solubility product is only 24 times larger. But the stomach is full of acid, and acid takes the carbonate away. You know this leak from the limestone in P2 (@sec:sto-leak). The crystal then gives up all its barium. Sulfate hardly takes a proton, so there is no leak. "Insoluble in water" is not yet "insoluble in you".

## The school table, with reasons {#sec:ear-school-table}

You learned rules of solubility once, by heart. @fig:ear-table-explained gives them back with a reason in the last column.

::: figure fig:ear-table-explained {fig=i1-06-solubility-table-explained width=1}
Five rows of the old school table, and why each one holds. The last column names the giant that wins.
:::

The most important reason is in the first two rows. A single charge on one side makes both giants smaller, and the freedom that the ions gain can cover what is left. With two charges on both sides each pair of ions pulls four times as hard (@mod:cyc-kapustinskii), and the water around such ions is in stricter order. So most salts with two and two are stones.

::: misconception mis:ear-one-trend (One direction for all salts)
"Solubility gets less down a group." You find this sentence in many notebooks, and for the sulfates it is right. We looked for a study that counts how often learners use it for every salt, and we found none.

@fig:ear-one-trend sets the sentence beside the measured values. Before you foretell a direction, ask about the anion, as in @sec:ear-two-roads. Is it large or small?
:::

::: figure fig:ear-one-trend {fig=i1-06-misconception-one-trend width=1}
Left, the wrong picture: one arrow for all salts. Right, the measured roads of the hydroxides and the sulfates from magnesium to barium. The table has no value for strontium hydroxide, so its road has three points. Data: [@wagman1982].
:::

::: misconception mis:ear-with-water (Dissolving makes no oxide)
"Water reacts with the salt, and an oxide of the metal is made." In interviews with 37 students of a first university course, about two in five said for each of four salts that the water reacts with it [@naah2012]. In Sri Lanka, too, the balance of a solid with its ions gave trouble to many of 665 students in school [@mohideen2012].

Let the water dry away from a solution of calcium sulfate. What comes back is calcium sulfate, as @lab:ear-white-rings shows you with the salts of your own water. An oxide of calcium would turn the water strongly alkaline. To make one from limestone you need a fire, and that is the next section.
:::

::: figure fig:ear-which-falls {fig=i1-06-check-which-falls width=0.9}
For the check: four pairs of clear solutions that meet on paper. The solubility products stand beside the glasses.
:::

::: check chk:solid-or-dissolved
1. In @fig:ear-which-falls two clear solutions meet in each glass, and all ions have 0.010 mol/L after the mixing. In which glasses does a solid fall?
2. The crystal of $\ce{SrF2}$ pays 2496 kJ/mol. Suppose an estimate is 1 percent too high. By how many powers of ten is the solubility product wrong then?
3. Iodate, $\ce{IO3-}$, is a large anion. Do the iodates of group 2 dissolve better or worse on the way down?
4. Why does the size of the anion not appear in the 617 kJ/mol of the water?
:::

You can say now why the stones of this group are stones. But water is not the only way to take a stone apart. The oldest one is fire.
