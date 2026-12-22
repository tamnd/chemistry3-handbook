---
title: Uphill
---

Think of the cell of zinc and copper from Chapter 11. It gives 1.10 V, and the electrons run from the zinc to the copper. Now a teacher takes the lamp out of the wire and puts another source in its place, the wrong way round. (Never do this with batteries at home. They can leak or burst.) The minus side of this battery looks at the zinc. The battery pushes electrons toward the zinc, and the cell pushes them away from it. Who wins?

The one with the higher voltage. If the battery has 0.8 V, the electrons still go to the copper, only slower. At 1.10 V nothing moves. Above 1.10 V everything in @fig:cor-cell-and-reverse turns round.

::: figure fig:cor-cell-and-reverse {fig=p2-12-cell-and-reverse width=1 interactive=push-back}
Left, the cell runs by itself. Right, a battery with more than 1.10 V pushes the electrons back, and each arrow is turned round. On the site you choose the voltage of the source. The current there comes from a simple model with a resistance of 10 ohm.
:::

Look at the right side of the figure. Zinc ions come out of the water and sit down on the zinc. Copper atoms leave the strip. The reaction $\ce{Cu(s) + Zn^2+(aq) -> Cu^2+(aq) + Zn(s)}$ is one that never runs by itself, and it runs. We answered the question of the last section: the ions do come back if you push.

::: definition def:cor-electrolysis (Electrolysis) {lean="none: a definition, with nothing to prove"}
**Electrolysis** is a redox reaction that does not run by itself and is driven by an electric current from outside.
:::

You do this each time you charge a phone. What about the names of the two metals? They follow the electrons, as we said in @sec:ele-names-and-signs. The [anode]{.idx} is where electrons are given. That was the zinc, and now it is the copper. The [cathode]{.idx} is where they are taken, and now it is the zinc. The sign does not tell you which is which:

| | The cell runs by itself | A source pushes |
|:--|:--|:--|
| Anode: electrons are given | the minus pole | joined to the plus side of the source |
| Cathode: electrons are taken | the plus pole | joined to the minus side of the source |

So do not learn "anode is plus". Ask where the electrons are given away.

## What it costs {#sec:cor-least}

A stone falls by itself, and it goes up if you lift it. The least work is the height times the weight. Here the height is a voltage.

::: derivation der:cor-least-energy (The least work of an electrolysis) {lean="none: an energy balance, with physics as the premise"}
A reaction with $\Delta G > 0$ moves $z$ moles of electrons for each mole of reaction. We let a source with the voltage $V$ drive it.

*Step 1. What the reaction needs.* Let the reaction run backward. That is a cell, and by @eq:ele-gibbs it gives at most the work $zFE = \Delta G$. If the forward way cost less than this, you could go forward and back and win work from nothing each time. So the least work is
$$ W_\mathrm{least} = zFE = \Delta G. $$

*Step 2. What the source gives.* The charge $zF$ goes through the voltage $V$, so the source does the work $W = zFV$.

