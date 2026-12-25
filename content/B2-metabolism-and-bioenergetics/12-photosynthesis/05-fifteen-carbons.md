---
title: Fifteen Carbons
---

We leave the wall and go into the stroma. Here stand the full carriers, ATP and NADPH. No light is needed any more. The question is now one of carbon: how do you turn a gas with one carbon atom into a sugar?

You could try to put six CO₂ together. No enzyme does this. The leaf has a better idea. It hangs each CO₂ on something that is there already.

## One carbon is caught {#sec:psn-rubisco}

Hanging CO₂ on a carbon chain is called **carbon fixation**. The something is a sugar with five carbon atoms and a phosphate at each end, ribulose 1,5-bisphosphate. We call it "the five". The enzyme has a long name with a short form, RuBisCO.

::: figure fig:psn-rubisco {fig=b2-12-rubisco-adds-co2 width=1}
How one carbon is caught. The enzyme pulls one H⁺ off, and a double bond with two OH stands between C2 and C3. Its electron pair goes to the carbon atom of CO₂. Then water cuts the chain, and there are two pieces with three carbon atoms. The ring marks the carbon atom of CO₂.
:::

In @fig:psn-rubisco there is nothing that you do not know from the chemistry of the C=O group. A double bond with an O⁻ or an OH beside it is rich in electrons. The carbon atom of CO₂ is poor. They join. The product has six carbon atoms, and it falls apart at once. Water cuts it in the middle, and out come two molecules of 3-phosphoglycerate, a "three". You met this one in Chapter 5. It is a station of glycolysis.

$$ \text{five carbons} + \text{one carbon} \longrightarrow 2 \times \text{three carbons} $$

This step goes downhill by itself. Its standard Gibbs energy is $-\qty{52}{kJ/mol}$ [@johnson2016photosynthesis]. No ATP and no NADPH take part. The price has been paid before, when the five was made.

But RuBisCO is slow. One active site catches only about three CO₂ in a second [@johnson2016photosynthesis]. Many enzymes do a thousand turns in this time. So a leaf needs a great amount of it.

::: example ex:psn-leaf (One square metre)
*The question.* A leaf in good light takes up 20 µmol of CO₂ on a square metre in a second. How much glucose is this in an hour? How many sites of RuBisCO does it need, and how much protein is that?

*The glucose.* In an hour it is $20\times10^{-6} \times 3600 = \qty{0.072}{mol}$ of CO₂. Six of them make one glucose, so 0.012 mol, or 2.2 g.

*The sites.* Each site does three turns in a second. So there must be $20/3 = 6.7$ µmol of sites.

*The protein.* There is one site for each 70 kg/mol of protein. $6.7\times10^{-6} \times 70\,000 = \qty{0.47}{g}$ on a square metre.

*Look back.* This is the smallest amount, if every site is busy all the time. A real leaf has several times as much. Together the RuBisCO of the world has been estimated at 0.7 billion tonnes, about 3 percent of the mass of all leaves. In the mean over day and night and all seasons one site on land does only 0.03 turns in a second, a hundredth of what it can do [@baron2019].
:::

## The mountain backwards {#sec:psn-reduction}

A three with a COO⁻ at its end is an acid and not a sugar. The carbon atom needs two more electrons. Here the light workshop comes in (@fig:psn-down-to-sugar). An ATP puts a phosphate on the COO⁻. Then NADPH gives two electrons and one H⁺, and the phosphate goes. Now there is a CHO at the end.

::: figure fig:psn-down-to-sugar {fig=b2-12-down-to-sugar width=1}
From acid to sugar in two steps. The first one costs ATP, and the second one costs NADPH. You read the same two steps from right to left in Chapter 5.
:::

The product is glyceraldehyde 3-phosphate, a small sugar with three carbon atoms. In glycolysis exactly this step gave NADH and then ATP. Here the leaf walks the same way backwards. It works because the stroma is full of ATP and NADPH, and not because the enzyme is another one in kind. A path goes where the levels push it.

Count for three CO₂. Three fives catch three CO₂ and give six threes. Each of them costs one ATP and one NADPH. Six ATP and six NADPH.

## Five times three is three times five {#sec:psn-five-threes}

Now we have six threes, 18 carbon atoms. Three of them came from the air. So one of the six threes is the gain, and it may leave. The other five must become three fives again, or the round stops after one turn. That is a puzzle for a child: 15 squares lie in five strips of three. Make three strips of five.

::: definition def:psn-calvin-cycle (Calvin cycle) {lean="none: a definition"}
The **Calvin cycle** is the path that makes sugar from CO₂ with ATP and NADPH. It has three parts. CO₂ is caught on a sugar with five carbon atoms, the acid that comes out is turned into a small sugar, and five of six small sugars become the sugar with five carbon atoms again.
:::

