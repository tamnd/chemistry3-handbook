---
title: What piles up
---

One percent of the fresh gas is argon. Air has a little of it, and it comes along when somebody takes the nitrogen for the plant out of the air. For 100 mol of nitrogen from the air there is a bit more than 1 mol of argon [@nasaearthfacts2026]. For the 24.75 mol of nitrogen in our feed this makes 0.3 mol. Our 1 percent is a round number and more than the air by itself would give. In a real plant methane piles up beside the argon, and in our sums the argon does the work of both. It does not take part in the reaction, and it blocks no pipe. (A closed room is another matter: there argon can take the place of the air that people breathe.) So why did we let 10 mol of good gas leave the loop in the last section, only because of 1 mol of argon?

Close that way out for a moment, and see.

## A visitor that never leaves {#sec:rec-visitor}

::: example ex:rec-no-purge (After a day)
*The question.* The loop of @ex:rec-loop runs without stream 6. Only ammonia may leave. The gas needs one minute for a round, and in this minute 100 mol of fresh gas come in. How much argon is in the gas before the reactor after an hour, and after a day?

*Line* round the whole plant. *Stored = in minus out,* for the argon. In: 1 mol in each minute. Out: nothing. So 1 mol is stored in each minute, today and tomorrow.

*After an hour* 60 mol of argon stand in the stream before the reactor. To use 99 mol of reactants at 20 percent, 495 mol of them must enter. So argon is $60/555 = 11$ percent.

*After a day* it is 1440 mol of argon beside 495 mol of reactants: 74 percent.

*Look back.* It does not stop there. The stream before the reactor has become four times as large, and nearly all of it is a gas that does nothing. A real plant would stop long before.
:::

::: figure fig:rec-argon-climbs {fig=t1-05-argon-climbs width=1}
Argon in the gas before the reactor, when nothing but ammonia may leave. The line is straight, and it has no end.
:::

What did you write down in *Predict*? If you said "one percent", you thought of the fresh gas. If you said "ten percent", you felt that something collects, and that it comes to rest somewhere. But where should it come to rest? The argon that is already inside does not hinder the next one from coming in. Nothing pushes back, so the line in @fig:rec-argon-climbs is straight.

::: figure fig:rec-argon-in-the-dots {fig=t1-05-argon-in-the-dots width=1}
The gas before the reactor at the beginning, after an hour and after a day. The molecules of nitrogen and hydrogen are as many as before. The argon atoms are more.
:::

@fig:rec-argon-in-the-dots shows the same with particles. In our sum the reactants are as many in each picture. In truth it gets worse: when argon stands between them, they meet less often, and the share of one pass goes down.

## Everything that has no way out {#sec:rec-no-way-out}

::: figure fig:rec-what-collects {fig=t1-05-what-collects width=1}
Loops and their visitors. In each row something comes in, and neither the reaction nor the product takes it out.
:::

The argon has many relatives (@fig:rec-what-collects). To find them, ask three questions about each substance that comes in with the feed. Does it react? Does it leave with the product? Does it leave by any other way? Three times "no", and it piles up. It does not matter how little comes in. A small stream only takes a longer time.

The third question has saved many plants, and spoiled many products. When a loop has no way out, the visitor looks for the next best one: it creeps into the product.

::: figure fig:rec-history-closed-loop-mill {fig=t1-05-history-closed-loop-mill width=1}
A mill that let no water out, and the treatment that it built into its loop later. The numbers are the dissolved matter in its water.
:::

In Zülpich in Germany a mill makes thick paper for boxes out of old paper. Paper needs a great deal of water on its way, and this mill sent none of its water away. It ran like this for almost twenty years. Water left it only as vapour and in the paper, and fresh water made up for that. So nearly all that dissolved out of the old paper stayed in the loop. Bacteria lived on it, and the paper could smell when it lay in a store [@alexandersson2003].

The mill did not open the loop. It put a box *into* the loop that takes the dissolved matter out: bacteria in a tank eat it. The people there call it a kidney. The matter in the water fell from about 35,000 to about 8000 mg/L, given as the oxygen that it takes to burn it, and the smell went away [@alexandersson2003]. Look at @fig:rec-history-closed-loop-mill. Do you see that the new box is a third way out?

## A small way out {#sec:rec-small-way-out}

::: definition def:rec-purge (Purge) {lean="none: a definition of a word, with nothing to prove"}
A **purge** is a stream that is taken out of a loop on purpose, so that something that collects in the loop can leave.
:::

