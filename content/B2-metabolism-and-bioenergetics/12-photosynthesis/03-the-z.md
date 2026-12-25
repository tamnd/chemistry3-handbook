---
title: The Letter Z
---

Now we do for the leaf what Chapter 10 did for the breath. We take the ladder of potentials and look where each carrier stands. High up are the carriers that like to give electrons away. Down at the bottom are those that hold them fast. An electron goes *down* by itself and gives Gibbs energy. It goes *up* only if somebody pays.

## How far is it? {#sec:psn-uphill}

::: example ex:psn-uphill (From water to NADPH)
*The question.* How much Gibbs energy does it take to bring the electrons of two molecules of water to NADP⁺? And can one photon for each electron pay for it?

*The ladder.* The pair O₂ and H₂O stands at $+\qty{0.82}{V}$, and the pair NADP⁺ and NADPH at $-\qty{0.32}{V}$, both at pH 7 [@johnson2016photosynthesis]. The way up is 1.14 V.

*The price.* One mole of electrons costs $96.5 \times 1.14 = \qty{110}{kJ}$. One O₂ frees four electrons, so it is 440 kJ for a mole of O₂.

*The purse.* One photon of 680 nm for each electron brings 176 kJ. This is more than 110 kJ. Two photons bring 352 kJ.

*Look back.* By the books one photon would be enough. But a leaf uses two. Why does it pay double?
:::

The answer is in the last section. A photon can lift by 1.8 V only if nothing gets lost. But the charges must be parted quickly, and this costs. The hole that is left must pull electrons out of water, and for this it must be much hungrier than oxygen. The carrier at the top must be able to give its electrons to NADP⁺, and for this it must stand above it. And on the way some H⁺ must be moved, or there is no ATP. One red photon cannot pay for all of that. Two can.

## Two lifts and two falls {#sec:psn-two-lifts}

::: definition def:psn-z-scheme (Z-scheme) {lean="none: a definition"}
The **Z-scheme** is the way of the electrons from water to NADPH, drawn on the ladder of potentials. It has two lifts by light, at photosystem II and at photosystem I, and between them a fall. Turned on its side it looks like the letter Z.
:::

::: figure fig:psn-letter-z {fig=b2-12-letter-z interactive=ride-the-z width=1}
**Send one electron from water to NADPH.** Two lifts and two falls. The filled marks are measured or computed from measured values. The open mark of plastoquinone is set between its neighbours by us, because we have read no value for it.
:::

Follow one electron in @fig:psn-letter-z.

*It leaves water.* The hole in P680 stands at about $+\qty{1.25}{V}$ [@shevela2023]. Nothing else in a living cell is as hungry for electrons. The one from water, at $+\qty{0.82}{V}$, falls into it. (How four of them get out of two water molecules without an accident is the subject of @sec:psn-cluster.)

*The first lift.* A photon comes from the antenna. The electron goes up by 1.82 V, to about $-\qty{0.6}{V}$.

*The first fall.* It goes from the chlorophyll without magnesium to *plastoquinone*. This is a small ring with a long fatty tail that swims in the wall. You know its brother, the quinone of Chapter 10. It takes two electrons and two H⁺, and both H⁺ come from the outer side. Then it swims to a protein that you also know, the brother of complex III. There it gives the electrons away, and its H⁺ go off *into the sac*. The electrons go on to *plastocyanin*, a small blue protein with a copper ion, at $+\qty{0.37}{V}$ [@wikipediaplastocyanin2026].

*The second lift.* Photosystem I has lost an electron too, and plastocyanin fills the hole. A second photon lifts the electron to about $-\qty{1.2}{V}$ [@wikipediap7002026]. This is the highest place in the chapter. In living nature there is hardly a stronger giver.

*The second fall.* It goes to *ferredoxin*, a small protein with iron and sulfur, at about $-\qty{0.42}{V}$ [@wikipediaferredoxin2026]. An enzyme takes the electrons from two of them and puts them on one NADP⁺, with one H⁺ from the outside. The electron has arrived.

Look at the two holes, and you see why there must be two photosystems. The first one is good at the bottom: it can pull electrons out of water. But after the quick steps that part the charges its electron stands too low to reach NADP⁺. The second one is good at the top and would be much too weak for water. No single pigment does both.

## The books of the light {#sec:psn-books-of-light}

One O₂ gives four electrons. Each of them is lifted twice. So the leaf needs *eight* photons at least:

