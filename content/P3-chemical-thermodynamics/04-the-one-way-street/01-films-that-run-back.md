---
title: Films That Run Back
---

## Five films with a clean account {#sec:one-films}

Run a film backward and watch the energy. @fig:one-five-films has five such films. A lake cools a little and throws a ball up. The smell of perfume collects itself out of a room and slips back into the bottle. A nail loses its rust. Each of the five is false, and you know it at once. Now look for the fault in the account.

::: figure fig:one-five-films {fig=p3-04-five-films width=1}
Five events. The arrow points the way in which everybody has seen them. No arrow points back, and yet no energy would be missing on the way back.
:::

Take the coffee and put numbers on it. A cup holds 250 g of coffee, which is water for our purpose, with 4.18 J for each gram and kelvin. On its way from 80 °C to 20 °C it gives the room
$$ \qty{250}{g}\times\qty{4.18}{J/(g K)}\times\qty{60}{K} = \qty{62700}{J}. $$

As work it could lift the cup of coffee 25 kilometres high. And it does not go far away. It is in the air and the walls of your room, all 62,700 J of it. @fig:one-account-is-fine has the account of both films. In the backward film the room loses 62,700 J, the coffee gains 62,700 J, and the sum is zero, as the first law demands.

::: figure fig:one-account-is-fine {fig=p3-04-account-is-fine width=1}
The same border around cup and room, for both films. Inside it one stock goes down and the other goes up by the same amount. The first law is content with both.
:::

So the energy is there, and it is enough, and still the cold cup never boils. Something else is missing, and the first law has no name for it. Energy has a direction in which it spreads out, from the hot cup into the large cool room, and it does not come back together.

A machine that breaks the first law makes energy from nothing. Nobody buys one any more. But look at another offer.

*A ship without fuel. The ship takes in sea water, takes heat out of it and drives its propeller with this heat. Behind the ship the water is one degree colder.*

One cubic metre of water that cools by 1 K gives 4.18 million joules. A ship that needs 20 million joules each second would have to cool five cubic metres in a second, and the ocean is large. The propeller warms the water again by friction, so the sea does not even get cold in the long run. No joule is made and none is lost. If this machine could be built, nobody would drill for oil. William Thomson, later Lord Kelvin, thought about this machine in 1851 and wrote down that it cannot be [@thomson1882].

## Two men, two sentences {#sec:one-two-sentences}

The law that forbids the ship was found twice within a year. Clausius published it in May 1850, and Thomson came to it from another side at the beginning of 1851 [@thomson1882, p. 181]. Each of them has his own sentence.

::: law law:one-second-law-in-words (The second law in words) {evidence=lab:one-ice-and-water lean="none: a law of nature"}
**Clausius.** No process has this as its only result: heat goes from a colder body to a warmer one.

**Kelvin.** No engine that works in rounds has this as its only result: it takes heat from one bath and turns all of it into work.
:::

The words are ours. Rudolf Clausius wrote that heat "can never pass from a colder to a warmer body without some other change, connected therewith, occurring at the same time" [@clausius1867, p. 117]. Thomson said it with the coldest thing around: from a body that is colder than all others nobody gets work by cooling it further. In a footnote he said why he was so strict. Without this rule a machine could get work "by cooling the sea or earth" until all the warmth of the world was lost [@thomson1882, p. 179].

@fig:one-clausius-and-kelvin draws the two forbidden machines. Beside each you see what makes the difference between forbidden and usual.

Small words carry the weight in both sentences.

- *Only result.* A fridge brings heat from the cold food to the warm kitchen all day. But it has a plug. Work enters, so the heat is not the only result.
- *In rounds.* A gas that stands in a warm bath and pushes a piston turns heat from the bath into work, every joule of it (Chapter 2). But it does this once. At the end the gas is large, and the machine is not where it was. To push again, somebody has to squeeze the gas first.