The enzymes have two rules. One enzyme joins two pieces and makes a longer one. Another one takes *two* carbon atoms from the end of a long piece and puts them on another piece. No enzyme here moves a single carbon. And no piece shorter than three is ever left over. Try it with paper in @lab:psn-strips-of-carbon before you look at @fig:psn-dealing.

::: figure fig:psn-dealing {fig=b2-12-five-threes-three-fives width=1}
How 15 carbon atoms are dealt anew. Two threes make a six. The six gives two carbon atoms to a three, and there is a four and the first five. The four and a three make a seven. The seven gives two to the last three, and there are the second and the third five.
:::

The three new fives have only one phosphate each. Three ATP put on the second ones. Now they are ready to catch CO₂ again.

::: example ex:psn-books (The books of one round)
*Carbon.* In: 3 CO₂. The 15 carbon atoms of the fives come back as 15. Out: one sugar with three carbon atoms.

*Electrons.* 6 NADPH bring 12 electrons. Three carbon atoms go from CO₂ to the stage of CH₂O, and each of them takes four. $3 \times 4 = 12$.

*Phosphate.* 9 ATP are cut. 8 of the 9 phosphates come off free, and one leaves with the sugar.

$$ 3\,\ce{CO2} + 9\,\text{ATP} + 6\,\text{NADPH} \longrightarrow \text{one three} + 9\,\text{ADP} + 8\,\text{P}_\mathrm{i} + 6\,\text{NADP}^+ $$ {#eq:psn-carbon-books}

(H⁺ and water are left out here. With them the equation has 6 H⁺ on the left and 3 H₂O on the right [@wikipediacalvincycle2026].)

*For one CO₂.* 3 ATP and 2 NADPH. This is the ratio that we needed in @ex:psn-atp-of-light.

*Look back.* The gain of a whole round of 18 carbon atoms is three of them. A cycle carries more than it earns.
:::

How do we know this round? In the years around 1950 Melvin Calvin, Andrew Benson and James Bassham gave green algae CO₂ with radioactive ¹⁴C (@def:dec-radioactive-decay). After a time they stopped everything and looked where the mark was [@wikipediacalvincycle2026]. The shorter they waited, the fewer substances had it. After a few seconds most of it was in one place: in 3-phosphoglycerate, the three of @fig:psn-rubisco. In 1961 Calvin got the Nobel Prize for it.

What becomes of the three that leaves? The cell makes from it what it needs. Two of them join to a six, and this becomes table sugar for the way through the plant, or starch for the night, or cellulose for a new piece of wood. The tonne of our tree went through this one door.

::: check chk:psn-round (Six rounds)
The table of @fig:psn-check-round belongs to *one glucose*, that is, to six CO₂. Four numbers are missing. Fill them in.

::: figure fig:psn-check-round {fig=b2-12-check-round width=1}
The books of one glucose.
:::
:::

## How good is a leaf? {#sec:psn-best-case}

::: example ex:psn-best-case (The best a leaf can do)
*The question.* Which share of the energy of red photons can be in the sugar in the end?

*Out.* To turn one mole of CO₂ and H₂O into CH₂O and O₂ costs 479 kJ of Gibbs energy [@johnson2016photosynthesis].

*In.* Eight photons of 680 nm, $8 \times 176 = \qty{1407}{kJ}$.

*The ratio.* $479/1407 = 0.34$, or 34 percent.

*With the ring road.* Nine photons are 1583 kJ, and it is 30 percent.

*Look back.* For a machine that works at room temperature with things that it built itself, this is a great deal. But it holds only for red photons that are all taken up.
:::

Whole sunlight is not red photons. About half of its energy lies outside the band that a leaf can use. Of the rest some goes through or is thrown back, blue photons bring too much, and the plant has to breathe. In the end about 5 percent of the energy is left at best [@wikipediaphotosyntheticefficiency2026]. Crops on a field reach 1 to 2 percent, and most plants less than that. You will do this sum in @exr:psn-five-losses.

## Why "dark reactions" is a bad name {#sec:psn-dark-name}

Old books call the carbon workshop the *dark reactions*. The name means only that no photon goes in. But many people read it as "reactions of the night". At night there is no fresh NADPH and little ATP in the stroma, and the round stops within minutes. And the leaf does more than wait. Several enzymes of the round are switched *off* in the dark, by the state of the stroma: in the light it has less H⁺, more magnesium, and sulfur groups that are reduced. So the carbon workshop works by day. It is dark only in the sense that it cannot see.