$$ 2\,\text{H₂O} + 2\,\text{NADP⁺} \xrightarrow{\ 8\,h\nu\ } \text{O₂} + 2\,\text{NADPH} + 2\,\text{H⁺} . $$ {#eq:psn-light-books}

This is the answer to the question of the first pages. If you wrote one, you may have thought that one photon makes one O₂. If you wrote four, you counted the electrons and forgot the second lift.

Now the H⁺. Four of them stay in the sac when two water molecules are taken apart. And the four electrons go through the protein in the middle of the Z. It lifts two H⁺ for each electron with the same trick as complex III, by sending half of the electrons round a second time. This makes eight. Together 12 H⁺ are more in the sac for each O₂.

| For one O₂ | Number |
| --- | --- |
| Photons | 8 |
| Electrons | 4 |
| H⁺ into the sac, from water | 4 |
| H⁺ into the sac, from the wall | 8 |
| NADPH | 2 |

In a leaf the wall is a closed sac inside the chloroplast. The H⁺ collect *inside* the sac, and the wheel stands in the wall with its head outside (@fig:psn-sacs). In many places the sacs lie on each other like coins in a roll. Photosystem II sits in these stacks. Photosystem I and the wheel sit where the wall is free, for they are too thick to fit in between [@johnson2016photosynthesis]. So the carriers must travel. It has one good side: photosystem I, which is the faster trap, cannot steal the light of the other one.

::: figure fig:psn-sacs {fig=b2-12-sacs-in-stacks width=1}
Where the stations stand. Electrons go along the wall, H⁺ collects in the sacs, and ATP is made outside, right where the carbon workshop needs it. Drawn.
:::

## A ring with fourteen teeth {#sec:psn-fourteen-teeth}

::: example ex:psn-atp-of-light (Is it enough for sugar?)
*The question.* How much ATP do 12 H⁺ make? The carbon workshop will ask for 3 ATP with 2 NADPH.

*The wheel.* A whole turn makes three ATP, as in Chapter 11. But the ring of a leaf has 14 teeth in place of eight, and each tooth takes one H⁺. One ATP costs $14/3 = 4.67$ H⁺.

*The sum.* $12/4.67 = 2.57$ ATP, together with 2 NADPH.

*Look back.* There are 0.43 ATP too few. In H⁺ this is easy to see. Three ATP need 14 H⁺, a whole turn, and we have 12. *Two H⁺ are missing.*
:::

Fourteen teeth look like a waste (@fig:psn-wheel). An animal gets an ATP for 2.7 H⁺ at the ring, and a leaf pays 4.7. But a low gear has a good side too. If ATP costs 50 kJ/mol, each H⁺ of the leaf has to bring only 10.7 kJ/mol, and each H⁺ of the animal 18.8 kJ/mol. In volts this is 0.11 V against 0.19 V. So the wheel of the leaf still turns when the force is weak, in the morning and under clouds. We say this as a consequence of the numbers. Whether the ring got its teeth for this reason, nobody can prove with a sum.

::: figure fig:psn-wheel {fig=b2-12-wheel-in-the-leaf width=1}
Two rings from above. One turn makes three ATP in both. The large ring needs more H⁺ for a turn, and each of them may be weaker.
:::

## The ring road {#sec:psn-ring-road}

Two H⁺ are missing. Where do they come from? Look at the top of the second lift. The electron does not have to go to NADP⁺. Ferredoxin can give it back to plastoquinone, and then it falls down once more, through the same protein, back to photosystem I (@fig:psn-ring-road). Such an electron makes no NADPH and no O₂. But each time round it takes two H⁺ into the sac, and it costs one photon.

::: figure fig:psn-ring-road {fig=b2-12-ring-road width=1}
The ring road. Only photosystem I takes part. No water is split and no NADPH is made, but H⁺ is lifted.
:::

So one electron on the ring road closes the gap: 14 H⁺, 3 ATP, 2 NADPH, and *nine* photons in place of eight. A leaf can turn this up and down, as it needs more ATP or more NADPH. How much of it runs in a real leaf is still debated, and there are other small ways that help. The count of nine is only the smallest one that closes the books.

::: check chk:psn-z (One light is missing)
A leaf gets light that lifts electrons only in photosystem I. @fig:psn-check-z shows four steps. Which of them still go on after a minute? Does O₂ come off? Does the leaf still make ATP?

::: figure fig:psn-check-z {fig=b2-12-check-z width=1}
The Z without its first lift.
:::
:::
