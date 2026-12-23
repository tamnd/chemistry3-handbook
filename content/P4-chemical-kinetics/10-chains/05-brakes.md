---
title: Brakes
---

A trace of the right substance can hold a chain still. A trace of the wrong one does nothing at all. What makes the difference?

Look back at the list of 1907. The best brake there was not the product. It was iodine. Bodenstein and Lind added a little, and the reaction needed four to twelve times as long (@fig:whl-list). They could only write it down. With the wheel you can guess the reason. *Something must happen to the carriers.* But to which one? Bodenstein and Müller first thought that iodine catches the hydrogen atoms. In 1926 Müller found another reason. Iodine and bromine make iodine bromide, $\ce{I2 + Br2 <=> 2IBr}$, and so there are fewer bromine atoms [@hinshelwood1929, page 88].

There are two ways to hold a wheel. You can turn it back, like the hydrogen bromide. Or you can take the carrier away, and then the whole chain is gone. @fig:whl-takes shows the second way.

## Take the carrier {#sec:whl-take}

::: figure fig:whl-takes {fig=p4-10-brake-takes-the-carrier width=1}
An antioxidant in oil. The carrier takes a hydrogen atom from it and becomes a molecule, and that is no carrier any more. The antioxidant is now a radical, but a lazy one: it does not go on with the chain.
:::

::: definition def:whl-inhibitor (Inhibitor) {lean="none: a definition, with nothing to prove"}
An **inhibitor** is a substance that slows a reaction down already in a small amount. In a chain it does this by reacting with a carrier, and what comes out does not carry the chain on. It is used up by this work.
:::

(People also use this word for enzymes, where a molecule blocks the place of work. P2 has a section on that. Here it is about chains.)

Why is a trace enough? Because it fights with the carriers and not with the substance. In the gas of 1907 there was one carrier for 860,000 molecules of bromine. And one carrier that is lost is not one molecule of product that is lost. *It is two hundred turns that never happen.* The longer the chain, the stronger the brake.

O1 has oil that goes bad in air (@sec:rad-oil), and vitamin E as its brake (@def:rad-antioxidant). In 1924 Christiansen said that a trace can work in this way in general, and three years later Bäckström tested it [@semenov1956, page 494]. He took reactions that run in the dark and also with light. With light he could count the turns for each portion, and there were ten thousand and more. So these were chains. If a brake breaks chains, the same brakes must hold the reaction in the dark too, and in the same measure. They did [@hinshelwood1929, pages 170 and 171].

## Then it waits {#sec:whl-waits}

Something odd happens to a chain with an inhibitor. It does not run slowly to the end. For a while there is nearly nothing, and then it runs at the old speed, as if nobody had touched it (@fig:whl-trace).

::: figure fig:whl-trace {fig=p4-10-trace-stops-it width=1}
Product against time for an invented chain, without a brake and with a trace of it. The wait is 30 minutes. After it the line is as steep as the other one. Computed with the numbers of @ex:whl-wait.
:::

The time before the bend in @fig:whl-trace is called the *induction time*. During this time the starts go on as always. Each new carrier meets an inhibitor and is caught, and one inhibitor is gone. When the last one is used up, the next carrier is free.

So the wait has nothing to do with the speed of the chain. It counts the *starts*:
$$ t_\mathrm{wait} = \frac{[\mathrm{In}]_0}{2r_\mathrm{i}}, $$ {#eq:whl-wait}
if a start gives two carriers and each inhibitor takes one of them. @fig:whl-waiting draws this line.

::: example ex:whl-wait (Thirty minutes from almost nothing)
An invented chain in a solution has $r_\mathrm{i}$ = $\qty{1.0e-9}{mol/(L.s)}$. Free, it runs at $\qty{2.0e-7}{mol/(L.s)}$, so its chain length is 200. You put in $\qty{3.6e-6}{mol/L}$ of an inhibitor.

*How long does it wait?* $3.6 \times 10^{-6}/(2 \times 1.0 \times 10^{-9})$ = 1800 s, or 30 minutes.

*How large is this trace?* If there is 1 mol/L of the substance that reacts, it is one molecule in 280,000.

*How slow is the wait?* We chose the same constant for "carrier meets inhibitor" as for "carrier meets carrier", $\qty{1.0e7}{L/(mol.s)}$. At the start there are only 0.6 percent of the free number of carriers, and the reaction runs at 0.6 percent of its speed. When the inhibitor gets less, this goes up slowly, and then within a few minutes it goes up to the full speed.
:::

::: figure fig:whl-waiting {fig=p4-10-waiting-time-counts width=0.8}
The waiting time against the amount of the brake. A straight line through zero. Its slope is one over the rate at which carriers are born. Computed with @eq:whl-wait.
:::

Turn this around, and the brake becomes an instrument. You cannot see a start. But you can count how fast an inhibitor is used up, and that *is* the number of carriers that were born. A wait of half an hour with a known trace measures the hidden rate $r_\mathrm{i}$, and with @eq:whl-chain-length you have the chain length. Nobody had to see a single radical.

This also explains the bottle of oil in the cupboard. It is good for months, and then within a short time it is bad. The oil did not change its mind. Its brake was empty. From outside you see nothing of this, so a bottle that smells fine today can be near the end of its wait.

## Is it a catalyst with a minus sign? {#sec:whl-not-minus}

People like to say that an inhibitor is a "negative catalyst". The paper of 1907 has a word like this too, *negative autocatalysis*, for the product that slows its own reaction. But compare the two in @fig:whl-wrong.

::: figure fig:whl-wrong {fig=p4-10-wrong-brake width=1}
Left, a catalyst: it goes in, helps, and comes out again. Right, an inhibitor: it goes in, catches one carrier and is spent. In the end it is empty.
:::

A catalyst comes back after each round, so a little of it can work without end. An inhibitor of a chain is spent. It gives you *time*, and the amount says how much. (The hydrogen bromide of 1907 is a third kind. It is no trap, because it gives a bromine atom back. It slows and never stops.)

::: check chk:brakes
1. You double the inhibitor in @ex:whl-wait and also double the starts. How long is the wait?
2. Why does an inhibitor that is good for a long chain do so little for a reaction without a chain?
3. After the wait, the line in @fig:whl-trace is as steep as the free one. What would you see if the spent inhibitor were still a brake?
4. @fig:whl-check-brake has three runs of the same chain, each with another substance. Which substance is a trap, which one turns the wheel back, and which one does nothing?
:::

::: figure fig:whl-check-brake {fig=p4-10-check-brake width=1}
For check question 4. The free run is the dashed line in each picture. Invented.
:::
