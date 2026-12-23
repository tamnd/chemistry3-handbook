---
title: Think Backwards
---

You want to cross a town that you do not know. If you start at your own door and try each street, you will walk all day. So you look at the map and put your finger on the place where you want to *arrive*. Which streets lead into it? There are two or three. You go back along one of them, and again, until the finger is at your door.

Molecules are the same. From but-1-ene you can go to dozens of places. But if somebody shows you a target, only a few arrows end there. So you begin at the end.

## The arrow that points back {#sec:map-back}

::: definition def:map-retrosynthetic-step (Reading a step backwards) {lean="none: a word for a way of reading"}
A **retrosynthetic step** is a step that you read from the product to a possible starting material. It is written with the open arrow ⇒, which you read as "could be made from".
:::

The open arrow is no reaction. Nothing flows along it, and no flask knows it. It is a question on paper: "Which molecule, one reaction earlier, could give me this one?" In @fig:map-arrow-back you see it beside the other three arrows of this volume.

::: figure fig:map-arrow-back {fig=o1-14-arrow-backwards width=1}
Four arrows and what each one says. The first two stand for something that happens in a flask, and the last two are for paper.
:::

Behind each open arrow there must stand a real reaction, forwards. If you cannot name it, or cannot draw its curved arrows, the step is a wish. So write the forward step under each backward one. This is the whole craft of this section. The art of choosing among a hundred good plans has a volume of its own, O4.

## Where to cut {#sec:map-cut}

Look at a target and ask: *beside which atom would one of my reactions make a bond?* In this volume the answer is nearly always "beside the group". An ether was made at one of its two C-O bonds. A nitrile was made between the chain and the carbon atom of the C≡N group. An alkyne chain grew beside the triple bond. The long quiet part of a chain, where only C-C and C-H bonds are, gives you no place to cut. @fig:map-cut-here shows four targets with their cuts.

::: figure fig:map-cut-here {fig=o1-14-cut-here width=1}
Four targets, with a broken line across each bond that a reaction of this volume can make. The bonds without such a line give no place to cut.
:::

After the cut you have two pieces, and each bond had a pair. So give the pair to one piece. This piece becomes the partner with the rich pair, and the other becomes the partner with the poor place. For an ether, oxygen takes the pair and becomes the alkoxide. The carbon atom gets a leaving group, and bromine is a good choice.

An ether has two C-O bonds, so it has two plans. Are they equal? Take 2-methoxy-2-methylpropane in @fig:map-two-plans. Cut on one side, and you need a methoxide ion and 2-bromo-2-methylpropane. Cut on the other side, and you need the *tert*-butoxide ion and bromomethane.

::: figure fig:map-two-plans {fig=o1-14-plan-of-two-steps width=1}
One target and two cuts. One plan gives the ether, and the other gives an alkene.
:::

Send both plans through the five gates, forwards. The first plan stops at gate 4. The carbon atom with bromine has three neighbours, and a base meets a hydrogen atom long before it meets this carbon atom. You get 2-methylpropene and no ether. In the second plan the carbon atom with bromine has no carbon neighbour at all. So the way from behind is open. And a double bond needs two carbon atoms, so no alkene can come, however strong the base is. You choose the second cut.

Do you see what happened? Backwards you find *all* plans, and forwards you throw the bad ones out. You need both directions, and you need them in this order.

## Three steps {#sec:map-three}

::: example ex:map-three-steps
**From but-1-ene to pentanenitrile.** *Four carbon atoms are in the start, and five are in the target. Find a way on paper.*

