---
title: What may swing
---

Let us begin with the teacher's law. In a closed vessel at a fixed temperature and pressure the Gibbs energy of the mixture falls while anything reacts, and at the lowest point the reaction stops (@der:ext-one-minimum). This is the second law of thermodynamics, spoken in the language of a flask. Nobody has found an exception, and this chapter has none either.

## A pendulum is another thing {#sec:osc-pendulum}

When we hear "back and forth", we think of a pendulum. It hangs high on one side, falls, runs through its lowest place and climbs on the other side. Why does it not stop at the bottom? Because it is fast there. It has a mass, and the speed carries it on.

A reaction has nothing like that. Its rate depends on the mixture as it is now, and not on how fast it was a second ago. At the lowest point the forward and the reverse step are equally fast, and nothing carries the mixture on.

::: figure fig:osc-pendulum {fig=p4-14-pendulum-is-another-thing width=1}
A pendulum is fastest at its lowest place and runs through it. A mixture in its valley has no push left at the lowest place, and it stays there.
:::

::: law law:osc-no-crossing (No way back in a closed vessel) {lean="none: a consequence of the second law of thermodynamics"}
In a closed vessel at constant temperature and pressure the Gibbs energy falls as long as anything reacts:
$$ \frac{\mathrm{d}G}{\mathrm{d}t} < 0. $$ {#eq:osc-only-down}
So a composition that the mixture has left never comes back, and the mixture never swings through its state of rest.
:::

The second sentence follows from the first in one step. The Gibbs energy belongs to the composition: the same amounts at the same temperature and pressure have the same $G$. If a composition came back, its old value of $G$ would come back too. But $G$ has fallen since.

So the teacher is right in one thing. No closed mixture can go from state 1 to state 2 and back to state 1.

## Read the law once more {#sec:osc-read-again}

*A composition never comes back.* The composition is the list of **all** amounts. The law says that the whole list never repeats. Does it say that no single number of the list may go up and down?

It does not. Take a day of walking down from a mountain hut. Your height above the sea only falls. Your distance to the left or right of the path may go back and forth a hundred times. No law of height forbids it.

In a mixture the way is the same. The Gibbs energy is the height. A hidden substance, present in small amounts, is the step to the left and right. While much fuel burns slowly, a trace of something else can rise and fall, as long as the total goes down.

Is this only a nice picture? We should build a case and check it. Here are three steps, each with its reverse, so that a real state of rest exists:
<!-- chb:allow Q002 a scheme with letters: the last step turns one substance into another -->
$$ \ce{A + X <=> 2X}, \qquad \ce{X + Y <=> 2Y}, \qquad \ce{Y <=> P}. $$

X makes more X from the fuel A. Y makes more Y from X. And Y turns into the product P. @sec:two-equations-of-lotka looks at this set closely. For now we let a program take it forward in small steps of time. It starts with 0.96 of A and 0.02 each of X and Y, and each step has an equilibrium constant of 1000.

::: figure fig:osc-down-the-hill {fig=p4-14-down-the-hill-with-waves width=1}
A closed vessel in a model. The upper graph has the two hidden substances, in parts of the whole. They swing ten times while you watch. The lower graph has the Gibbs energy of the same mixture, counted from pure A. It falls in each of the 3000 steps that we kept, from −0.6 to −17.3 $RT$.
:::

There it is. Two substances go up and down ten times, and the Gibbs energy knows nothing of it. It falls the whole time. No law is broken, and no law was ever in danger.

::: definition def:osc-oscillating-reaction (Oscillating reaction) {lean="none: a definition, with nothing to prove"}
In an **oscillating reaction** the amounts of some substances between the start and the end rise and fall again and again, while the reaction as a whole runs one way.
:::

## What the fuel does {#sec:osc-fuel}

And your prediction? @fig:osc-fuel has the fuel of the same run.

::: figure fig:osc-fuel {fig=p4-14-starting-stuff-goes-down width=1}
The fuel A in the same vessel. The marks show the moments at which X is at a peak. The curve is a stair with worn steps: a little steeper at each peak, a little flatter between them, and never upwards.
:::

At the ten peaks there are 0.95, 0.83, 0.73, 0.63, 0.54, 0.46, 0.38, 0.32, 0.26 and 0.20 of A. The fuel falls in each round, and it never rises. If you drew it as a wave that climbs back to its old height, you drew a mixture that makes its own fuel back. Nothing in the vessel can pay for that.

Look at the times too. The peaks stand at 0.7, 9.4, 18.8, 28.8 and so on, and the tenth stands at 112. The gaps grow from 8.7 to 17.7. The rounds get slower, because each has less fuel than the one before. A swing in a closed vessel ages.

So we have three rules, and you will need them for the rest of the chapter.

1. *Never the balance.* No mixture swings about its state of rest.
2. *Always the hidden ones.* Substances between start and end may swing. The fuel only falls and the end product of the whole only rises, if you count each with all the hidden matter that came from it or will become it.
3. *Only far from rest.* While much fuel is left, there is room on the hill for steps to the side. Near the lowest point there is none.

::: derivation der:osc-near-rest (Why nothing swings near the rest) {lean="none: a sketch for one hidden pair, with the principle of detailed balance as an assumption"}
Look at two hidden substances close to rest, and call their distances from rest $u$ and $v$. Near the lowest point the hill is a bowl, $G - G_\mathrm{min} \approx \tfrac12(\alpha u^2 + \beta v^2)$ with positive $\alpha$ and $\beta$, when we choose the two suitably.

*Step 1.* A swing about the rest is a way that goes round it: $u$ is at its largest when $v$ passes zero, and so on. Such a way needs a turning part in the equations, one that pushes $v$ up when $u$ is positive, and pushes $u$ down when $v$ is positive.

*Step 2.* At rest each step runs as fast forward as backward. Chemists call this the principle of detailed balance. It makes the push of $u$ on $v$ and that of $v$ on $u$ equal, when we measure both in the units of the bowl.

*Step 3.* Equal pushes have the same sign, and a turning part needs opposite signs. So there is no turning. Each distance is a sum of falling exponentials. It may pass zero once, but it does not swing.
:::

This is a sketch and no full proof. Zhabotinsky, whom you will meet in @sec:in-a-dish-and-in-history, puts the result in one sentence: detailed balance forbids oscillations near equilibrium, so they need a system far from it [@zhabotinsky2007].

## Closed and fed {#sec:osc-closed-and-open}

In a closed flask the show must end. If you want it to go on, feed it: let fresh fuel run in and old liquid run out, at the same pace. Then the mixture stays far from rest for as long as you pay for the fuel. Such a tank with a stirrer is the usual tool for this kind of work [@field2007], and P17 looks at networks of steps in such tanks.

::: figure fig:osc-closed-open {fig=p4-14-closed-and-open width=1}
Two models. On the left the closed vessel of @fig:osc-down-the-hill, followed until the waves die. On the right a tank that is fed, with a swing that has no end. The tank is a model of @sec:a-loop-that-all-ways-reach, in which the fuel is held constant.
:::

You are such a tank. Your heart has beaten since before you were born, and it does not sit in a closed vessel. You had breakfast.

::: check chk:what-may-swing
1. @fig:osc-check-may-swing has four curves. Somebody says that each of them comes from a closed vessel. Which of them can be true?
2. "The mixture goes back to its start in each round, because the colour comes back." What is wrong with the word *start*?
3. In the closed vessel of the model the gap between two peaks grew from 8.7 to 17.7. What would you see in a tank that is fed?
:::

::: figure fig:osc-check-may-swing {fig=p4-14-check-may-it-swing width=1}
For question 1. Four curves of a closed vessel, against the time. All of them are invented.
:::
