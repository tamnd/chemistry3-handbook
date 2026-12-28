---
title: Three that boil alike
---

You can part water and salt with a fire, because one boils and the other stays. You can part petrol and tar in the same way. But what do you do with two liquids that boil at the same time?

## Alike in the still {#sec:btx-boil-alike}

Put two methyl groups on a ring of benzene. The first may go anywhere. The second can be a neighbour, one apart, or opposite. That makes three isomers, and there is no fourth (@ex:rin-three-xylenes).

::: figure fig:btx-three-xylenes {fig=t4-11-three-xylenes width=1 interactive=three-xylenes-turn}
Ortho-, meta- and para-xylene as balls and sticks. All three have the formula C₈H₁₀.
:::

Turn them in @fig:btx-three-xylenes. In the first the two groups sit side by side, and the molecule is short and broad. In the second it is bent. In the third it is straight and slim.

A still does not see this. Para-xylene boils at 138.3 °C, meta-xylene at 139.2 and ortho-xylene at 143.9 [@linstrom2026]. Boiling asks how strongly a molecule holds on to its neighbours in a liquid. In a liquid the neighbours lie in disorder, and there the shape counts little.

::: figure fig:btx-boil-and-melt {fig=t4-11-boil-and-melt width=0.92}
Melting points and boiling points of the three xylenes. The bar between them is the range in which each is a liquid.
:::

The five degrees up to ortho-xylene are enough for a very tall column, and plants do take it out in this way. The one degree between meta and para is not enough [@perezbotella2022]. The market wants para, and the still cannot give it.

## Unalike in the crystal {#sec:btx-crystal}

Now look at the left side of @fig:btx-boil-and-melt. The melting points are far apart. Para-xylene melts at 13.2 °C, ortho-xylene at −25.4 and meta-xylene at −48. Para is solid in a cold cellar, and the two others are not.

This answers the question of the prediction, and it was the third answer. A crystal asks something that a liquid does not ask: *do you fit?* Slim and straight molecules lie side by side like pencils in a box. Bent ones leave gaps (@fig:btx-rods-pack-better).

::: figure fig:btx-rods-pack-better {fig=t4-11-rods-pack-better width=1}
Straight pieces and bent pieces in a box, drawn flat. The heat of melting below each box is measured, and the pieces are only a picture.
:::

Is this more than a picture? The heat of melting tells. It is the price for taking the crystal apart. For para-xylene it is 17.1 kJ/mol, and for meta-xylene 11.4 [@linstrom2026]. So the crystal of para holds together half as strongly again. Where do these numbers lead? At the melting point the price in heat and the gain in disorder are equal:

