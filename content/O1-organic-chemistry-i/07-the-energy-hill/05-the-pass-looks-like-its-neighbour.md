---
title: The pass looks like its neighbour
---

Nobody has a photograph of a pass. We cannot bottle it, and it is over in 0.16 ps. Yet its height decides everything that a chemist waits for. Is there a way to guess what it looks like?

George Hammond asked this in 1955, and his answer is so simple that it sounds like cheating [@hammond1955]. Look at the nearest valley.

## Near in height, near in shape {#sec:hil-near-in-height}

Think of the walker once more. When a pass is only a little higher than the valley beside it, the way between them is short. There was no room for much to change. So the molecule on the pass must look almost like the molecule in this valley.

::: model mod:hil-hammond (Hammond's rule)
In one step, the pass resembles the valley that is nearer to it in energy. This is the **Hammond postulate**. In a step that goes far down, the pass lies early and looks like the start. In a step that goes far up, it lies late and looks like the end.
:::

@fig:hil-early-and-late has one step twice, with two partners.

::: figure fig:hil-early-and-late {fig=o1-07-early-and-late width=1 interactive=hammond-slider}
A pass in the middle and a late one. A chlorine atom or a bromine atom takes a hydrogen atom from methane. The ends lie 7 and 73 kJ/mol above the start (from the bond energies). The hills are drawn from the model below with $E_0 = \qty{30}{kJ/mol}$, a chosen number.
:::

The chlorine atom makes the strong H−Cl bond, 432 kJ/mol, nearly as strong as the C−H bond of methane with 439. The step is almost level. The bromine atom makes a weaker bond, 366, and has to climb 73 kJ/mol. Its pass lies near the end: the C−H bond is nearly broken there, and the carbon atom is almost a free radical. In the moving picture you lower and raise the end yourself and watch how far the bond has opened at the top.

What is it good for? In Chapter 12 the two atoms choose between hydrogen atoms at different places. If the pass is almost a radical, then all that makes a radical better makes the pass lower too. If the pass is still far from the radical, the choice makes little difference to it. So before you see any product you can say which of the two is the picky one: bromine.

## A sum with two curves {#sec:hil-two-curves}

"Resembles" is a soft word. Can we put a number on it? The simplest model of a step has two curves. One is the energy of the start when the bond is stretched, the other that of the end when its bond is stretched. Where they cross is the pass.

::: derivation der:hil-early-or-late (Where the pass lies)
Let the progress $x$ go from 0 at the start to 1 at the end. We draw both curves as equal parabolas and write their steepness as $4E_0$, for a reason that comes at once. The end lies $\Delta$ above the start:
$$ \text{start: } 4E_0x^2, \qquad \text{end: } 4E_0(1-x)^2 + \Delta. $$
They cross where the two are equal. The terms with $x^2$ cancel, and $0 = 4E_0(1-2x) + \Delta$ gives
$$ x^\ddagger = \frac12 + \frac{\Delta}{8E_0}. $$ {#eq:hil-place-of-the-pass}
The height at this place is
$$ E = 4E_0\left(x^\ddagger\right)^2 = E_0\left(1 + \frac{\Delta}{4E_0}\right)^2. $$ {#eq:hil-height-of-the-pass}
For $\Delta = 0$ the pass lies in the middle and has the height $E_0$. That is why we chose this letter.
:::

::: lean der:hil-early-or-late
**A computer checked this.** Lean checked @eq:hil-place-of-the-pass and @eq:hil-height-of-the-pass, and that the two curves cross at one place only. It also checked that the pass lies late exactly when the way goes uphill, and before the end exactly when $\Delta$ is smaller than $4E_0$. Two equal parabolas are the model. No proof can say how well a real molecule follows it.
:::

Rudolph Marcus used this sum for electrons that jump and later for protons and atoms that change partners [@marcus1968]. It is a model of two parabolas, and real molecules are not made of parabolas. But it says three things that hold more widely.

*First*, it contains the rule of Hammond: downhill, $\Delta < 0$, gives $x^\ddagger$ below 1/2, an early pass. Uphill gives a late one. *Second*, it holds only while $x^\ddagger$ lies between 0 and 1, for $\Delta$ between $-4E_0$ and $+4E_0$. *Third*, ask how much the hill changes when the end moves by one unit. The slope of @eq:hil-height-of-the-pass is
$$ \frac{\mathrm{d}E}{\mathrm{d}\Delta} = \frac12\left(1 + \frac{\Delta}{4E_0}\right) = x^\ddagger. $$

Look at what this says. *The place of the pass is also the share of the valley that the hill feels.* A pass at $x^\ddagger = 0.9$ gets nine tenths of each advantage of the end. A pass at 0.1 gets one tenth.

::: example ex:hil-move-the-end (Move the end by 20 kJ/mol)
A family of reactions has $E_0 = \qty{80}{kJ/mol}$. One member is level, $\Delta = 0$. For another one the end is 20 kJ/mol lower. How much faster is it?

The rule of the slope says: half of the 20, so about 10 kJ/mol less. @eq:hil-height-of-the-pass gives $80(1 - 20/320)^2 = \qty{70.3}{kJ/mol}$, a gain of 9.7. At 25 °C this is a factor of $e^{9.7/2.479} = 50$. The far end does have an effect on the rate after all. It has it *because the two passes are built alike*, and not because the end pulls.
:::

## From cations to rates {#sec:hil-from-cations-to-rates}

Now the bromides from the top of the last section. The first step, in which bromide leaves, goes far up. So its pass is late, it lies close to the cation, and it looks like the cation. What makes the cation cheaper should make the pass lower. @fig:hil-guess-from-the-intermediate has this thought in three steps.

::: figure fig:hil-guess-from-the-intermediate {fig=o1-07-guess-from-the-intermediate width=1}
From the order of the cations to the order of the rates in three thoughts. Each arrow is a thought that could be wrong.
:::

::: example ex:hil-test-the-guess (Test the guess with real rates)
In water with 80 percent ethanol at 55 °C, 2-bromo-2-methylpropane reacts with $k = \qty{1.01e-2}{1/s}$ and 2-bromopropane with $k = \qty{2.37e-6}{1/s}$ [@bateman1940]. The guess says that the tertiary one is faster. It is, 4260 times.

How much is this in height? At 55 °C, $RT = \qty{2.728}{kJ/mol}$, and
$$ \Delta = \qty{2.728}{kJ/mol} \times \ln 4260 = \qty{23}{kJ/mol}. $$
The two cations differ by 74 kJ/mol in the gas (@ex:hil-cation-cost). Less than a third of it arrives in the hills.
:::

The order is right, and the size is not. Three reasons are easy to see. In the pass the charge is not fully there yet. The solvent helps the smaller cation more. And 2-bromopropane has a second way, with the help of a water molecule from behind, so a part of its rate does not come from the cation at all (Chapter 8). A guess from the valley gives you an *order inside a family*. It does not give you a rate.

## Where the guess is weak {#sec:hil-where-weak}

A rule that never fails is either a law or not looked at closely. @fig:hil-where-the-guess-is-weak has two cases in which the order of the valleys and the order of the hills part.

::: figure fig:hil-where-the-guess-is-weak {fig=o1-07-where-the-guess-is-weak width=1}
Two families where the valleys do not foretell the hills. The numbers 1 to 3 at the right go from the weakest to the strongest acid. Data: [@dostrovsky1946] and [@kresge1974].
:::

*A crowd that is only on the pass.* Bromoethane and 1-bromo-2,2-dimethylpropane both have a primary carbon atom, and with ethoxide both give an ether. The rates differ 236,000 times (@ex:hil-neopentyl-gap). The three methyl groups of the second one are in the way only while the partner squeezes in. Neither valley is crowded in this way, so no valley warns you.

*The acid that is stronger and slower.* Nitromethane, nitroethane and 2-nitropropane give a proton to hydroxide. In this order they are stronger acids, so the end lies lower and lower. By the rule each should be faster than the one before. It is the other way round, and the case is so odd that it has a name, the nitroalkane anomaly [@kresge1974]. One explanation is that the charge comes to the nitro group later than the bond to the proton breaks. The pass gets the cost of the new charge, and not yet the help. It is then not a mixture of the two valleys at all.

What do the two have in common? On the pass there is something that is in *neither* valley. Hammond's rule cannot know of it. So use the rule like this:

1. Compare only within a family: the same kind of step, the same partner, the same solvent.
2. Ask what is on the pass and in no valley: a crowd, a ring that must close, a charge that is not yet shared.
3. When a measured rate and the guess disagree, the rate is right.

Try it once more on @fig:hil-check-early-or-late.

::: figure fig:hil-check-early-or-late {fig=o1-07-check-early-or-late width=1}
Three steps in which one bond breaks. In which one is the bond almost whole on the pass, and in which one almost gone?
:::

::: check chk:the-pass-looks-like-its-neighbour
1. Order the three profiles of @fig:hil-check-early-or-late by how far the bond has opened on the pass.
2. A step goes 60 kJ/mol uphill, and $E_0$ is 60 kJ/mol. Where does the pass lie, and how high is it?
3. A friend says: "The product is 10 kJ/mol better, so the reaction is $e^{10/RT}$ times faster." In a family with the pass in the middle, what is the better guess?
4. Which of the three questions at the end of the section would have warned you of the bromide with three methyl groups?
:::

We came with a drawing and leave with five questions for it. Before you use them, look at five sentences that sound right and are not.
