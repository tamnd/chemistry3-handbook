---
title: The common ion
---

Now the other message: a reaction that slows itself down. Here is the first half of the answer to the question in Predict.

## The cation at a fork {#sec:hid-fork}

In an SN1 reaction the bond to the leaving group opens first, and a cation is there for a moment (@def:sub-sn1). In the books it then meets the solvent. But look into the flask. The solvent is not the only partner. The chloride that has left is still there, and so are all the chlorides of earlier molecules. A cation does not know where a chloride came from.

::: figure fig:hid-common-ion-in-the-flask {fig=o3-05-common-ion-in-the-flask width=1}
A cation between the solvent and the chlorides. One way leads on to the product, and the other one leads back to the start.
:::

So the cation in @fig:hid-common-ion-in-the-flask stands at a fork:
$$ \ce{RCl <=>[k_1][k_{-1}] R+ + Cl-}, \qquad \ce{R+} \overset{k_2}{\longrightarrow} \text{product}. $$ {#eq:hid-fork}

The product comes from the solvent. There is so much of it that $k_2$ already contains its amount, so $k_2$ is a number per second. The way back needs a chloride, and its flow is $k_{-1}[\ce{R+}][\ce{Cl-}]$. *The more chloride, the more cations go home.*

::: definition def:hid-common-ion (Common ion) {lean="none: a definition, with nothing to prove"}
A *common ion* is an ion from outside that is the same as the leaving group. If it makes the reaction slower, because it takes the free cation back, we call this the *brake by the common ion*. In papers it is called **common ion rate depression**.
:::

## How strong is the brake? {#sec:hid-the-brake}

::: derivation der:hid-brake (The law of the brake) {lean="none: the steady state of one hidden substance, all steps on the page"}
*One.* The cation is a hidden substance: it is made slowly and leaves fast. So we may use the steady state (@def:nev-steady-state). What is made equals what leaves:
$$ k_1[\ce{RCl}] = k_{-1}[\ce{R+}][\ce{Cl-}] + k_2[\ce{R+}]. $$

*Two.* Solve it for the hidden one: $[\ce{R+}] = k_1[\ce{RCl}]/(k_2 + k_{-1}[\ce{Cl-}])$.

*Three.* The product comes at the rate $k_2[\ce{R+}]$. Divide this by $[\ce{RCl}]$, and then divide above and below by $k_2$:
$$ k_\mathrm{obs} = \frac{k_1}{1 + k_{-1}[\ce{Cl-}]/k_2}. $$

*Four.* Test the ends. Without chloride we have $k_1$: each cation goes on, and the opening is all that counts. With much chloride the law tends to $k_1k_2/(k_{-1}[\ce{Cl-}])$: order minus one in chloride. That is the fast balance before the step.
:::

::: theorem thm:hid-brake (The brake by the common ion) {lean="none: derived on this page from the steady state"}
A compound RX opens to a free cation with $k_1$. The cation goes back with $k_{-1}[\mathrm{X}^-]$ and on with $k_2$. Then
$$ k_\mathrm{obs} = \frac{k_1}{1 + k_{-1}[\mathrm{X}^-]/k_2}. $$ {#eq:hid-brake}
The speed is half of $k_1$ when $[\mathrm{X}^-] = k_2/k_{-1}$.
:::

The brake does not ask how fast RX opens. Only the fork counts: how eager is the cation for chloride, and how eager for the solvent? These two numbers can be had without any SN1 reaction. H. Mayr and his group measured how fast many cations meet many partners. From three numbers one gets the constant for a pair [@mayrdatabase2026]. Chapter 10 tells how. Here we only take the result, with its warning: such a computed constant can be wrong by a factor of two, and in some cases by ten and more.

::: example ex:hid-chloride (How much salt halves the speed?)
Take a cation with two *p*-methoxyphenyl groups, $\ce{(CH3OC6H4)2CH+}$, in 80 % ethanol at 20 °C. The computed constants are $\qty{4.8e5}{s^{-1}}$ with the solvent and $\qty{6.3e7}{L/(mol s)}$ with chloride. Which chloride concentration halves the speed? What is left at 0.050 mol/L?

*Solution.* Half speed needs $k_2/k_{-1} = 4.8\times 10^5/(6.3\times 10^7) = 0.0076$ mol/L. At 0.050 mol/L the ratio $k_{-1}[\ce{Cl-}]/k_2$ is $0.050/0.0076 = 6.6$. So $1/(1 + 6.6) = 13$ % of the speed is left.

*Look back.* 0.0076 mol/L is less than half a gram of table salt in a litre. In water we find that a thin soup. For this cation it is a wall. The two constants come from a rule and not from this reaction, so read the answer as "about 0.01 mol/L, perhaps 0.004 or 0.015".
:::

The chloride that belongs to this cation is a substance for a trained laboratory. We did not find an entry on its hazards. Its smaller relative with one such ring, 4-methoxybenzyl chloride, burns the skin and damages the eyes badly [@pubchemmethoxybenzylchloride2026]. Nothing in this chapter asks for it: we work on paper.

::: figure fig:hid-brake-by-chloride {fig=o3-05-brake-by-chloride width=1 interactive=brake-slider}
How much of the speed is left when chloride is there from the beginning. Computed for 80 % ethanol at 20 °C from the numbers of the reactivity database [@mayrdatabase2026].
:::

## The product as a brake {#sec:hid-own-brake}

You need no salt to see it. The reaction makes chloride by itself. At the beginning there is none, and the reaction runs free. At the end all the chloride of the starting compound swims in the flask, and the brake is on.

::: figure fig:hid-product-as-a-brake {fig=o3-05-product-as-a-brake width=1}
What is left of 0.020 mol/L of the chloride of @ex:hid-chloride, against $k_1t$. The dashed line is a plain first-order run. Computed.
:::

A plain first-order run needs $k_1t = 0.69$ for the first half. With the brake it is 1.20. For 90 % the numbers are 2.3 and 6.0. On a logarithmic scale the points do not lie on a line: they bend upwards. Many a chemist has seen this bend and blamed the thermometer.

How can you tell a brake from a bad run? Look at the *first* slope. It is $k_1$, whether the brake exists or not. Then do a second run with chloride in the flask from the beginning. If a brake is there, this run has a smaller first slope. A bad thermometer would not care about the salt.

## The control: another salt {#sec:hid-control}

Now be your own enemy. You added table salt, and the reaction got slower. Was it the *chloride*? You also added sodium ions, and you made the liquid saltier. Ions in the liquid help a bond to open into ions, or hinder it, without taking part. So a second run is needed, with a salt whose anion is no partner for the cation. We call it salt Z.

::: figure fig:hid-another-salt {fig=o3-05-another-salt-no-brake width=1}
Model. The first slopes with two salts. Salt Z, whose anion does not catch a cation, makes the reaction a little faster. Chloride makes it slower.
:::

In @fig:hid-another-salt salt Z raises the rate by a few percent, and that is a usual thing: a saltier liquid holds ions better. The fair comparison is therefore not "chloride against nothing". It is chloride against the same amount of Z. Better still, keep the *sum* of the salts equal in all runs, and exchange only one for the other. Then the liquid stays equally salty, and only the partner changes.

## When nothing slows {#sec:hid-no-brake}

Here is the second half of the answer. You add chloride, you do the control, and nothing happens. Is there no cation?

::: figure fig:hid-when-nothing-slows {fig=o3-05-when-nothing-slows width=1}
Two readings of one result. On the left no free cation exists. On the right one exists, but the solvent takes it before a chloride comes by.
:::

Compute it, for four cations that differ in how well their groups help them. All numbers are for 80 % ethanol at 20 °C and come from the same rule.

| Cation of two rings | With the solvent, per second | Chloride for half speed, mol/L | Speed left at 0.050 mol/L |
| --- | --- | --- | --- |
| two dihydrobenzofuran rings | $3.3\times 10^4$ | 0.0035 | 6 % |
| with two *p*-methoxy groups | $4.8\times 10^5$ | 0.0076 | 13 % |
| with two *p*-methyl groups | $5.8\times 10^8$ | 0.061 | 55 % |
| diphenylmethyl, no group | $2.1\times 10^{10}$ | 2.1 | 98 % |

The last row is the warning. The cation is there, and it is free, and the salt slows the reaction by 2 %. You would never see that. Why? This cation is so eager that it takes the first solvent molecule at its side. A chloride must first come through the liquid, and no pair of partners meets faster than about $10^{10}$ L/(mol s). So the solvent wins, because it is already there. (For this row we have put that limit in place of the computed constant, which would be larger.)

The pattern is worth keeping: *the calmer the cation, the stronger the brake.* A calm cation has time to look around. So a brake is good evidence for a free cation. No brake is evidence for one of two things, and the experiment does not say for which.

There is a third reading, and it needs a chapter of its own. The chloride that has just left may still sit beside the cation. It can go back before the two part, and no chloride from outside has a hand in that. This is a pair of ions, and Chapter 11 is about it.

What about *tert*-butyl chloride, the example of so many books? It is a liquid that catches fire easily and irritates [@pubchemtertbutylchloride2026]. Its cation has only three methyl groups to help it and no ring. Without computing anything you can now say what to expect from added chloride: hardly any brake.

::: check chk:the-common-ion
1. For a cation $k_{-1}/k_2$ is 25 L/mol. Which chloride concentration halves the speed? Which one leaves a tenth?
2. In @fig:hid-check-brake three compounds get more and more chloride. Which one certainly forms a free cation? What do you say about the other two?
3. Someone adds sodium *bromide* to the reaction of a chloride. Is bromide a common ion here? Can the rate of loss of the chloride change?
4. A run of a chloride fades more slowly at its end than first order allows. Name one further experiment, and say what it would show if there is a brake.
:::

::: figure fig:hid-check-brake {fig=o3-05-check-brake-or-not width=1}
For check question 2. First slopes of three compounds against added chloride, with the total amount of salt kept equal. Model.
:::
