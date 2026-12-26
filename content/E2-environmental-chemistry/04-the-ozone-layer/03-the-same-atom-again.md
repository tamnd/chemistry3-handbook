---
title: The Same Atom Again
---

## Someone who helps the end {#sec:ozn-helper}

The end of ozone in Chapman's list is slow. An atom of oxygen must hit an ozone molecule, and in the cold most hits do nothing. There is a hill in the way (@sec:fas-energy-profile). So look for somebody who makes the way easier. In 1970 Paul Crutzen proposed the gas NO, and it takes two steps [@crutzen1970]:

$$ \ce{NO + O3 -> NO2 + O2}, $$
$$ \ce{NO2 + O -> NO + O2}. $$

Look at what stands on the right of the second line. There is the NO again, as fresh as at the start. It can go to the next ozone molecule, and to the next.

You know such a helper. It is a catalyst (@def:cat-catalyst): it opens a way with other steps, and at the end it is there as before. NO is one. In 1974 two groups pointed to another one, a single atom of chlorine [@molina1974; @stolarski1974]. It does the same, and faster:

$$ \ce{Cl + O3 -> ClO + O2}, $$ {#eq:ozn-cl-one}
$$ \ce{ClO + O -> Cl + O2}. $$ {#eq:ozn-cl-two}

::: figure fig:ozn-one-chlorine {fig=e2-04-one-chlorine width=1 interactive=one-chlorine}
One chlorine atom on its round. It takes an oxygen atom from an ozone molecule and becomes ClO. A single oxygen atom takes it away again, and the chlorine is free. On the web you go on step by step, and count the ozone that is gone. A drawing.
:::

::: definition def:ozn-catalytic-loss (Catalytic loss of ozone) {lean="none: a definition in words"}
A **catalytic loss of ozone** is a round of reactions in which a radical takes part in the first step and is made again in the last one. The sum of the round has less ozone than before, and as much of the radical.
:::

The word [[radical>]] fits all these helpers. NO, OH, Cl and Br have an electron without a partner (@def:rad-radical), and so have their oxides. This is why they react so easily with ozone.

## Cross out what comes back {#sec:ozn-cross-out}

How do you find out what a round does as a whole? You write the steps below each other and add them up. What stands on both sides is crossed out (@fig:ozn-cross-out).

::: derivation der:ozn-catalyst-comes-back (The helper drops out of the sum)
1. Write a helper as X. The first step is $\ce{X + O3 -> XO + O2}$, and the second is $\ce{XO + O -> X + O2}$.
2. Put all the left sides together, and all the right sides:
$$ \ce{X + O3 + XO + O -> XO + O2 + X + O2}. $$
3. X stands on the left and on the right. So does XO. Cross both out.
4. What is left is
$$ \ce{O3 + O -> 2 O2}. $$ {#eq:ozn-sum}
This is Chapman's end, @eq:ozn-end. And no X is in it, whatever X was.
:::

::: lean der:ozn-catalyst-comes-back
**A computer checked this.** Lean crossed out for itself. Whatever X and XO are, the two steps have the sum of @eq:ozn-sum. For a round of any length the helper drops out of the sum exactly when the last step gives back its first form. This is bookkeeping. It does not say how fast a step is, or that it happens at all.
:::

::: figure fig:ozn-cross-out {fig=e2-04-cross-out width=1}
Three helpers, one sum. In each round the two steps are added. The helper and its oxide stand on both sides and are crossed out. What remains is the same in every line.
:::

::: example ex:ozn-cycle-sum (The same heat by another way)
One round with chlorine gives the same sum as Chapman's end. Does it also give the same heat?

A guess first: it should. Start and end are the same molecules.

The sum, from measured heats of formation [@demore1997]. The first step gives off 162 kJ/mol and the second one 230 kJ/mol, together 392 kJ/mol. The straight way, one O and one $\ce{O3}$ to two $\ce{O2}$, gives off 392 kJ/mol.

*What this means:* the chlorine adds no energy. The way down was always there. The atom only takes the hill out of it.
:::

How much easier is the way? The table compares the steps at 250 K, about the temperature at 40 km. It is computed from constants that were measured in laboratories [@demore1997]. The step with $\ce{ClO + O}$ is 19,000 times as fast as $\ce{O3 + O}$. So a single ClO among 19,000 ozone molecules ends as much ozone as the straight way does. The hut on the ice did not see a large amount of something. It saw what a trace can do when it is never used up.

| Step | Rate constant at 250 K, in cm³ per molecule and second |
| --- | ---: |
| $\ce{O + O3 -> 2 O2}$ (Chapman's end) | $2.1\times 10^{-15}$ |
| $\ce{NO + O3 -> NO2 + O2}$ | $7.4\times 10^{-15}$ |
| $\ce{Br + O3 -> BrO + O2}$ | $6.9\times 10^{-13}$ |
| $\ce{Cl + O3 -> ClO + O2}$ | $1.0\times 10^{-11}$ |
| $\ce{ClO + O -> Cl + O2}$ | $4.0\times 10^{-11}$ |

::: misconception mis:ozn-used-up (The chlorine is used up)
"It reacts with ozone, so each chlorine atom destroys one ozone molecule." This is how it is in most reactions that you know, and here it would be good news. A few hundred thousand tonnes of a gas could do hardly any harm to three billion tonnes of ozone. But the atom comes back. The United States Environmental Protection Agency says that one chlorine atom can destroy more than 100,000 ozone molecules before it leaves the stratosphere [@epaozonelayer2026].

*A better sentence:* the chlorine takes part in each round and comes out of it as it went in (@sec:ozn-cross-out).
:::

## Where the chlorine sleeps {#sec:ozn-sleep}

If this were all, there would be no ozone left. Something stops the round.

Now and then a chlorine atom meets not ozone but methane. It takes a hydrogen atom from it, as OH does (@sec:atm-clock), and becomes hydrogen chloride. And ClO can meet $\ce{NO2}$ and join with it to chlorine nitrate:

$$ \ce{Cl + CH4 -> HCl + CH3}, $$
$$ \ce{ClO + NO2 + M -> ClONO2 + M}. $$

HCl and $\ce{ClONO2}$ do nothing to ozone. All their electrons are paired. The chlorine *sleeps* in them (@fig:ozn-sleeps). It wakes up when OH takes the hydrogen away again, or when light splits the nitrate. Most of the time most of the chlorine in the stratosphere is asleep, and only a small part is on its rounds. You play this with paper in @sec:ozn-slips.

::: figure fig:ozn-sleeps {fig=e2-04-where-the-chlorine-sleeps width=1}
Two molecules in which chlorine sleeps, hydrogen chloride and chlorine nitrate, and the two forms that destroy ozone. The point beside a formula is an electron without a partner.
:::

In the end the chlorine leaves. The air of the stratosphere sinks slowly back into the lower air, and there the HCl goes into the rain.

And why does the salt of the sea not do the same harm? It has more chlorine than we ever made. But it dissolves in water, and the rain takes it out before it gets up there. The same is true for the chlorine of a swimming pool. A gas must have two properties to be a danger to the ozone. It must carry chlorine or bromine, and it must be too dull for the lower air: no hydrogen for OH, and hardly any solubility in water. Natural gases that do it exist too. In 2020 they brought about 17 percent of the chlorine and about 56 percent of the bromine in the stratosphere [@wmo2022]. Without us there would still be a slow loss, and a balance.

::: check chk:ozn-catalyst
@fig:ozn-check-catalyst shows three rounds, each with two steps.

1. Which of them are catalytic cycles? What is wrong with the other one?
2. Write the sum of each true cycle.
3. A chlorine atom is on its round 1 percent of the time, and it sleeps for the rest. By how much does it slow the loss? Does it change the sum?
:::

::: figure fig:ozn-check-catalyst {fig=e2-04-check-catalyst width=1}
For @chk:ozn-catalyst. Three pairs of steps, drawn as rounds. An arrow into the ring is what comes in, an arrow out of it is what goes out.
:::