Now the words "by itself" get a clear meaning for the whole volume. A change runs *by itself* when it needs no work from outside. Coffee cools by itself. So does water in a freezer, all the way to ice: the heat goes from the water to the colder air, and no work is needed for that. The work goes into the motor that keeps the air cold. The word says nothing about the time. Books call such a change *spontaneous*, which sounds like a sudden idea, and many of these changes take a thousand years. We use the short words.

::: figure fig:one-clausius-and-kelvin {fig=p3-04-clausius-and-kelvin width=1}
(a) Forbidden: heat goes from cold to warm, and nothing else happens. (b) A fridge: the same heat goes the same way, but work enters. (c) Forbidden: heat becomes work with one bath only. (d) An engine: a part of the heat goes on to a colder bath.
:::

## One sentence forbids the other {#sec:one-same-law}

One sentence is about heat that goes to the warm side, the other about engines. Are these two laws or one? Suppose that somebody has a machine that breaks the sentence of Clausius, and let us see what we can build with it.

::: derivation der:one-kelvin-from-clausius (If one falls, the other falls)
Take a hot and a cold bath, and put a usual engine between them. In each round it takes 100 J from the hot bath, does 30 J of work and gives 70 J to the cold bath. Its account closes: $100 - 30 - 70 = 0$.

Beside it stands the forbidden machine. In each round it carries 70 J from the cold bath to the hot one, and nothing else happens.

Draw one border around both machines. The cold bath gets 70 J and gives 70 J, so after each round it is as before. The hot bath gives 100 J and gets 70 J back, so it has lost 30 J. The work is 30 J. Seen from outside, the pair takes 30 J from one bath and turns all of it into work, round after round. This is the ship. It breaks the sentence of Kelvin.

So whoever breaks the first sentence can break the second. The numbers do not matter: any engine will do, as long as it gives some heat to the cold bath.
:::

::: lean der:one-kelvin-from-clausius
**A computer checked this.** The derivation uses 100 J, 30 J and 70 J. Lean checked it for every engine and every forbidden machine. If one machine carries too little in a round, it runs for more rounds. Lean took four things as given. There are only two baths, and after whole rounds a machine has the same energy as before, so its work comes from the two heats. Two machines may stand side by side. Somebody has an engine that gives work. And the sentence of Kelvin holds. The last one is a law of nature, and Lean did not prove it.
:::

@fig:one-one-forbids-the-other shows the pair. @exr:one-clausius-gives-kelvin asks for the other half: from a machine that breaks the sentence of Kelvin you build one that breaks the sentence of Clausius. Then the two are one law in two dresses.

::: figure fig:one-one-forbids-the-other {fig=p3-04-one-forbids-the-other width=1}
A usual engine and a machine that breaks the law of Clausius. Together they take 30 J from the hot bath and turn all of it into work. The cold bath ends each round as it began.
:::

A law like this is not proved. It is a rule about nature, and it has the same standing as the first law: nobody has ever shown a machine that breaks it. What we can prove is what follows from it, and that is much. The next three sections get a number out of these two sentences.

@fig:one-three-views-cooling shows where we are going. The first view is what you see. The second is the reason, which P2 has counted. The third is the number of this chapter.

::: figure fig:one-three-views-cooling {fig=p3-04-three-views-cooling width=1}
Coffee cools in three views. In the middle, molecules knock on both sides of the wall of the cup, and the fast ones pass on more than they get. On the right is the sum that we are looking for. It is never negative.
:::

::: check chk:one-films
Look at @fig:one-check-which-film. Each of the four boxes is a machine in rounds, with the energy that crosses its border.

1. For which box does the account not close?
2. Which box breaks the sentence of Clausius? Which one breaks the sentence of Kelvin?
3. Which box is possible, and what would you call it?
4. A hand warmer gets hot by itself, and coffee gets cold by itself. Do the two contradict each other?
:::

::: figure fig:one-check-which-film {fig=p3-04-check-which-film width=1}
Four machines between a hot and a cold bath, for the check above. All amounts are in joules for one round.
:::
