---
title: One Atom at a Time
---

"Flerovium sticks to gold." When you say this of lead, you mean a crowd: most of the atoms sit on the gold, a few are in the gas, and the two numbers hardly change. What do you mean when there is one atom?

## A share turns into a chance {#sec:edg-chance}

Take the simplest case, a substance between two liquids that do not mix. Chapter 8 of this volume has a sign for it, $D_\mathrm{r}$: how much of the substance is in the upper liquid, divided by how much is in the lower one. Let both layers be equally large, and let $D_\mathrm{r}$ be 4.

With a thousand million molecules this is a sentence about a share. Four of five are above, one of five is below. Look again after a minute, and the share is the same, although single molecules have gone up and down all the time.

With one molecule there is no share. At each moment it is above *or* below. If you ask where it is, the answer is never "0.8 above". But the sentence still has a meaning, and it even has two. If you watch the one molecule for a long time, it spends 80 percent of the time above. If you look once, you find it above with a chance of 80 percent.

$$ p = \frac{D_\mathrm{r}}{1 + D_\mathrm{r}} $$ {#eq:edg-chance}

::: figure fig:edg-chance-share {fig=p10-12-chance-in-place-of-share width=1}
Two ways to the same number. Left, many molecules and one look: 80 of 100 are above. Right, one molecule and 100 looks: it was above in 80 of them. Both pictures are invented, with a ratio of 4.
:::

::: model mod:edg-one-atom (What a constant means for one atom) {lean="none: a rule of reading, with its conditions"}
A constant that says how a crowd is shared between two places says for one atom how likely each place is. This holds if two things are true: the atom changes its place *many times* before we look, and nothing else happens to it on the way.
:::

The second look at the rule shows its weak spot. *Many times.* A crowd has time, for if one molecule is slow, others are fast. One atom with a short life has no time. If it changes its place only once or twice before it decays, then where you find it tells you where it came from, and nothing about the constant.

::: example ex:edg-ten-tries (Ten atoms, one after the other)
*The question.* With $D_\mathrm{r} = 4$ ten atoms come one after the other. Each one is found above or below. How many do you expect above, and how far may the count be off?

*Guess first.* Eight. Always eight?

*Work.* The chance of an atom to be above is $4/5 = 0.8$. The chance of exactly 8 of 10 is given by @eq:cha-binomial: $45 \times 0.8^8 \times 0.2^2 = 0.30$. For 7, 8 or 9 together it is $0.20 + 0.30 + 0.27 = 0.77$.

*Read backwards.* You do not know $D_\mathrm{r}$, and you find 7 of 10. Then your best value is $7/3 = 2.3$, and not 4. With 9 of 10 it is 9. So ten atoms fix a constant within a factor of two or three, and no better.

*Look back.* For a chemist who is used to four digits this is painful. For somebody who asks "more like lead or more like radon?" it can be enough, because these two differ by far more than a factor of three.
:::

## How many tries does it get? {#sec:edg-many-tries}

An atom of flerovium lives for two seconds. That sounds like no time for anything. For an atom it is an age. Let us count how often it can touch a wall.

::: example ex:edg-how-many-touches (Touches in one second)
*The question.* An atom of flerovium-289 flies in a flat channel at 21 °C. The two walls are 1 mm apart. How often does it touch one of them?

*The gap is our assumption.* It has the right size, and we use it for all sums of this chapter.

*Speed.* The mean speed is $\bar v = \sqrt{8RT/(\pi M)}$, with $M$ as the molar mass this time, 0.289 kg/mol (@sec:one-molecule-on-its-way). So $\bar v = \sqrt{8 \times 8.314 \times 294 / (3.142 \times 0.289)} = 147$ m/s. A heavy atom is a slow one, and still it is faster than a racing car.

*Way.* Between two flat walls an atom covers on average twice the gap from one touch to the next, because it flies at a slant. That is 2 mm.

*Time between two touches.* We call it $\tau_\mathrm{g}$, the time in the gas: $\tau_\mathrm{g} = 0.002/147 = 1.4 \times 10^{-5}$ s. So it touches a wall 73,000 times in a second, and about 150,000 times in two seconds.

*Look back.* There are other atoms of gas in the channel, and they knock it about. The way gets crooked, but on average the number of touches stays the same.
:::

Each touch is a try. The wall asks 150,000 times: do you want to stay? One answer would be an accident. The sum of 150,000 answers is a property.

::: figure fig:edg-many-tries {fig=p10-12-one-atom-many-tries width=1 interactive=one-atom-many-tries}
One atom in a channel, drawn step by step with the help of chance numbers. It touches the wall, sits for a while, leaves, and is carried on by the gas. In the reader you go from touch to touch. After many touches the share of the time on the wall comes to rest near one value. A model with invented numbers.
:::

This is the answer to a doubt that many people have, and it is a fair one. An atom has no colour, no hardness and no melting point. These belong to a crowd. But it has bonds, or it refuses them. It has a hold on a wall, and it has an energy that it takes to pull it off. The chemistry is there with the first atom. What needs the crowd is our eye.

## A short list for a short life {#sec:edg-short-list}

What can one do with an atom that lives for two seconds and has no other atom beside it? A question fits if it needs little time and gives an answer from each atom by itself.

::: figure fig:edg-short-list {fig=p10-12-short-life-short-list width=1}
Six questions that chemists ask of a new element. Three of them have an answer for single atoms with a short life, and three need a piece.
:::

*Where does it stick?* This is the oldest question of the kind, and the one that has worked best. Most of the chemistry that is known of the superheavy elements comes from places in a channel or a column.

*Does it go into this liquid or into that one?* This has been done with rutherfordium, dubnium and seaborgium [@steinegger2021]. It needs isotopes that live for some seconds and a machine that does the same small step again and again.

*Which molecule is it?* Until a short time ago nobody could answer this. One saw an atom arrive, and what hung on it had to be guessed. In 2025 a group reported molecules of nobelium, element 102, that they had weighed one by one [@pore2025]. The mass says what is on the atom.

And who tells us that the atom was there at all? The atom does, when it dies. Its decay sends out an alpha particle. The energy, the time and the clicks that follow at the same place tell together which nucleus it was (@sec:edg-decay-tells). This is the last thing the atom does, and it is the only thing that we see.

::: check chk:edg-one-atom
1. @fig:edg-check-one lists six words. Which of them make sense for a single atom?
2. With $D_\mathrm{r} = 9$ you look at one atom once and find it in the lower liquid. Was the constant wrong?
3. An atom touches a wall 73,000 times in a second. One isotope of an element has a half-life of 2.5 ms. About how many touches does an atom of it get in one half-life?
4. Why can you not find the melting point of flerovium by watching more single atoms?
:::

::: figure fig:edg-check-one {fig=p10-12-check-one-or-many width=1}
For question 1. Which word belongs to one atom, and which one needs a crowd?
:::