$$ T_\text{melt} = \frac{\Delta H_\text{melt}}{\Delta S_\text{melt}} $$ {#eq:btx-melting}

The heat of para is 1.50 times that of meta. Its gain in disorder is 1.15 times as large, because a neat crystal has more to lose. Together they give $1.50/1.15 = 1.30$. And the melting points are 286 K and 220 K, which is a ratio of 1.30 too.

*By crystal.* So cool the mixture. The first crystals are crystals of para-xylene, and they are almost pure, because a bent molecule finds no place in them. But there is an end to this. As para leaves, the liquid holds more and more of the others, and at some point the next isomer begins to freeze out as well. This point is called the *eutectic*. In our own estimate, one cooling of a mixture with 24 percent para can give at most about 79 percent of the para in it. The rest stays in the liquid.

*By pore.* Another way needs no cold. Some solids are full of pores that are hardly wider than a molecule. Para-xylene is 6.6 ångström wide, and its two sisters are 7.3 [@li2026xylene]. (One ångström is a tenth of a nanometre.) A pore between the two sizes lets one in and keeps the others out. The solids that plants use today, the *zeolites*, are not so strict. All of the xylenes get in, but para is held more tightly and stays longer [@perezbotella2022].

::: figure fig:btx-pore-that-chooses {fig=t4-11-pore-that-chooses width=1}
Two ways in which a pore can choose. On the left only the slim molecule gets in. On the right all get in, and the slim one is held longer. The molecules are drawn, not computed.
:::

About three quarters of the xylenes of the world are parted by pores and one quarter by crystals. The pores catch more than 97 percent of the para, and what comes out is purer than 99.7 percent [@roos2024].

## Turn the rest {#sec:btx-turn-the-rest}

Now the para is out. What is left is mostly meta-xylene, which hardly anybody wants. Throw it away?

No. The rest goes over a catalyst that lets methyl groups move round the ring. The three isomers turn into each other until they are at equilibrium. And at equilibrium there is para again.

How much? You can almost see it. Hold the first methyl group still. Then there are two places for ortho, two for meta and one for para. If all places were equally good, para would hold one part in five, or 20 percent. They are not quite equal. In ortho the two groups press on each other, so ortho loses a little. We computed the shares from the measured heats and entropies of the three gases [@linstrom2026]. Para gets 23 to 24 percent, anywhere between room temperature and 800 K. Hot or cold hardly matters, because the three energies lie so close together.

::: figure fig:btx-three-xylenes-in-a-circle {fig=t4-11-three-xylenes-in-a-circle width=1}
Sort, take out, turn, and sort again. Fresh feed comes in on the left, and only para-xylene leaves.
:::

So the wrong molecules go round (@fig:btx-three-xylenes-in-a-circle). In each round a part becomes right and leaves. This loop is a recycle, as in volume T1 (@def:rec-recycle), and it has a simple rule. Let each round take the share $s$ of what is there. Then $1 - s$ goes on, and after $n$ rounds this has happened $n$ times:

$$ x_n = 1 - (1 - s)^n $$ {#eq:btx-rounds}

Here $x_n$ is the part of the first xylenes that has left as para.

::: example ex:btx-rounds (Five rounds, ten rounds)
*The question.* Each round takes out all para-xylene that is there, and equilibrium gives 24 percent. How much of the feed is para after five rounds, and after ten?

*The plan.* Follow what is left over. It shrinks by the same factor each time.

*The answer.* After one round $1 - 0.24 = 0.76$ is left. After five rounds $0.76^5 = 0.25$ is left, so $75$ percent has left as para. After ten rounds $0.76^{10} = 0.064$ is left, and $94$ percent is out.

*Look back.* The first five rounds give 75 points, the next five only 19. Each round takes the same share of a smaller rest. In a plant the rounds are not counted one by one. The loop runs day and night, and fresh feed comes in as fast as para leaves. But the rule tells how large the loop must be: for each tonne that leaves as para, $1/0.24 = 4.2$ tonnes go through the sorter.
:::

::: figure fig:btx-round-after-round {fig=t4-11-round-after-round width=0.92 interactive=round-after-round}
The part of the feed that has left as para-xylene, against the number of rounds. The upper curve takes all para that is there, the lower one only 70 percent of it.
:::

Does a real plant do this? A report gives the streams of one unit that sorts and turns. In 100 kg of feed there are 14 kg of para-xylene, 41 of meta and 19.5 of ortho. The other 25.5 are ethylbenzene, a fourth molecule C₈H₁₀. Out come 71 kg of para and 20 kg of ortho [@doebtx2000]. Meta-xylene was the largest part of the feed. It is gone.

That is how a molecule is built by the thousand tonnes. Nobody put a methyl group in the right place. The plant let all places happen, kept the right one, and gave the others another try.

::: figure fig:btx-check-which-isomer {fig=t4-11-check-which-isomer width=1}
Two mixtures, with the melting points and the boiling points of the parts.
:::

::: check chk:btx-boil-alike
1. Look at @fig:btx-check-which-isomer. How would you part mixture A, and how mixture B? Give one reason for each.
2. How much of the feed has left after three rounds, when each round takes 24 percent?
3. Why does a mixture of ortho and meta that is turned round give para at all?
:::
