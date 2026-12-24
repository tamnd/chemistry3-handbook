---
title: Two Prices
---

Now the electrons go shopping. It is only a picture. Electrons have no purse, and what we call a price is an energy. But with small whole numbers one sees at once how the matter is decided.

## Two shops {#sec:spn-two-shops}

::: figure fig:spn-two-shops {fig=i2-06-two-shops width=1}
Six electrons, three low and two high places. In shop A a step up costs 4 coins, in shop B 12. A pair costs 7 coins in both. Each shop has two ways to seat all six.
:::

Take shop A first. If the six spread out over all five places, two of them stand on the upper shelf, and one place below holds a pair. That is $2 \times 4 + 1 \times 7 = 15$ coins. If all six stay below, nobody climbs, but there are three pairs: $3 \times 7 = 21$ coins. Spreading out is cheaper.

In shop B the pairs cost the same 21 coins. But the climb has become expensive: $2 \times 12 + 1 \times 7 = 31$ coins. Staying below is cheaper.

So the third answer of the prediction is the right one. Nothing has changed at the electrons between the two shops. There are six in each, and they follow one rule in each: the lowest sum. The *price of the step* has turned the result over.

::: definition def:spn-high-low (High spin and low spin) {lean="none: names for two fillings"}
When the d electrons of an ion spread out over both shelves before they share the places below, it is in the **high spin** state. When they fill the lower shelf with pairs before any of them goes up, it is in the **low spin** state. A high-spin complex has more single electrons than a low-spin complex of the same ion.
:::

::: figure fig:spn-bill {fig=i2-06-pay-the-gap-or-the-pair width=1 interactive=pay-the-gap-or-the-pair}
What both ways cost for six electrons when a pair costs 7 coins and the price of a step goes up. In the moving figure you set the number of electrons and both prices.
:::

Where does the result change? In @fig:spn-bill the two lines cross at 7 coins, exactly where a step costs as much as a pair. That looks like an accident of our numbers. It is not, and one can show it.

::: derivation der:spn-count-the-price (Why the border lies where the gap equals the price) {lean="none: a count of four fillings, done by hand"}
*Step 1: count both fillings.* For four to seven electrons, count the electrons on the upper shelf and the pairs. @fig:spn-four-to-seven has the drawings.

| Electrons | Spread out: up, pairs | Together below: up, pairs | Steps saved | Pairs made |
| --- | --- | --- | --- | --- |
| 4 | 1, 0 | 0, 1 | 1 | 1 |
| 5 | 2, 0 | 0, 2 | 2 | 2 |
| 6 | 2, 1 | 0, 3 | 2 | 2 |
| 7 | 2, 2 | 1, 3 | 1 | 1 |

*Step 2: compare the last two columns.* They are equal in each line. This must be so. An electron that comes down finds each place below taken already by one electron. So it makes exactly one pair.

*Step 3: write the difference.* Let $m$ electrons come down. Each saves one gap $\Delta_\mathrm{o}$ and costs the price $P$ of one pair. So
$$E_\text{low} - E_\text{high} = m\,(P - \Delta_\mathrm{o}).$$

*Step 4: read the sign.* The number $m$ is positive, so the sign hangs on the bracket only. If $\Delta_\mathrm{o} < P$, the high-spin filling is cheaper. If $\Delta_\mathrm{o} > P$, the low-spin filling is cheaper.
:::

This is the main sentence of the chapter, and it needs no rule about who is filled first: *compare the gap with the price of a pair.* You will find the same comparison in the table of rules of many books [@libretextscrystalfield2022].

## Four to seven {#sec:spn-four-to-seven}

::: figure fig:spn-four-to-seven {fig=i2-06-four-to-seven width=1}
The two fillings for four, five, six and seven d electrons. The number beside each filling counts the single electrons.
:::

Go along the row in @fig:spn-four-to-seven once with a finger. High spin gives 4, 5, 4 and 3 single electrons. Low spin gives 2, 1, 0 and 1. For each of the four ions the two numbers differ, so for each of them a balance and a magnet can tell which filling is there.

And the other ions, with one to three electrons and with eight to ten?

::: figure fig:spn-no-choice {fig=i2-06-no-choice-for-three-and-eight width=1}
Three and eight electrons, seated by each of the two ways. The results are the same.
:::

Three electrons find three low places. They sit one by one, and nobody has a reason to go up. Eight electrons fill the three low places with pairs, whatever they do, and the last two go to the two upper places. No choice, no question. Chromium(III) has three single electrons with any six ligands, and nickel(II) has two. A larger gap changes the colour of these ions and not their magnetism.

::: figure fig:spn-error-lower-first {fig=i2-06-error-always-lower-first width=1}
"First fill the lower shelf": the rule gives three pairs for iron(II) in water. The balance does not agree. How a moment comes from the balance stands in @sec:spn-staircase.
:::

Many of us have learned a rule for boxes at some time, "fill from below", and we use it too soon. @fig:spn-error-lower-first shows what happens. In the ion $\ce{[Fe(H2O)6]^2+}$ a filling from below gives no single electron, so the green salt should be pushed out of the field. But it is the salt that sank by one gram. The other rule, "always one by one", fails just as badly for the yellow salt. Neither is a law. Each is right on one side of a border, and the border is the price $P$.