You split a small stream off, behind the point where the product is taken out. It has the same composition as the recycle. So it carries argon and good gas alike, and this is its price.

::: figure fig:rec-purge-opens {fig=t1-05-purge-opens width=1}
The same loop without a purge and with one that takes 1 part of 40 in each round. The second curve bends and comes to rest at 40 mol.
:::

Why does the second curve in @fig:rec-purge-opens bend? At the beginning there is little argon, so little of it leaves, and the argon grows by nearly 1 mol in each round. The more there is, the more leaves. In the end 1 part of 40 of the argon is exactly the 1 mol that comes in. Then there are 40 mol, and it stays so. *This* is something that pushes back.

::: theorem thm:rec-inert (What does not react leaves with the purge)
A loop is steady and has a purge that is larger than zero. A substance comes in with the feed, does not react and is not in the product. Then all of it leaves with the purge, and
$$ \text{purge} = \frac{\text{the substance in the feed}}{\text{its share in the purge}} . $$ {#eq:rec-inert}
Without a purge the loop has no steady state for this substance.
:::

::: lean thm:rec-inert
**A computer checked this.** Lean checked the quotient of @eq:rec-inert. It also followed a loop from round to round. If a fixed share of what is there leaves in each round, the loop has exactly one steady amount for each share that is not zero, and none when the share is zero. Without a purge the substance grows by the same amount in each round and goes over every bound. That the substance has no other way out went in as it is.
:::

In our loop this is $1.00/0.10 = 10.0$ mol, the first of the nine lines. In the sugar mill it is the row "other": 1 t comes in, and it is a quarter of the molasses, so there are 4 t of molasses. The same sum works for argon, for dirt and for salt.

Note one thing. The *reactants* need no purge. They have a way out: they react. In each pass a share of them vanishes, and the more there are, the more vanish. So their stream comes to rest by itself, also in a closed loop. Only what does not react needs a door.

## Salt in a bottle {#sec:rec-salt-in-a-bottle}

Argon in a kitchen is hard to see. Salt is easier, because a scale can feel it. In @lab:rec-salt-and-sand you wash sand with the same water again and again.

::: example ex:rec-salt-loop (Ten grams in each round)
*The question.* A bottle of water goes round. In each round 10 g of salt come in. Then a fifth of the salt water is thrown away, and fresh water fills the bottle again. How much salt is in the bottle after each round, and where does it stop?

*Round 1.* 10 g come in, and a fifth leaves: $10 \times 0.80 = 8.0$ g stay.

*Round 2.* $(8.0 + 10) \times 0.80 = 14.4$ g. *Round 3:* 19.5 g. *Round 4:* 23.6 g. *Round 5:* 26.9 g.

*The end.* It stops when a fifth of what is in the jug is as much as comes in. A fifth of 50 g is 10 g. So there are 50 g in the jug, and 40 g are left after a fifth has gone.

*Check with the rule for growing sums.* All the old rounds together give $8.0 \times (1 + 0.8 + 0.8^2 + \dots) = 8.0/(1 - 0.8) = 40$ g.

*What does the scale show?* A full bottle gets heavier with salt, but not by the whole salt, because the salt takes the place of some water. From tables of the density of salt water [@pitzer1984] a gram of salt makes a full bottle heavier by about 0.7 g. So after rounds 1 to 5 the bottle has gained about 5.6, 10.1, 13.7, 16.5 and 18.8 g, and in the end 28 g.
:::

Compare the first step with the fifth. The salt grew by 8 g in round 1 and by 3 g in round 5. If you see such steps in an account of a plant, you know that something is on its way to its limit. If the steps stay equal, look for the missing door.

::: figure fig:rec-check-will-it-pile-up {fig=t1-05-check-will-it-pile-up width=1}
Check question. Three loops and what comes in with their feed. What piles up without an end, and what comes to rest?
:::

::: check chk:rec-piles-up
1. Answer the question of @fig:rec-check-will-it-pile-up.
2. A loop has an inert gas, 0.5 mol in 100 mol of feed. How large is the purge when 5 percent of it may be inert?
3. In @ex:rec-salt-loop half of the water is thrown away in each round. Where does the salt stop?
4. In the mill of Zülpich the paper itself carried some of the dissolved matter away. Why did the dissolved matter come to rest at all, although the mill had no purge?
:::
