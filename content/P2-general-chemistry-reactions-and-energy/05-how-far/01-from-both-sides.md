---
title: From both sides
---

Brown gas in a tube goes to its end in much less than a second. That is too fast to watch, so we begin with a reaction that takes a year.

## Two thirds, and no further {#sec:far-two-thirds}

In 1862 Marcellin Berthelot and Léon Péan de Saint-Gilles worked with the acid of vinegar and the alcohol of wine. The two react with each other and give water and an [ester]{.idx}, a liquid that smells of glue:
$$ \ce{CH3COOH + C2H5OH -> CH3COOC2H5 + H2O}. $$ {#eq:far-ester}
In names: ethanoic acid and ethanol give ethyl ethanoate and water. At room temperature the reaction is slow. That is a gift. One can take a drop out of the mixture after ten days or after a hundred, measure how much acid is left, and nothing has changed in the meantime.

They mixed one mole of the acid with one mole of the alcohol and waited. The dots in @fig:far-both-sides are their measurements, as Walther Nernst gives them in his book [@nernst1904, p. 569]. After 41 days there was 0.200 mol of ester, after 190 days 0.496 mol. The curve is a computation. It fits well after the first weeks, but the first points lie above it. A simple rule for the rate does not catch everything here.

Will all of the acid turn into ester in the end? At 100 °C the wait is only some hours, so a laboratory can test this in closed glass tubes. Alcohol boils below 100 °C, so the pressure in such a tube is high, and the tube can burst. This is work behind a shield, and nobody does it at home. The reaction stops when 0.67 mol of ester is there, two thirds of what the equation allows. One third of the acid and one third of the alcohol are left, side by side, and they do not go on.

Is the acid tired? Is something used up? Then look at the test from the other side. It starts with one mole of the ester and one mole of water, and no acid and no alcohol. These are the same atoms, in the other order. Now acid and alcohol appear, and the ester gets less. It goes down to 0.67 mol, and there it stops too. Nernst writes that this ratio stays the same, "even if one should wait seventeen years" [@nernst1904, p. 448].

::: figure fig:far-both-sides {fig=p2-05-both-sides width=1}
Ester in a mixture at room temperature, from both sides. The dots are the measurements of 1862, from acid and alcohol. The curves are computed with a rate that fits the later dots. They meet at two thirds of a mole.
:::

So the reaction @eq:far-ester can run in both directions, and from both sides it comes to the same mixture. The brown tube does the same, only faster. For a reaction that we look at from both sides, we write a double arrow:
$$ \ce{N2O4(g) <=> 2NO2(g)}. $$ {#eq:far-split}

@fig:far-three-views-n2o4 shows what the tube at 25 °C holds once it has settled. Of each 16 molecules $\ce{N2O4}$ that it would have in the cold, 13 are whole and 3 are split. We compute this in @sec:far-equation.

::: figure fig:far-three-views-n2o4 {fig=p2-05-three-views-n2o4 width=1}
The settled tube at 25 °C and 1 bar. The box in the middle holds 13 pairs and 6 single molecules. Nitrogen is blue, oxygen is red. The real gas has much more room between its molecules.
:::

The shape of the molecule in @fig:far-n2o4-3d tells why it opens so easily. The two halves of $\ce{N2O4}$ hang together by one bond between the nitrogen atoms. It is 178 pm long [@nistgeometry2022]. The same kind of bond in hydrazine, $\ce{N2H4}$, has 145 pm. A long bond is a weak one: to open a mole of these takes 57 kJ, and most bonds need several hundred.

::: figure fig:far-n2o4-3d {fig=p2-05-n2o4-3d width=0.8 interactive=n2o4-3d}
$\ce{N2O4}$ is flat, and it opens in the middle. Each half is a molecule $\ce{NO2}$ and hardly has to change its shape. The places of the atoms were measured in the gas. In each half the two bonds to oxygen are equally long, although a formula with lines draws one single and one double.
:::

## Does it stop, or does it run on? {#sec:far-runs-on}

The colour stands still. The amount of ester stands still. There are two ways to explain that.

- All is over. Each molecule stays what it is.
- Pairs still split and single molecules still join, and both happen equally often.

You cannot see the difference by looking at amounts. In both cases nothing changes in the flask. You need a way to know one molecule from another. George de Hevesy had one. He used lead atoms that are radioactive, and otherwise like all other lead atoms. He could follow them with an instrument. When he shook solid lead sulfate with water that was already full of it, the amounts did not change any more. Yet marked atoms from the water turned up in the surface of the solid, and others came out in their place. He calls it a constant exchange [@hevesy1944, p. 11]. So for this salt the second way is right. A solution at rest is busy. The test gives the same answer for a chemical reaction. When marked lead metal and lead chloride are molten together, the marked atoms change places with those of the salt [@hevesy1944, p. 16]. Each time an atom of the metal goes into the compound, another one comes out.

@fig:far-tagged-atoms shows what this means for the brown gas. In each box there are four pairs and two single molecules. The amounts do not change, but the two marked atoms wander: now in a pair, now free.

::: figure fig:far-tagged-atoms {fig=p2-05-tagged-atoms width=1}
Three moments in the settled gas, with two nitrogen atoms marked by a ring. The numbers of pairs and of single molecules stay the same. The marked atoms change their partners. Drawn, not computed.
:::

How busy is it? At 25 °C and in a gas at 1 bar, a molecule $\ce{N2O4}$ lives for about ten microseconds before it opens [@atkinson2004]. So in the settled tube each pair opens many ten thousand times in a second, while you look at a brown that does not change.

This is the state that the chapter is about.

::: definition def:far-equilibrium (Chemical equilibrium) {lean="none: a statement about nature"}
A closed mixture at one temperature is in **chemical equilibrium** when the forward and the backward reaction run at the same rate. The amounts then stay constant, and one reaches the same mixture from both sides.
:::

The word [equilibrium]{.idx} means a balance, and because both reactions go on, one also says [dynamic equilibrium]{.idx}. Do not think of a pair of scales that hangs still. Think of a town where each day as many people move in as move out.

## Where the two rates meet {#sec:far-rates-meet}

Why do the rates become equal, and not once in a while but every time? Follow the mixture of acid and alcohol from its first day. @fig:far-rates-meet has both rates.

At the start there is no ester, so nothing can go back. The forward rate is at its highest, 5.75 mmol in a day. Then acid and alcohol get less. Their molecules meet less often, and the forward rate falls. At the same time ester and water pile up, meet more often, and the backward rate rises from zero. As long as the forward rate is the larger one, more ester forms than breaks, and so the gap closes further. It closes until there is none.

::: figure fig:far-rates-meet {fig=p2-05-rates-meet width=0.8}
The two rates in the mixture of @fig:far-both-sides, computed from its curve. They do not fall to zero. They meet at 0.64 mmol in a day, and there they stay.
:::

You can check the height where they meet. The forward rate goes with the amount of acid times the amount of alcohol. At the end each has fallen to one third, so the rate is $\qty{5.75}{mmol/d} \times \tfrac{1}{3} \times \tfrac{1}{3} = \qty{0.64}{mmol/d}$. The fit says that the way back is four times as slow for the same amounts. There are two thirds of a mole of ester and of water, so it runs at $\tfrac{1}{4} \times \qty{5.75}{mmol/d} \times \tfrac{2}{3} \times \tfrac{2}{3} = \qty{0.64}{mmol/d}$. The numbers agree, and after some years the mixture still makes 0.64 mmol of ester each day and breaks as much.

It is easy to get this wrong. Equal rates do not mean equal amounts. The mixture has twice as much ester as acid, and it needs that much, because the ester is the slower one to react.

## A balance with coins {#sec:far-coins}

You can build an equilibrium on a table, with 24 coins and a die. Lay all coins with heads up. In each round, throw the die once for each coin. Heads turns over on a 1 or a 2. Tails turns over on a 1 only. A coin does not know what the others do.

Now count what to expect. In the first round a third of the 24 heads turn, so about 8 tails. In the second round a third of 16 heads turn, that is 5.3, and a sixth of 8 tails turn back, that is 1.3. That gives 12 tails. Go on:

| Round | Heads | Tails | Turn to tails | Turn back |
|------:|------:|------:|------:|------:|
| 0 | 24 | 0 | 8.0 | 0 |
| 1 | 16 | 8 | 5.3 | 1.3 |
| 2 | 12 | 12 | 4.0 | 2.0 |
| 3 | 10 | 14 | 3.3 | 2.3 |
| 4 | 9 | 15 | 3.0 | 2.5 |
| in the end | 8 | 16 | 2.7 | 2.7 |

The two last columns do what the two rates did. One falls, one rises, and they meet at 2.7 coins in a round, not at zero. The end is 16 tails and 8 heads, because then a third of the heads is as many as a sixth of the tails. Start with 24 tails, and you come to the same end from the other side.

That is what to expect. What you get is less tidy. @fig:far-crowd-fluctuates shows computed throws. With 24 coins the line comes near two thirds and then jumps about, sometimes to 12 tails and sometimes to 20. With 10,000 coins the jumps are still there, but they are too small to see. A tube of gas holds more than $10^{20}$ molecules. That is why its brown looks as if it stood still.

::: figure fig:far-crowd-fluctuates {fig=p2-05-crowd-fluctuates width=1 interactive=crowd-fluctuates}
The part of tails after each round, simulated, from all heads and from all tails. With few coins the balance is restless. With many it is a line. The dashed line is two thirds.
:::

The coins leave one thing out. A coin turns without help, as a molecule $\ce{N2O4}$ splits. To make ester, two molecules must meet, and to make $\ce{N2O4}$ two brown ones must. Then the chance of a molecule depends on how many others are around. The next section shows what this does to the balance.

::: simulation sim:far-both-ways (Ten thousand coins that turn back) {sim=both-ways}
The program does the game with the coins, but without rounds. Each molecule is A or B. In each second an A turns into B with a chance that belongs to `-kf`, and a B turns back with one that belongs to `-kb`. The start values are 0.2 and 0.1, so the end is two thirds, as on the table.

- Double both, with `-kf 0.4 -kb 0.2`. What happens to the time, and what to the end?
- Double only one, with `-kf 0.4`. Guess the new end before you run it.
- Start from the other side with `-start 1`, or take a crowd of ten with `-n 10`. Which of the two changes the end, and which only the noise?
:::

::: check chk:from-both-sides
1. A mixture of acid and alcohol has reached its end, with 0.67 mol of ester. Somebody adds water that has marked oxygen atoms. Years later, will you find marked oxygen only in the water?
2. In the settled mixture, which is larger: the rate at which ester forms or the rate at which it breaks? Which is larger: the amount of ester or the amount of acid?
3. Play the coins with other rules: heads turns on 1, 2 or 3, and tails turns on 1. How many of 24 coins show tails in the end?
4. A pan of water with a lid stands on a table at 25 °C. The water level does not change. Name the two processes that run at equal rates.
:::