## What a pair costs {#sec:spn-what-a-pair-costs}

::: definition def:spn-pairing-energy (Pairing energy) {lean="none: an energy that is found by measuring"}
The **pairing energy** $P$ is the energy that it costs in one ion, for each pair made, to bring electrons from single places into shared places of the same height.
:::

Why does a pair cost anything? There are two reasons.

*Two in one room.* Both electrons are negative, and in one orbital their clouds lie on top of each other. They push each other more than from two different orbitals.

*A lost bonus.* Electrons with equal spins have a lower energy than electrons with opposite spins (@sec:spi-charge-on). A new pair needs opposite spins. So an electron has to turn over, and it loses its bonus with all the others that still point as before.

The bonus depends on how many partners there are. That is why the price is not the same for each ion, and not even for each number of electrons. You can count it. With five electrons spread out, all five have the same spin, and that makes ten couples of equal spins. With low spin there are three up and two down, which makes $3 + 1 = 4$ couples. Six couples are lost for two new pairs, three for each. For six electrons it is 4 for two pairs, only two for each. So iron(III) and manganese(II) with their five electrons hold on to high spin more strongly than their neighbours with six.

We looked for a measured table of $P$ and did not find one that we could open. What we can do is to put the price between two walls.

::: figure fig:spn-bracket {fig=i2-06-bracket-the-price width=1}
For each of three ions, one complex with high spin (full circle) and one with low spin (open circle), on the axis of the gap. The price lies between them. Gaps from two tables [@libretextscrystalfield2022; @libretextslancashire2023].
:::

::: example ex:spn-iron-two-ways (The price for iron(II))
*The question.* The gap of $\ce{[Fe(H2O)6]^2+}$ is $\qty{10400}{cm^-1}$, and that of $\ce{[Fe(CN)6]^4-}$ is $\qty{32800}{cm^-1}$. The balance says: high spin in the first, low spin in the second. What does this tell about $P$?

*First ion.* High spin is cheaper when $\Delta_\mathrm{o} < P$. So $P$ is larger than 10,400.

*Second ion.* Low spin is cheaper when $\Delta_\mathrm{o} > P$. So $P$ is smaller than 32,800.

*Together.* $P$ is between 10,400 and $\qty{32800}{cm^-1}$, or between 124 and 392 kJ/mol.

*What it says.* That is a wide window, and it is honest. We have assumed something too: that a pair costs the same in both complexes. It cannot be exactly so. In a complex the d electrons have a little more room than in a free ion, and how much more depends on the ligands. Chapter 8 tells why.
:::

::: example ex:spn-cobalt-bracket (A narrower window for cobalt(III))
*The question.* $\ce{[CoF6]^3-}$ has a gap of $\qty{13000}{cm^-1}$ and four single electrons. $\ce{[Co(NH3)6]^3+}$ has $\qty{22900}{cm^-1}$ and none. Where is $P$?

*Answer.* Between 13,000 and 22,900, which is 156 to 274 kJ/mol.

*The middle.* If you need one number, take the middle, about 18,000 with 5000 to either side. Then say that it is an estimate.

*What it says.* Water makes a larger gap than fluoride and a smaller one than ammonia. So cobalt(III) with six water could lie on either side. From the window you cannot tell, and we have no gap for this ion that we would trust: the one table that gives a number contradicts the order of the ligands.
:::

## Two groups that need no comparison {#sec:spn-no-comparison}

::: figure fig:spn-tetrahedra {fig=i2-06-tetrahedra-stay-high width=1}
Measured gaps with four and with six neighbours. The first row has three ions $\ce{[CoX4]^2-}$, with iodide, bromide and chloride from left to right, and vanadium chloride. The numbers are from the tables of Chapter 5 [@libretextscrystalfield2022; @libretextslancashire2023].
:::

*Tetrahedra.* Four neighbours make a small gap, about half of that with six or less. The four ions in the first row of @fig:spn-tetrahedra have seven d electrons or one, and with two low places and three high ones neither number leaves a choice. So these ions cannot show that a tetrahedron has high spin. What they show is the size of the gap. All four gaps are far below the points with low spin, and gaps of this size are what we expect for three to six electrons too, where there is a choice. So a tetrahedral complex of the first row of metals has high spin, as good as always. You need not ask.

*Heavier metals.* From one row of the periodic table to the next one below, the gap grows by about half. The larger d clouds also make a pair cheaper. Both go in one direction, and complexes of the second and third row with six ligands have low spin, almost without exception [@gutlich2013]. Here too you need not ask.

So the question of this chapter is a question for one row of metals, for four to seven electrons and for six neighbours. That sounds small. But it is where iron and cobalt are, and iron is what carries the oxygen in your blood.

::: figure fig:spn-check-five {fig=i2-06-check-fill-five width=1}
Two ions of iron(III) with empty places. The heights are drawn after the measured gaps.
:::

::: check chk:spn-five
Look at @fig:spn-check-five.

1. Fill both. How many single electrons has each?
2. How many steps up does low spin save in B, and how many new pairs does it cost?
3. Between which two numbers does the price of a pair lie for iron(III)?
4. Manganese(II) has five d electrons as well, and with six water its gap is $\qty{8500}{cm^-1}$. Which filling do you expect, and why are you surer than in A?
:::
