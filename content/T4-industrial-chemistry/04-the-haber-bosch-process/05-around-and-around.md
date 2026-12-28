---
title: Around and around
---

At 450 °C and 200 bar not even a quarter of the gas can be ammonia, and a real converter stops before that. After one pass, about 15 percent of the nitrogen and the hydrogen have reacted. The other 85 percent come out as they went in. What would you do with them?

## The gas comes back {#sec:hab-around}

::: definition def:hab-synthesis-loop (Synthesis loop) {lean="none: a definition, with nothing to prove"}
A **synthesis loop** is a ring of pipes under pressure. In it the gas passes the converter, gives its product away, and goes back to the converter together with fresh gas.
:::

::: figure fig:hab-loop {fig=t4-04-synthesis-loop width=1}
The loop. Fresh gas comes in on the left, liquid ammonia leaves at the bottom, and a small purge leaves at the top.
:::

Follow the gas in @fig:hab-loop. A compressor brings the fresh gas to the pressure of the loop. In the converter a part of it reacts. Then it is cooled, and now ammonia does us a favour that its parents do not.

::: figure fig:hab-cold {fig=t4-04-cold-takes-it-out width=1}
Hot, cold, apart. Only the ammonia becomes a liquid.
:::

Ammonia molecules stick to each other, with hydrogen bonds between them. In the cold, and under pressure, they become a liquid. Nitrogen and hydrogen stay gases, even at a hundred degrees below zero (@fig:hab-cold). So one vessel separates them, with nothing but cold. The liquid runs off at the bottom, at some 20 °C below zero or a little warmer [@wikipediahaberprocess2026]. The rest goes round again with a fan, and the fan has little to do, for the pressure is already there.

This was the second half of Haber's idea, and he had it on his table in 1909. Bosch says that many people thought of the yield only. But nobody has to be content with one pass.

## What a loop gains {#sec:hab-loop-gains}

If nothing left the ring but ammonia, all the gas would become ammonia in the end. That is too good to be true, and in a moment you will see why. A small part of the gas has to be let go, the *purge*.

::: example ex:hab-loop (15 percent and 90 percent)
*The question.* In each pass 15 percent of the nitrogen and hydrogen react. Of the unreacted gas 2 percent are purged. Which share of the fresh gas becomes ammonia, and how much gas goes round?

*One mole through the converter.* 0.15 mol react. 0.85 mol are left, and 98 percent of them come back: 0.833 mol. So from each mole that goes in, 0.167 mol do not come back, and fresh gas has to replace them.

*The flow.* For 1 mol of fresh gas the converter gets $1/0.167 = 5.99$ mol.

*The share.* Of these 5.99 mol 15 percent react: 0.898 mol. So 90 percent of the fresh gas becomes ammonia.

*In letters.* With $X$ for one pass and $f_\mathrm P$ for the share of the unreacted gas that is purged,
$$ X_\mathrm{tot} = \frac{X}{1 - (1-X)(1-f_\mathrm P)} . $$ {#eq:hab-loop}
You know this law from @thm:rec-rounds. With 1 percent of purge it gives 95 percent and 6.3 times the fresh gas. With 5 percent it gives 78 percent and 5.2 times.

*Look back.* Two limits. Without a purge $X_\mathrm{tot} = 1$. With $f_\mathrm P = 1$, when nothing comes back, $X_\mathrm{tot} = X = 0.15$. Both must be so.
:::

::: figure fig:hab-purge {fig=t4-04-purge-and-gain width=1 interactive=hab-purge-and-gain}
What becomes ammonia, and how much gas goes round, against the purge. In the moving version you set the purge and the share of one pass.
:::

So *a poor pass is not a poor plant* (@fig:hab-purge). The price is the size: converter, coolers and pipes must take six times the fresh gas. This is why nobody is happy with 5 percent for one pass, although a loop would forgive it. The flow would be 17 times the fresh gas.

One caution when you read numbers elsewhere. "15 percent" can mean two things. If 15 percent of the gas *reacts*, the gas that leaves has only 8 percent of ammonia, because two molecules become one: $0.15/(2 - 0.15) = 0.081$. And if the gas that leaves has 18 percent of ammonia, some 27 to 30 percent have reacted. Books give 15 percent for older plants and 25 to 35 for newer ones [@wikipediahaberprocess2026; @cheema2018]. Always ask: a share of the gas that goes in, or of the gas that comes out?

## The guest who never reacts {#sec:hab-argon}

Why purge at all? Because of a guest. The nitrogen comes from the air, and air has almost 1 percent of argon in it. The hydrogen comes from methane, and a little methane is left. Both walk through the converter as if it were not there. And both would stay in the loop for ever.

::: figure fig:hab-argon-builds-up {fig=t4-04-argon-builds-up width=1}
Argon in the loop, round after round. The fresh gas has 1 percent of it.
:::

Each round brings a little more in, and nothing takes it out (@fig:hab-argon-builds-up, the upper line). Argon does no harm to the iron. But it takes up room and pressure, and the nitrogen and the hydrogen have to share what is left. In the end the converter would be full of argon.

The purge ends it. The loop fills up only until as much argon leaves as comes in. Then the account is simple:
$$ \text{argon in the fresh gas} = \text{argon in the purge} . $$

::: example ex:hab-argon (How much must go?)
*The question.* The fresh gas has 1 percent of argon. In the loop we allow 10 percent. How large is the purge?

*The account.* Take 100 mol of fresh gas, with 1 mol of argon. The purge has 10 percent of argon, and it must carry this 1 mol away. So it is 10 mol, a tenth of the fresh gas in moles.

*What it costs.* In these 10 mol are 9 mol of nitrogen and hydrogen. The fresh gas had 99. So 9.1 percent of the good gas leaves with the argon.

*Look back.* For a guest of 1 percent the plant gives up 9 percent. If you allow 20 percent of argon, the purge falls to 5 mol and the loss to 4 percent, but then a fifth of the pressure in the converter does nothing. That is @eq:rec-inert again: the purge is what comes in, divided by the share at which it leaves.
:::

(We have counted the purge here as a share of the *fresh* gas, and in the example before as a share of the *unreacted* gas in the loop. The second one looks smaller, because the loop carries much more gas. Read twice which one a text means.)

A plant does not blow the purge into the air. It has hydrogen in it, and it burns. The least you can do is to burn it under the boiler. Better plants get the hydrogen back first, and the argon can be sold to people who weld.

::: check chk:hab-around
1. In one pass 25 percent react, and 2 percent of the unreacted gas are purged. Which share of the fresh gas becomes ammonia?
2. Why can the plant take ammonia out by cooling, and not the hydrogen?
3. The fresh gas has 0.5 percent of argon, and the loop allows 10 percent. How many moles are purged for 100 mol of fresh gas?
4. A neighbour says: "85 percent of the gas is wasted, that is a scandal." What do you answer in two sentences?
:::
