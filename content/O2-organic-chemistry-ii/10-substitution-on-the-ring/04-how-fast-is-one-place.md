---
title: How Fast Is One Place?
---

*Where* was the first question. *How fast* is another one, and it is easy to mix them up. Three drawings compare three places on one ring. To compare two rings you need a clock and a second ring that never changes, and this ring is benzene.

## Four rings and a clock {#sec:dir-clock}

@fig:dir-speed-line has four rings with the smallest newcomer, the hydrogen ion. Each number says how many times faster the whole ring reacts than benzene.

::: figure fig:dir-speed-line {fig=o2-10-speed-line width=1}
Four rings on one scale. Each step to the right is ten times faster. The numbers are worked out from the table of Taylor for the exchange of hydrogen in a strong acid. Look at the distance between anisole and benzene, and then at chlorine on the other side.
:::

Anisole, with $\ce{OCH3}$, is 56,000 times as fast as benzene. What benzene does in one day, anisole does in one and a half seconds. Toluene is 150 times as fast. Chlorobenzene is 26 times slower than benzene. So a single guest can move the clock by almost five powers of ten in the one direction and by one or more in the other.

What makes a ring fast? The answer is in the ion again. If the guest gives electrons to a ring that carries a plus, all passes get lower. If he pulls them away, all get higher. A guest that makes the ring faster than benzene is called *activating*, and one that makes it slower *deactivating*. For us "faster" and "slower" are enough.

For most guests the two questions have answers that go together. Helpers make the ring fast and send to *ortho* and *para*. Guests that harm make it slow and send to *meta*. It would be so nice if this were all.

## Chlorine does both {#sec:dir-halogen}

Look at chlorobenzene. It is slow, slower than benzene. So the newcomer should go to *meta*. The measurement says 30 % *ortho*, 1 % *meta* and 69 % *para*. Slow, and yet *ortho* and *para*. How can one guest say both?

Because chlorine does two things, and they reach differently far. Through the σ bond it pulls, for it holds electrons more firmly than carbon does. This pull goes to the whole ring and makes every place poorer. All passes rise. But chlorine has lone pairs as well. When the plus stands right under it, one of the pairs can come down and help. This help reaches *ortho* and *para* only. So the pull decides about the clock, and the pair decides about the place.

::: figure fig:dir-push-pull {fig=o2-10-push-and-pull-at-once width=1}
Chlorine on a ring. The brown arrows are the pull through the σ bond, and it goes to all places. The blue curve is the pair that comes down, and it helps only where the plus stands under the guest.
:::

Oxygen does the same two things. Why is anisole then fast and not slow? It is a question of size. A pair of oxygen lies in the same shell as the π cloud of carbon and fits well over it. The pair of chlorine is in a larger shell and fits badly. So oxygen gives much and pulls much, and giving wins. Chlorine gives little, and pulling wins for the clock.

::: figure fig:dir-speed-and-place {fig=o2-10-speed-and-place width=1}
Two questions, two columns. For each guest ask first how fast, and then where. In three of the four rows the two answers go together. Find the row where they do not.
:::

::: check chk:dir-two-questions
1. Somebody writes: "Anisole takes up H 56,000 times as fast as benzene." Which of the two questions does this answer, and what is still open?
2. In @fig:dir-speed-line chlorobenzene stands left of benzene. Can you read from this where the newcomer goes?
3. The guest $\ce{N(CH3)3+}$ has no lone pair. Is there any place on the ring where it can help the plus?
:::

## One place at a time {#sec:dir-factor}

There is something unfair in our numbers. Toluene is 150 times as fast as benzene. But the *meta* places hardly take part, and the *para* place does half of the work by itself. How much faster is this one place than one place of benzene?

::: derivation der:dir-share-to-factor (From a share to a factor) {lean="none: a definition of a ratio, solved for one place"}
Let $r$ be the speed of the ring with the guest, divided by the speed of benzene. Benzene has six equal places, so each of them does one sixth of its speed. In numbers, one place of benzene has the speed $1/6$ when the whole ring has the speed 1.

