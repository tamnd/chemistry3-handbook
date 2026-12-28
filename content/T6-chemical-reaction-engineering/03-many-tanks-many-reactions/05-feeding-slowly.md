---
title: Feeding slowly
---

A tank keeps a level low because it thins the feed at once. You can also keep a level low by hand. Do not give everything at the start. Give it slowly.

::: figure fig:sel-slow-feed {fig=t6-03-slow-feed width=1}
A stirred vessel with all of A in it. The partner D comes in slowly and is used up near the place where it falls in. Not to scale, and not a drawing to build from.
:::

::: definition def:sel-semi-batch (Semi-batch operation) {lean="none: a definition, with nothing to prove"}
In **semi-batch operation** a stirred vessel starts with one part of the reactants, and another part is fed in while the reaction runs. Nothing flows out before the end.
:::

It is half a batch and half a tank. Like a batch it has a beginning and an end, and like a tank it has a pipe that runs. The balance has one term more than the batch of Chapter 1. For the partner D it says: what is there changes by *what is fed minus what reacts*.

## Keep the partner scarce {#sec:sel-scarce}

Let A and D make the wanted B. But two D can also find each other and make C:
$$ \mathrm{A} + \mathrm{D} \to \mathrm{B}, \qquad 2\,\mathrm{D} \to \mathrm{C}. $$
The wanted road is of first order in D, and the unwanted one is of second order. By @prop:sel-high-or-low we want D at a low level. A may be high, for it only helps.

If you pour in all of D at the start, its level is as high as it can be. If you feed it over fifty minutes, each portion meets a sea of A and is gone before the next one comes.

::: figure fig:sel-level-of-the-scarce-one {fig=t6-03-level-of-the-scarce-one width=1 interactive=sel-slow-feed-slide}
The level of D in the vessel. All at once: it starts at 1 mol/L and falls. Over 20 minutes: it never gets above 0.04 mol/L. The amount of D is the same. In the moving version you choose how long the feed takes.
:::

::: example ex:sel-drop-by-drop (How slow is slow enough?)
*What we know.* An invented pair. The vessel holds 2 mol/L of A, and it gets 1 mol of D for each litre in all. The wanted rate is $k\,c_\mathrm{A}c_\mathrm{D}$ with $k = \qty{1}{L/(mol.min)}$. D is lost at the rate $k'c_\mathrm{D}^2$ with $k' = \qty{4}{L/(mol.min)}$. The feed is so rich that the volume hardly grows. How much of D becomes B?

*Estimate.* Feed over 50 minutes. Then 0.02 mol/L of D comes in each minute, and nearly all of it is used at once. So $k\,c_\mathrm{A}c_\mathrm{D} = 0.02$. At the start this gives $c_\mathrm{D} = 0.02/2 = 0.01$ mol/L, and at the end, where only 1 mol/L of A is left, 0.02 mol/L.

*What is lost?* The loss divided by the wanted rate is $4c_\mathrm{D}/c_\mathrm{A}$. It is $4 \times 0.01/2 = 0.02$ at the start and $4 \times 0.02/1 = 0.08$ at the end. In the mean we lose about 4 percent.

*Compute.* A program that follows the balance minute by minute gives these numbers:

| Feed over, in minutes | 0 | 5 | 20 | 50 | 100 |
| --- | ---: | ---: | ---: | ---: | ---: |
| highest level of D, mol/L | 1 | 0.11 | 0.04 | 0.02 | 0.01 |
| share of D that becomes B | 0.53 | 0.82 | 0.93 | 0.965 | 0.98 |
| highest wanted rate, mol/(L min) | 2 | 0.16 | 0.05 | 0.02 | 0.01 |

*Look back.* The estimate said 4 percent, and the program says 3.5. Poured in at once, nearly half of D is lost.
:::

The last line of the table is a present that we did not ask for. Most reactions of this kind give off heat, and they give it off at the rate at which they run. Fed over 20 minutes, the vessel makes its heat over 20 minutes. Poured in at once, it makes much of its heat in the first moments. *Feeding slowly spreads the heat over the time*, and the pump sets the pace, not the reaction.

## The condition {#sec:sel-condition}

All of this rests on one sentence: *what comes in is used up at once.*

Is it always true? Suppose the vessel is too cold, or the stirrer stands still, or the catalyst is missing. The pump does not know. It goes on, and D is not used. It collects. After a while the vessel holds just what we wanted to avoid, all of D at once, and now somebody warms it up. The feed looks calm, and nothing on it tells you what has piled up.

So slow feeding is safe only as long as the reaction keeps pace, and this must be *measured* and not believed. For this reason a plant does not lean on the slow pump. Section 6.6 shows how several layers that do not depend on each other are put behind it, and why one layer is never enough.

> **An idea and not an instruction.** This page explains why plants feed slowly. It is no guide for a vessel of your own. At home there is nothing to try here: no mixture, no dropping, no "slowly, then it is safe". If the reaction does not keep pace, dropping does not protect you.

::: check chk:sel-slow
1. In @fig:sel-slow-feed, which of the two partners must be scarce, and why not the other one?
2. The feed takes twice as long. What happens to the level of D and to the share that is lost, about?
3. The stirrer has stopped, and the pump runs on. What is in the vessel after an hour that was not there on other days?
:::
