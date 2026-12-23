---
title: Another way
---

A river runs slowly through a narrow gate. Somebody opens a second gate beside it. What happens to the first one? Nothing. It still lets through what it let through before. *The two streams add.*

A helper is a second gate. It does not touch the old way, and it does not push anybody. It is there, and some molecules take it. @fig:hel-more-hills has both ways on one page.

::: figure fig:hel-more-hills {fig=p4-11-another-way-with-more-hills width=1}
Two ways from the same start to the same end. The old way has one high hill, and it is still open. The new way has three low hills with two valleys, and in each valley the helper holds on to something. Invented heights.
:::

Look at the old hill in @fig:hel-more-hills. It did not sink. People say "a catalyst lowers the activation energy", and then they see one hill that goes down. But the hill belongs to the molecules and their bonds, and these are as they were. The new way is another way: *more* steps, more hills, and each of them low. If you take the helper out, the new way is gone and the old one is still there.

You can also see the same thing in three views, in the cup, in a pocket and in a graph (@fig:hel-three-views). This chapter goes from one view to the next all the time.

::: figure fig:hel-three-views {fig=p4-11-three-views-helper width=1}
One helper, three views. Left, the foam. In the middle, a molecule of peroxide in the pocket of an enzyme, drawn as a sketch and not to scale. Right, the oxygen against the time, with the yeast and without it.
:::

## Two rates, one sum {#sec:hel-one-sum}

Let A turn into B in water, all by itself, with the constant $k_0$. A helper C is there too. The new way needs a meeting of A with C, so its rate is $k_\mathrm{c}[\mathrm{C}][\mathrm{A}]$. Each molecule of A goes by one way or by the other. So the rates add.

::: law law:hel-ways-add (Ways add) {lean="none: a sum of rates of steps that do not touch each other"}
If A can react by itself and with a helper C, and the two ways do not disturb each other, then
$$ r = k'[\mathrm{A}], \qquad k' = k_0 + k_\mathrm{c}[\mathrm{C}]. $$ {#eq:hel-ways-add}
The share of the reaction that takes the new way is
$$ w = \frac{k_\mathrm{c}[\mathrm{C}]}{k_0 + k_\mathrm{c}[\mathrm{C}]}. $$ {#eq:hel-share}
:::

@fig:hel-ways-add has the sum as water: one tank, two pipes. The helper comes back after each round, so $[\mathrm{C}]$ stays the same for the whole run. That is why $k'$ is a constant, and the reaction has order one in A, as if nobody helped.

::: figure fig:hel-ways-add {fig=p4-11-ways-add width=1}
One tank with two pipes. The thin pipe is always open. The second one gets wider with the amount of the helper. What runs out in a minute is the sum of both.
:::

::: example ex:hel-share (How much helper takes over?)
An invented A has $k_0 = \qty{1.0e-5}{s^{-1}}$, and an invented helper has $k_\mathrm{c} = \qty{0.050}{L/(mol.s)}$. How much helper do you need so that most of A takes the new way?

*Without a helper* the half-life is $\ln 2/(1.0 \times 10^{-5})$ = 69,000 s, or 19 hours.

*Both ways are equal* when $k_\mathrm{c}[\mathrm{C}] = k_0$, so at $[\mathrm{C}] = 1.0 \times 10^{-5}/0.050 = \qty{2.0e-4}{mol/L}$. Now $k'$ is twice as large, and the half-life is 9.6 hours.

*With ten times as much,* $\qty{2.0e-3}{mol/L}$, the new way has the share $10/11$ = 0.91, and the half-life is 1.8 hours.

*With a hundredth of it,* $\qty{2.0e-6}{mol/L}$, only 1 percent takes the new way. You would hardly see it.
:::

So "a catalyst makes a reaction fast" is only half a sentence. It depends on how much is there, and on how fast the old way was. @fig:hel-share-curve has the share for any amount. The amount $k_0/k_\mathrm{c}$ is the middle of it.

::: figure fig:hel-share-curve {fig=p4-11-share-of-the-new-way width=0.8}
The share of the new way against the amount of the helper, for the numbers of @ex:hel-share. The axis goes in powers of ten. A hundredfold change of the helper takes the share from a tenth to nine tenths and a little more.
:::

Turn @eq:hel-ways-add into a plan for measuring. You do several runs with different amounts of the helper, and you draw $k'$ against $[\mathrm{C}]$. You get a straight line. Its slope is $k_\mathrm{c}$. And the place where it starts, at no helper at all, is $k_0$. *You can read the slow old way without waiting for it.* A foot of the line that is not zero says that there is a way without your helper. Or there is a helper that you do not know about: a trace of metal, dust, the wall of the glass.

And if both ways have a barrier? Then the way with the high barrier gains more from heat. @law:war-two-ways has the slope of such a sum, and there is a problem on it at the end (@exr:hel-two-barriers).

## What no helper can change {#sec:hel-the-end}

Now the promise from the first page. Take a reaction that does not go to the end, $\ce{A <=> B}$. It stops where as many go back as forward. Where does it stop with a helper?

::: law law:hel-same-equilibrium (The same end) {lean="none: a consequence of the first two laws of thermodynamics, tested in P2"}
A helper that is the same before and after the reaction changes the rate forward and the rate backward by the same factor. The equilibrium stays where it was:
$$ \frac{k'_\mathrm{f}}{k'_\mathrm{b}} = \frac{k_\mathrm{f}}{k_\mathrm{b}} = K. $$ {#eq:hel-same-k}
:::

P2 has the full reason (@der:cat-same-k). Here is the short one in terms of hills. At the same temperature the balance depends on the start and on the end, on nothing in between. The new way has the same start and the same end (@fig:hel-both-ways-back). If it favoured one direction, you could go forward with the helper and back without it, round and round, and take out energy for nothing.

::: figure fig:hel-both-ways-back {fig=p4-11-both-ways-back width=0.8}
Forward and back over the new way. Both climbs are lower by the same amount, and the step between A and B is as before. Invented heights.
:::

So a good helper for the way forward is always a good helper for the way back. This is useful. Somebody who looks for a catalyst that *makes* ammonia can test metals with the reaction that is easier to measure, in which ammonia *falls apart*. (We come back to that hot wire in @sec:hel-tungsten.)

It also has a hard side. A helper can bring you to the end sooner, and it cannot move the end. No enzyme, no metal and no secret powder makes a mixture give more than its equilibrium. In @fig:hel-helper-meter you can add as much as you like.

::: figure fig:hel-helper-meter {fig=p4-11-helper-meter width=1 interactive=helper-meter}
B against the time in the reaction $\ce{A <=> B}$ with $K$ = 4, for three amounts of a helper. All curves go to 80 percent. In the reader you move the helper, and see the rate, the share of the new way and the end.
:::

::: check chk:another-way
1. A runs with the helper of @ex:hel-share at $\qty{4.0e-4}{mol/L}$. What is $k'$, and which share takes the new way?
2. You draw $k'$ against the helper and get a straight line that starts above zero. What does the start tell you?
3. A powder is sold with the words "gives 20 percent more product, and comes out unchanged". The reaction was already in equilibrium without it. What do you say?
4. Which of the lines in @fig:hel-check-helper can a helper change?
:::

::: figure fig:hel-check-helper {fig=p4-11-check-helper width=1}
For check question 4. Six things that belong to one reaction.
:::