On the ring with the guest, a part $x$ of all newcomers goes to one kind of place. This kind has $n$ places, with $n = 2$ for *ortho*, 2 for *meta* and 1 for *para*. So one place of this kind has the speed $r\,x/n$. Divide by the speed of one place of benzene:
$$ f = \frac{r\,x/n}{1/6} = \frac{6\,r\,x}{n}. $$ {#eq:dir-factor}
The number $f$ is the **partial rate factor** of the place. We call it the factor of the place.

Going back is as easy. The six places of benzene become two, two and one, so
$$ r = \frac{2 f_o + 2 f_m + f_p}{6}. $$ {#eq:dir-speed}
*Limit.* All newcomers must go to the ring, each molecule must take only one, and the products must not change places afterwards. If the reaction runs back and forth for long, the shares belong to the valleys and not to the passes.
:::

::: example ex:dir-factor
**The factors of toluene.** *Toluene exchanges hydrogen 150 times as fast as benzene. The shares are 48.7 % ortho, 1.36 % meta and 50.0 % para. What is the factor of each place?*

*Solution.* With @eq:dir-factor,
$$ f_o = \frac{6 \times 150 \times \qty{0.487}{}}{2} = 219, \qquad f_m = \frac{6 \times 150 \times \qty{0.0136}{}}{2} = \qty{6.1}{}, \qquad f_p = 6 \times 150 \times \qty{0.500}{} = 450. $$

*Check.* These are the numbers of Taylor's table: 219, 6.1 and 450 [@taylor1968]. In truth he measured them directly, one place after the other, and we worked out the shares and the 150 from them with @eq:dir-speed. So the check shows only that our two equations fit together.
:::

Now look at the middle one. The factor of a *meta* place is 6.1. It is more than 1. A newcomer comes to a *meta* place of toluene six times as often as to a place of benzene. "Methyl keeps the newcomer away from *meta*" is therefore wrong. Methyl helps everywhere, and at *meta* it helps least. The shares hid this. A share says who wins, and a factor says how the place is doing.

::: figure fig:dir-factors {fig=o2-10-shares-to-factors width=1}
Shares above and factors below, for three rings. In the lower part the scale goes in powers of ten, and the thick line at 1 is a place of benzene. For toluene all bars go up from the line. For chlorobenzene all go down. For anisole the *meta* bar is hardly to be seen.
:::

And here is a small thing that our nine drawings did not promise. Why does methyl help at *meta* at all, when no drawing puts the plus under it? Remember the shares of the plus in the ion. The places in between had 0.16 each, and not zero. A guest there gives a little help to a little charge.

Anisole has a larger surprise at the same place. Oxygen pulls, and no drawing lets its pair reach the plus from *meta*. From the pull by itself you would expect a factor below 1. But 3.3 was measured. So even there a little of the pair must arrive, more than the pull takes away. This is a guess with a reason, and not a proof.

A factor can be turned into a height. You did it in O1 with two rates (@der:hil-ratio-from-difference). The factors were measured at 70 °C, so the sum needs this temperature. A factor of 450 means a pass that is
$$ RT \ln 450 = \qty{2.853}{} \times \qty{6.11}{} = \qty{17.4}{kJ/mol} $$
lower than for one place of benzene. For *ortho* it is 15.4, and for *meta* 5.2. For anisole the *para* pass is lower by 34.7 kJ/mol. For chlorobenzene *para* is higher by 5.2 and *meta* by 19.7. These few kilojoules make all the difference between one product and another.

::: figure fig:dir-slider {fig=o2-10-factor-slider width=1 interactive=factor-slider}
Set the speed of the ring and the shares of the three places. The factors appear below, with the line for a place of benzene. Try to make a ring that is slower than benzene and sends to *para*. Then try to make a ring that is fast and sends to *meta*. You can set it, but do you know a guest that does it?
:::

## What one number cannot do {#sec:dir-limits}

Would these factors be right for bromine too? The order would be, and the numbers would not. A choosy newcomer makes the differences larger, a greedy one makes them smaller. It is the same thing as with the two atoms of O1 that pick a hydrogen atom: the one with the late pass is the choosy one. For lines through many guests and many newcomers there is a whole method, and it belongs to O3. Here you keep the order, and you do not carry a factor from one newcomer to another.

::: check chk:dir-order
@fig:dir-check-order has five rings.

1. Put them in the order of their speed, the fastest first.
2. For each one say where the newcomer goes.
3. For which one do the two answers not go together?
4. A ring is 10 times as fast as benzene, and it sends 60 % to *para*. What is the factor of the *para* place?
5. A ring has the factors 0.5, 0.1 and 2. Is it faster or slower than benzene?
:::

::: figure fig:dir-check-order {fig=o2-10-check-order-the-rings width=1}
Five rings for the check question: A chlorobenzene, B anisole, C benzene, D methyl benzoate, E toluene.
:::
