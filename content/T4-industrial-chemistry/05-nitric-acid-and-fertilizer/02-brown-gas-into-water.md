---
title: Brown gas into water
---

Behind the net the gas is hot and has no colour. Some metres further on, where it has cooled down, the same gas is brown. Nothing was added. What has happened in between, and why did it wait?

## Brown in the cold {#sec:ost-brown}

NO has one electron without a partner (@sec:pho-odd-electron), and it takes up oxygen by itself, without any catalyst:
$$ \ce{2NO + O2 -> 2NO2} $$ {#eq:ost-to-brown}
Nitrogen dioxide, NO₂, is the brown one. The oxygen for it is what the net has left over. But on the hot side of the pipe there is oxygen too, and nothing gets brown there. So look at the two old friends, heat and order.

::: example ex:ost-turning-of-no (Where does the answer turn?) {assume="constant-H-S"}
*The question.* Below which temperature does NO₂ win?

*The heat.* The reaction is $\ce{2NO(g) + O2(g) -> 2NO2(g)}$. For it the tables give $\Delta H^\circ = 2 \times 33.18 - 2 \times 90.25 = -114.1$ kJ/mol. Heat comes out.

*The order.* Three molecules of gas become two, so the entropy falls: $\Delta S^\circ = -146.5$ J/(K mol).

*The turning temperature.*
$$ T_1 = \frac{\qty{114100}{}}{\qty{146.5}{}} = 779\ \text{K} = 506\ \text{°C} . $$
Below it the products win, above it the raw materials.

*Look back.* The net works at 900 °C. This is 400 K on the wrong side. So the plant cannot make NO₂ at once, even if it had the best catalyst of the world.
:::

::: figure fig:ost-cold {fig=t4-05-no-likes-the-cold width=1}
How much of the NO can be NO₂, against the temperature, at 1 bar and at 8 bar. Computed for the gas behind the net, with 9.8 percent of NO and 6.2 percent of oxygen.
:::

@fig:ost-cold is the whole answer in one line. At 900 °C one percent of the NO can be brown. At 506 °C it is a fifth. (It is not a half there, because the oxygen is so thin.) At 200 °C it is 97 percent. More pressure helps, for three molecules become two.

So the gas must be cooled. This also explains the pipe: it does not turn brown *because* something was added, it turns brown because something was taken away, and that was heat.

## Cold, and then patience {#sec:ost-patience}

Now a surprise. Nearly all reactions get faster when they are warm. This one gets slower. Between 25 and 35 °C it loses 6 percent of its speed, and Volume P2 has a picture for the reason: two NO pair up for a moment, and in the warm these pairs break sooner (@sec:fas-two-mechanisms). So cold is good twice, for how far it goes and for how fast.

But fast is not the right word for it. To make NO₂, three molecules must come together, two NO and one O₂. In a gas with 10 percent of NO and 6 percent of oxygen, at 40 °C and 1 bar, half of the NO needs 9 seconds even if the oxygen does not get less. We computed this from the measured constant [@atkinson2004, page 1573]. At the net it was a thousandth of a second. The second step is nearly ten thousand times slower than the first one!

And it gets worse on the way. When only a tenth of the NO is left, the meetings of two NO are a hundred times fewer. So the next half needs ten times as long, 90 seconds and more.

What can the plant do? It gives the gas room. The towers behind the net are as high as a house, and most of what is in them is waiting. Or it presses the gas together. At 8 bar each molecule finds eight times as many partners of both kinds, so the half is brown after 0.14 s, 64 times sooner. This is why modern plants work under pressure, although the net loses more platinum there (@sec:ost-platinum). *A plant is a sum of small bargains.*

## Two thirds each time {#sec:ost-rounds}

Now water comes from above, and the brown gas meets it on its way up:
$$ \ce{3NO2 + H2O -> 2HNO3 + NO} $$ {#eq:ost-to-acid}
Count the oxidation numbers of nitrogen. On the left they are three times +4, together 12. On the right are two times +5 and one +2, together 12 again. Two nitrogen atoms climb one step each, and to pay for it the third one falls two steps. The element fights with itself. This is a disproportionation, as you know it from chlorine in water.

For the plant it is a nuisance. Of three nitrogen atoms only two become acid. The third one is NO again, where we were a page ago. What now?

::: example ex:ost-rounds (Four times round)
*The question.* The NO that comes back takes up oxygen, becomes NO₂ and meets water again. How much of the nitrogen is acid after four rounds?

*One round.* Two thirds become acid, and one third is left.

*Two rounds.* Of the third, a third is left: $\tfrac13 \times \tfrac13 = \tfrac19$, which is 11 percent.

*Four rounds.* $\left(\tfrac13\right)^4 = \tfrac1{81} = 1.2$ percent are left, so 98.8 percent are acid.

*In letters.* After $n$ rounds the share $3^{-n}$ is left.

*Look back.* The first round brings 67 of 100 atoms, the second 22, the third 7 and the fourth 2.5. Each round costs the same tower and the same waiting, or more. The last atoms are the dear ones. You have seen this in Chapter 4, where a loop was cheaper than a longer converter (@sec:hab-around).
:::

::: figure fig:ost-round-steps {fig=t4-05-rounds-in-water width=1 interactive=ost-rounds-in-water}
What is acid and what is still gas after each round. In the moving version you set the number of rounds.
:::

In a real tower nobody counts rounds. The gas climbs from floor to floor, and on each floor there is water below and room for the gas above. NO becomes NO₂ in the room, NO₂ becomes acid in the water, and the NO that this gives goes up to the next floor. If you add the three steps and strike out what comes back, the whole plant is one short line:
$$ \ce{NH3 + 2O2 -> HNO3 + H2O} $$ {#eq:ost-whole}

::: figure fig:ost-line {fig=t4-05-acid-line width=1}
The whole plant and its account. Violet is what goes round, ochre is what leaves for good.
:::

At the foot of the tower the acid is yellow, because brown gas is dissolved in it. Air is blown through, takes the gas out and brings it back into the tower. That is the step "clean with air" in @fig:ost-line, and the acid leaves without colour.

The box in @fig:ost-line is for one tonne of pure acid. 0.27 t of ammonia go in, and of the tonne that comes out 222 kg are nitrogen. All the rest of the weight is oxygen from the air, and a little hydrogen. Add up both sides: 1.29 t go in, and 1.29 t come out.

In 1987 the world made 26 million tonnes of nitric acid, and 75 to 80 percent of it went into fertilizer [@wikipedianitricacid2026]. The simplest way to do this uses ammonia a second time:
$$ \ce{HNO3 + NH3 -> NH4NO3} $$
An acid and a base give a salt, and in this salt both kinds of nitrogen stand side by side, the one at the top of the staircase and the one at the foot. It is called ammonium nitrate. Remember its name. The last section of the chapter is about nothing else.

## What leaves at the top {#sec:ost-tail}

Above the last floor a gas goes to the chimney. It is nearly all nitrogen from the air. A little NO and NO₂ is left in it, and if it is too much, everybody in the town sees a yellow plume. One more catalyst can take away up to 95 percent of them, and what it needs for this is, once more, ammonia [@alhasan2024].

Another guest is less easy to see. The net has let some ammonia go down the second way of @fig:ost-three-ways, to nitrous oxide, N₂O. It has no colour and no smell. Water does not take it, and no floor of the tower holds it back. For many years nobody asked about it. We will, in @sec:ost-warm-gas.

::: check chk:brown-gas-into-water
1. The cooler behind the net gets dirty, and the gas comes into the tower at 300 °C in place of 40. What happens to the share of NO₂ that is possible, and what to the speed?
2. After three rounds a plant stops. How many of 100 nitrogen atoms are still gas?
3. Show that @eq:ost-to-acid is balanced, for the atoms and for the oxidation numbers.
4. Why does it help to blow *more air* into the tower, although there is oxygen in the gas already?
:::

Now there is an acid in a tank and a salt in a heap. A farmer buys neither of the two. He buys a bag with three numbers on it.