*Solution.* Begin at the target, $\ce{CH3CH2CH2CH2C#N}$. A fifth carbon atom has come in, and it sits in the C≡N group. So cut beside the group. The pair goes to the cyanide ion, and the chain gets a bromine atom: 1-bromobutane.

Now 1-bromobutane is the target. What gives a bromide at the *end* of a chain? The addition of hydrogen bromide to but-1-ene puts bromine on the second carbon atom, so this is no direct way. But an alcohol gives a bromide, and the alcohol at the end is butan-1-ol.

Now butan-1-ol is the target. Water and acid would put the O-H group on the second carbon atom. Borane and then a peroxide put it on the first. So the start is but-1-ene.

Read forwards: but-1-ene, borane and then peroxide, to butan-1-ol; a proton and bromide, to 1-bromobutane; cyanide, to pentanenitrile. @fig:map-three-plan has the plan with its open arrows.

*Two plans that fail.* But-1-ene with hydrogen bromide gives 2-bromobutane, and cyanide then gives 2-methylbutanenitrile. The number of carbon atoms is right, but the skeleton is wrong. And butan-1-ol with cyanide gives nothing, for a hydroxide ion is a bad leaving group and would have to go.

*A shorter one.* With a radical at the start, hydrogen bromide adds the other way round (Chapter 12). Then but-1-ene gives 1-bromobutane at once, and two steps are enough. Three steps are a good plan, and two are a better one.

*Check.* Count the carbon atoms at each station: 4, 4, 4, 5. The new one comes in the last step, where the cyanide ion is.
:::

::: figure fig:map-three-plan {fig=o1-14-plan-of-three-steps width=1}
The plan for pentanenitrile, read backwards with open arrows. The forward step stands above each arrow.
:::

This is a plan on paper and no recipe. A person who does it in a laboratory needs much more than the arrows. Cyanide is a poison, borane and hydrogen bromide are dangerous as well, and all three are work for trained people with a hood and a written procedure.

## Groups that disturb {#sec:map-disturb}

A plan can be right step by step and still fail. The fault is often in a part of the molecule that you were not looking at. @fig:map-disturb has such a case.

::: figure fig:map-disturb {fig=o1-14-groups-that-disturb width=1}
In the plan the pair goes to carbon. But the proton at the other end of the same molecule is nearer to every pair.
:::

Here somebody hopes to lengthen a chain. The ion of propyne is to push the bromide out of 3-bromopropan-1-ol. The carbon atom with bromine is open, bromide leaves well, and all gates look good. But the molecule has an O-H group too. The acid of the ion is an alkyne with a $\mathrm{p}K_\mathrm{a}$ of 25, and the alcohol has about 16. So the ion takes the proton of the O-H group, at nearly every meeting. The rich pair is gone before it sees the carbon atom.

So here is the last question for any plan. *Which other places in my molecule can my partner reach as well, or better?* A strong base finds each O-H group. An acid finds each double bond. An oxidant finds each alcohol. Chemists have ways round this. One can cover a group for a time and uncover it later. O4 tells you how. In this volume a plan with such a fault gets a cross.

## What is left at the end {#sec:map-left}

No step gives everything. A part goes another way, and a part sticks to the glass. If a step gives 80 % of what the equation promises, then only 80 % goes into the next one.

::: example ex:map-share-of-a-plan
**The price of a long way.** *Each step of a plan gives 80 %. What is left after three steps, and after ten?*

*Solution.* After one step 0.80 is left. After two it is $0.80 \times 0.80 = 0.64$. After three it is $0.80^3 = 0.51$, so half is gone. After ten it is $0.80^{10} = 0.11$. Of ten parts of the start you have one at the end.

*Check.* @fig:map-share-steps shows the same fall. How good must each step be if half should be left after ten steps? $0.5^{1/10} = 0.933$, so 93 % each time. That is hard work.
:::

::: figure fig:map-share-steps {fig=o1-14-share-after-n-steps width=1}
What is left after one to ten steps, for steps that give 95, 80 and 60 %.
:::

This is why the shorter plan is nearly always the better one. It is also why people who make plans build the two halves of a molecule side by side and join them late. A plan with ten steps in a row pays ten times. With two halves of five steps each and a step that joins them, you do eleven steps. But no molecule goes through more than six of them.

::: check chk:map-plan
1. In @fig:map-check-plan you see two plans for one ether. Which one do you take, and at which gate does the other one stop?
2. Cut (*Z*)-hex-3-ene twice, and come back to ethyne and bromoethane. Write the forward steps.
3. Somebody plans 1-bromobutane from but-1-ene and hydrogen bromide without a radical. What will be in the flask?
4. Three steps give 90, 90 and 30 %. What is left? Which step would you work on?
5. Is this sentence true: "⇒ means that the reaction can go back"?
:::

::: figure fig:map-check-plan {fig=o1-14-check-which-plan width=1}
Two plans for one ether, for the check questions.
:::