*Step 3. Compare.* The source must give at least what the reaction needs, so $V \ge E$. What it gives above the least is
$$ W - W_\mathrm{least} = zF\,(V - E). $$ {#eq:cor-extra}
Nobody gets this part back. It ends as heat.
:::

::: example ex:cor-water (What does water cost?)
How much work do you need to split two moles of water, 36 g, into hydrogen and oxygen?

The equation is $\ce{2H2O(l) -> 2H2(g) + O2(g)}$ and it moves four electrons. The Gibbs energy is \qty{+474}{kJ} for these two moles. That is the reaction from "Are you ready?", which cannot run by itself. The least voltage is
$$ E = \frac{\Delta G}{zF} = \frac{\qty{474000}{J/mol}}{4 \times \const[5]{F}} = \qty{1.23}{V}. $$
You know this number. It is the distance between the rung of oxygen and the rung of hydrogen.
:::

Nobody splits water with 1.23 V, because at that voltage it takes for ever. Electrons must cross at two surfaces, bubbles must form, and the ions must move through the water. Each of these takes some voltage of its own. @fig:cor-uphill-ladder shows the bill at 1.5 V and at 1.8 V. The least part is the same each time. The rest is the price of getting it done today.

::: figure fig:cor-uphill-ladder {fig=p2-12-uphill-ladder width=0.8}
The work of the source for two moles of water, in kJ. The lower part is stored in the gases. The part above the line is work that nobody gets back.
:::

There is a small surprise in the heat. Splitting two moles of water takes 572 kJ of energy in all [@wagman1968], and only 474 kJ of it must be work. The other 98 kJ may come as heat from the room. So a cell at 1.23 V would *cool* the room. At 1.8 V the source gives 695 kJ, which is more than all of the 572 kJ, and the cell warms the room with 123 kJ. The change comes at 1.48 V.

## Two tubes of gas {#sec:cor-water-split}

@fig:cor-water-split shows the experiment as a teacher does it. Two strips of platinum stand in water with some sodium sulfate, and over each of them hangs a tube full of the same water.

::: figure fig:cor-water-split {fig=p2-12-water-split width=0.85}
Water between two strips of platinum. The gas over the cathode has twice the volume of the gas over the anode.
:::

This is an experiment for a teacher or with one, and with a source of low voltage. Hydrogen burns, and together with oxygen it explodes. The tubes must be small, no flame may be near, and the two gases must never run into one tube. Table salt must not take the place of the sodium sulfate. With salt the anode can give chlorine, which is poisonous.

At the cathode water takes electrons, and at the anode water gives them:
$$ \ce{2H2O(l) + 2e- -> H2(g) + 2OH-(aq)} \qquad \ce{2H2O(l) -> O2(g) + 4H+(aq) + 4e-} $$

The same electrons go through both strips. One molecule of $\ce{O2}$ gives away four of them, and with four you can make two molecules of $\ce{H2}$. So there are two volumes of hydrogen for one of oxygen. The tubes count electrons for you.

The equations say one more thing. The water at the cathode becomes basic and the water at the anode becomes acidic. A drop of an indicator shows two colours before the tubes are full. You met the first half in @fig:cor-three-views-rust, or nearly: there oxygen took the electrons, and the water became basic as well.

What does the sodium sulfate do? Look for it in the equations. It is not there. Its ions carry the charge through the water, as the bridge does, and at the end there is as much of it as before.

## Who goes first? {#sec:cor-who-first}

In that water there are also sodium ions. Why do they not take the electrons and become sodium? And if you put table salt into the water, chloride ions could give electrons at the anode. A cell with salt water has two takers and two givers. @fig:cor-which-ion-first puts all four on the ladder.

::: figure fig:cor-which-ion-first {fig=p2-12-which-ion-first width=0.95}
Salt water between two strips. The two rungs of water are drawn for pH 7, the two others for 1 mol/L. Each arrow is one pair, with the least voltage that it needs.
:::

A source must lift electrons from one of the lower rungs to one of the upper ones. Turn up the voltage slowly, and the shortest way opens first. It goes from oxygen to hydrogen and needs 1.23 V. Chlorine and hydrogen need 1.77 V. Chlorine and sodium need 4.07 V, and long before that the water has taken all the electrons. That is why nobody gets sodium metal out of salt water. If you want sodium, there must be no water: you melt the salt.

::: pitfall pit:cor-ions-present (The products are the ions of the salt)
"Sodium chloride is in the beaker, so electrolysis gives sodium and chlorine." Water is in the beaker too, and there is far more of it. Before you name a product, write down *everything* that can take electrons and everything that can give them. Then ask for the shortest climb.
:::

Now a test of the rule. The world makes more than 70 million tonnes of chlorine in a year, and most of it by electrolysis of salt water [@xiao2023]. By our ladder this should give oxygen. What went wrong?

The ladder told you the least voltage. It did not tell you the rate. To make one $\ce{O2}$, two molecules of water must lose four hydrogen ions and four electrons, and two oxygen atoms must find each other. That goes through many steps, and it is slow. Two chloride ions need far less. So in strong salt water, at a metal chosen for it, chlorine is ahead, although its climb is longer. Oxygen still comes with it when the metal is badly chosen, and people work hard to keep it out [@xiao2023].

The same thing happened without a word in our first figure. Zinc stands higher than hydrogen, so at the zinc strip hydrogen should come first. It is so slow on zinc that most of the electrons go to the zinc ions. You have seen this before. In Chapter 11 oxygen could have pulled hard at the coins, and it was too slow.

So use the ladder as a first answer: it tells you what *can* happen at a voltage. When two climbs are nearly equal, ask which one is faster, and ask an experiment.

::: check chk:uphill
1. A battery of 1.5 V is joined to the cell of zinc and copper the other way, with its plus side to the zinc. What happens?
2. In an electrolysis the anode is joined to the plus side of the source. In a battery that lights a lamp it is the minus pole. What is the same in both?
3. A solution holds $\ce{Cu^2+}$ and $\ce{Zn^2+}$, 1 mol/L each. You raise the voltage slowly. Which metal comes first at the cathode?
4. The tubes of @fig:cor-water-split hold 12 mL of hydrogen. How much oxygen is there, and which of the two gases would you lose more of if some dissolved?
:::

The two tubes gave us a hint. Four electrons make two molecules of hydrogen, never three. So the current counts atoms. If you know the current and the time, you should know the mass of a coat of silver before you take the spoon out. And if you weigh the spoon, you should know how many electrons there are in a mole.
