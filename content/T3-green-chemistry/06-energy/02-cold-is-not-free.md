---
title: Cold is not free
---

"No heating" sounds like "no energy". But the flask at room temperature has a motor above it, and the motor runs for two days. What does a cold reaction pay with?

## With time {#sec:nrj-time}

The [[activation-energy>]] tells you how much faster a reaction gets when it gets warmer (@eq:fas-fraction-above). Take one that needs 48 hours at 20 °C.

| Temperature | Hill of 50 kJ/mol | Hill of 80 kJ/mol |
| ---: | ---: | ---: |
| 20 °C | 48 h | 48 h |
| 50 °C | 7.1 h | 2.3 h |
| 80 °C | 1.5 h | 11 min |

::: figure fig:nrj-ten-degrees {fig=t3-06-ten-degrees width=1}
Left: the time that the reaction needs, for a low and a high hill, computed. Each step upwards is a factor of ten. Right: what one kilogram of the mixture takes from the stirrer in 48 hours, and what it takes to warm it once by 30 degrees.
:::

And what does an hour cost? A stirrer in a vessel takes something like one watt for each kilogram. That is our round number for all of this chapter. It sounds like nothing. In 48 hours it is 0.17 MJ for each kilogram of the *mixture*. To warm the same kilogram from 20 to 50 °C takes 0.13 MJ (@fig:nrj-ten-degrees).

So two days of stirring cost more than one warming by 30 degrees. All the work of the stirrer ends as heat in the liquid. If the vessel lost nothing, the two days would warm the mixture by 41 degrees. The "cold" flask was heated the whole time, by a spoon, and the room carried the heat away.

Time costs other things too, and they stand on no energy bill. A vessel that is full for two days cannot be used for anything else. The lamp, the fan and the person who looks at it are there for two days as well.

## With water {#sec:nrj-water}

Cold reactions are often thin ones. Why? A solid dissolves less in a cold liquid, and a paste cannot be stirred. So people add solvent until it moves. And then the law of the last section sends the bill.

Now you can solve the question of the first page.

::: example ex:nrj-cold-or-hot (Cold and thin, or hot and strong)
*The question.* One kilogram of dry product can be made in two ways, both in water. Cold: 2 percent, 20 °C, 48 hours. Hot: 20 percent, 150 °C, half an hour. No heat is used twice, and in both cases the drying begins at 20 °C. Which way takes more?

*A guess first.* Compare your number from the start of the chapter.

*Cold.* 2 percent means 50 kg of mixture. The stirrer takes 50 W for 172,800 s, and that is 8.6 MJ. The 49 kg of water take $49\times 2.59 = 127$ MJ. Together 136 MJ.

*Hot.* 20 percent means 5 kg of mixture. To warm it by 130 degrees takes $5\times 130\times 4.18$ kJ = 2.7 MJ. The stirring for half an hour is 0.009 MJ. The 4 kg of water take 10.4 MJ. Together 13.1 MJ.

*Look back.* The hot way takes a tenth. And look at where the difference comes from: 117 of the 123 MJ are water. The temperature in the flask has nearly no part in it.

*What was left out.* At 150 °C the vessel is under a pressure of nearly five times the air (@sec:enf-steam-table). Such a vessel is thick, dear and has rules of its own. This is a cost, and it is not on this bill.
:::

::: figure fig:nrj-two-recipes {fig=t3-06-two-recipes width=1}
The two ways of @ex:nrj-cold-or-hot, to one scale. Each bar is the energy for one kilogram of product.
:::

## Turn it over {#sec:nrj-turn-it-over}

Is hot better than cold, then? Be careful. We changed two things at once.

Let the cold way be as strong as the hot one, 20 percent. It has only 5 kg of mixture then, and the stirrer takes 0.86 MJ in the two days. The drying is the same 10.4 MJ. Together 11.2 MJ, and the hot way had 13.1. Now the *cold* way wins, by a little.

So the sentence "hot beats cold" was wrong, and "cold beats hot" is no better. What won was *strong*. At which strength do the two tie? For the cold way each kilogram of mixture costs 0.173 MJ for the stirring, and it brings its water along:
$$ \frac{\qty{0.173}{}}{w} + \qty{2.59}{}\,\frac{1-w}{w} = \qty{13.1}{} , \qquad w = \qty{0.176}{} . $$

At 17.6 percent the cold way needs as much as the hot way at 20. All the degrees and all the hours are worth two and a half points of strength.

::: figure fig:nrj-cold-or-hot {fig=t3-06-nrj-cold-or-hot width=1 interactive=nrj-cold-or-hot}
Energy for one kilogram of dry product against the strength of the mixture. On paper the full line is the cold way with 48 hours of stirring, and the broken one is the hot way with 130 degrees of warming. On the screen the broken line is the cold way. The full line is yours: you choose strength, temperature, time and the heat that is brought back.
:::

Look how close the two curves of @fig:nrj-cold-or-hot run. A paper that reports the temperature and not the strength has told you which of the two curves it is on. It has not told you where.

When is cold the right choice? When the product breaks in the heat. When a side reaction gets faster than the wanted one, so that heat turns product into waste. Then the kilogram that is not thrown away is worth more than the megajoules. Ask with the tools of Chapter 3.

## Heat can come back {#sec:nrj-heat-back}

Stirring is paid for good. Heat is different, and this is the best argument for the hot way.

::: figure fig:nrj-heat-comes-back {fig=t3-06-heat-comes-back width=1}
A hot stream that leaves meets a cold stream that comes in. A wall keeps them apart. The violet arrow is the heat that goes round, and the red one is what still has to be bought.
:::

The mixture comes out of the hot vessel with 150 °C and has to be cooled anyway. The next mixture stands there with 20 °C and has to be warmed. Let them run past each other on the two sides of a wall (@fig:nrj-heat-comes-back). T1 has the balance of such a machine (@sec:enf-exchanger), and T2 says how large it must be. If 80 percent of the heat goes over, the 2.7 MJ of the hot way become 0.54.

For the water of the drying we met the same trick, pan after pan. Hot things can do it, and lukewarm ones cannot. Heat only flows from the hotter to the colder side. What leaves a dryer with 45 °C can hardly warm anything that a plant needs. To plan this for a whole plant is called [[heat-integration>]], and T4 has a chapter on it.

> **Three questions to a reaction at room temperature.** How strong is the mixture? How many hours does it stir? And how does the solvent get out?

::: figure fig:nrj-check-turn-the-verdict {fig=t3-06-check-turn-the-verdict width=1}
For question 2. Two other ways to one product, computed with other numbers than in the text. The broken line shows the hot way at 10 percent.
:::

::: check chk:cold-is-not-free
1. A cold way stirs for 24 hours at 5 percent. How much does the stirrer take for one kilogram of product, and how much the drying?
2. In @fig:nrj-check-turn-the-verdict the hot way runs at 10 percent. From which strength on does the cold way need less? What has to be true for the chemistry, so that you may use this answer?
3. Name two things that a slow, cold reaction costs and that stand on no energy bill.
:::
