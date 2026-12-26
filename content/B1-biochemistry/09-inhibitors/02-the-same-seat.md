---
title: The same seat
---

Two guests and one chair. If both are in the room, who sits? It depends on two things: how many there are of each, and how long each one stays once it is seated. That is nearly the whole theory. The rest is counting.

## Count the seats again {#sec:inh-count-again}

::: definition def:inh-competitive (Competitive inhibition) {lean="none: a definition"}
In **competitive inhibition** the enzyme can hold the inhibitor or the substrate, and never both at once. The strength of the inhibitor is told by the *inhibition constant* $K_\mathrm{I}$. This is the concentration at which it takes half of the pockets when there is no substrate.
:::

A small $K_\mathrm{I}$ means a guest that sits firmly: little of it is enough. Its unit is that of a concentration, like the unit of $K_\mathrm{M}$.

::: derivation der:inh-same-seat (The law with a rival) {lean="none: a count of seats, as in @der:mmk-with-products"}
A pocket is empty, or it holds S, or it holds the inhibitor I. Let $e$ be the share of the empty ones. For each empty pocket there are $[\mathrm{S}]/K_\mathrm{M}$ pockets with S, as in @der:mmk-law. And there are $[\mathrm{I}]/K_\mathrm{I}$ pockets with I, because at $[\mathrm{I}] = K_\mathrm{I}$ as many hold I as are empty. All shares together make one:
$$ e\left(1 + \frac{[\mathrm{S}]}{K_\mathrm{M}} + \frac{[\mathrm{I}]}{K_\mathrm{I}}\right) = 1. $$
Only the pockets with S make product. Multiply above and below by $K_\mathrm{M}$:
$$ r = r_\mathrm{max}\,\frac{[\mathrm{S}]}{[\mathrm{S}] + K_\mathrm{M}\left(1 + [\mathrm{I}]/K_\mathrm{I}\right)}. $$ {#eq:inh-same-seat}
:::

Compare this with the law without a brake, @eq:mmk-law. One thing has changed. Where $K_\mathrm{M}$ stood, there is now a larger number, the *apparent* Michaelis constant:
$$ K_\mathrm{M,app} = K_\mathrm{M}\left(1 + \frac{[\mathrm{I}]}{K_\mathrm{I}}\right). $$ {#eq:inh-apparent-km}

The highest rate has not changed at all. With the products of invertase we wrote $1 + a[\mathrm{P}]$ for the bracket. It is the same thing, and $a$ was the sum of two terms $1/K_\mathrm{I}$, one for each product.

::: example ex:inh-fructose (Test it on the tubes of 1913)
Invertase has $K_\mathrm{M}$ = 16.7 mmol/L, and for fructose $K_\mathrm{I}$ = 58.8 mmol/L. A tube has 83.3 mmol/L of sucrose. How much slower does it start with 83.3 mmol/L of fructose in it?

*Solution.* Without fructose the share of the highest rate is $83.3/(83.3 + 16.7) = 0.833$. With it the apparent constant is
$$ K_\mathrm{M,app} = \qty{16.7}{} \times \left(1 + \frac{\qty{83.3}{}}{\qty{58.8}{}}\right) = \qty{40.4}{mmol/L}, $$
and the share is $83.3/(83.3 + 40.4) = 0.673$. So the tube without fructose starts $0.833/0.673 = 1.24$ times as fast.

*Check.* With a ruler on their curves the authors found 1.26. The constant 58.8 is a mean from several such tubes, so 1.24 and 1.26 are as near as one may hope. The same sum for glucose, with 91 mmol/L, gives 1.15, and they found 1.18.
:::

## Pockets and curves {#sec:inh-pockets-and-curves}

What does more substrate do now? Think of the chair first. The more guests of kind S there are at the door, the more often one of them is the next to sit down. With a hundred S for each I the brake hardly ever gets a turn (@fig:inh-same-or-other).

::: figure fig:inh-same-or-other {fig=b1-09-same-seat-other-seat width=1}
The same twelve enzymes at little and at much substrate (computed shares; the places are drawn by chance). *Top row:* a brake on the same seat. *Bottom row:* a brake on another seat, for the next section. Beside each row stand its curve and the two moments on it.
:::

Look at the top row. At little substrate most seats are taken by the brake. At much substrate the brake has been pushed out, and nearly all pockets work. So the curve with the brake lies far below the other one on the left, and on the right the two come together (@fig:inh-more-wins).

::: figure fig:inh-more-wins {fig=b1-09-more-substrate-wins width=0.97}
A brake on the same seat, in amounts of 0, 2 and 5 times its $K_\mathrm{I}$. All three curves go to the same highest rate. The dots mark half of it. They move to the right, by the factors 3 and 6.
:::

This answers the question from the start: with a large excess of substrate the rate comes back *nearly to the full rate*. If you chose "about half", you may have thought that the brake keeps its seats. It does not keep them. Each molecule of I leaves after a short time, and then the crowd at the door decides who comes next.

How large must the excess be? To reach 90 percent you need nine times the apparent constant. With $[\mathrm{I}] = 5K_\mathrm{I}$ this is 54 times $K_\mathrm{M}$. The brake can be beaten, but the price goes up with each molecule of it.

::: figure fig:inh-slide {fig=b1-09-slide-inhibitor width=0.97 interactive=slide-inhibitor}
The invented inhibitor "I" at two amounts, on the same seat and on another seat. The dashed curve is the enzyme without it. On the screen you change the amount and the kind. Watch the height at the right end and the place of the half.
:::

Do one thing with @fig:inh-slide. Set the brake to the same seat, and take more and more of it. Cover the right half of the picture with your hand. The curve sinks, as if the enzyme were getting worse. Now take the hand away.

## A straight line for the constant {#sec:inh-line}

How do you measure $K_\mathrm{I}$? You have to do what you did for $K_\mathrm{M}$, several times over. Take one amount of the inhibitor, measure the rate at five amounts of substrate, and find the apparent $K_\mathrm{M}$. Do it again with other amounts of the inhibitor. @eq:inh-apparent-km says what to expect:
$$ K_\mathrm{M,app} = K_\mathrm{M} + \frac{K_\mathrm{M}}{K_\mathrm{I}}\,[\mathrm{I}]. $$
This is a straight line. It meets the upright axis at $K_\mathrm{M}$. Where is $K_\mathrm{I}$? Go up to twice $K_\mathrm{M}$ and read the amount of inhibitor below (@fig:inh-line). There the bracket is two, so $[\mathrm{I}]$ is $K_\mathrm{I}$.

::: figure fig:inh-line {fig=b1-09-apparent-km-line width=0.97}
The apparent $K_\mathrm{M}$ of invertase against the amount of one product, computed with the constants of 1913. Each line doubles its height at the $K_\mathrm{I}$ of that product. Fructose has the steeper line, so it is the stronger brake of the two.
:::

If the dots of a real measurement lie on such a line *and* the highest rate has stayed the same, a competitive inhibitor explains both. If they do not, something else is going on.

There is a shorter way, and Michaelis and Menten used it. Measure one rate with the inhibitor and one without it, at the same substrate, and compute $K_\mathrm{I}$ from the ratio. It costs two tubes and not twenty-five. But it *assumes* that the brake is competitive. How can you test this with few tubes? Use the same amount of brake with less substrate. If the seats are shared, the brake must then get stronger.

::: example ex:inh-less-sugar (The brake against less sugar)
In other tubes the authors took only 41.6 mmol/L of sucrose, and again about 83 mmol/L of fructose. What factor does the law foretell? What did they find?

*Solution.* Without fructose the share is $41.6/(41.6 + 16.7) = 0.714$. With it $41.6/(41.6 + 40.4) = 0.507$. The factor is 1.41. They found 1.43 in one pair of tubes and 1.33 in another. With twice as much sugar it had been 1.26.

*Check.* The same fructose slows the enzyme more when there is less sugar. A brake on a seat of its own would not care, as the next section shows. The two values 1.43 and 1.33 also tell you how good a ruler on a curve is: about 0.05 either way.
:::

::: figure fig:inh-check-which {fig=b1-09-check-which-brake width=0.97}
For the check below. An enzyme without a brake and with two different ones, *A* and *B* (invented).
:::

::: check chk:the-same-seat
1. Which of the two brakes in @fig:inh-check-which sits on the seat of the substrate? How do you see it?
2. Read $K_\mathrm{M}$ and the apparent $K_\mathrm{M}$ for this brake. There was 1.0 mmol/L of it. What is its $K_\mathrm{I}$?
3. Finish the sentence: "At $[\mathrm{I}] = K_\mathrm{I}$ I need \_\_\_\_ times as much substrate for the same rate."
4. An enzyme has a competitive brake at $3K_\mathrm{I}$. The substrate is at $K_\mathrm{M}$. What share of the highest rate is left?
:::
