---
title: From Water into Oil
---

Cobalt and nickel stand side by side in the periodic table, and they are found side by side in ores and in old batteries. Their ions have the same charge, 2+, and nearly the same size. In water they swim together, one pink and one green. No filter tells them apart.

And yet they have to be parted, because a battery needs the right mixture and a steel the other one. How does one get two such ions out of each other's way?

## Two layers {#sec:wrk-two-layers}

Oil on water stays on top. A metal ion does not go into the oil: it has two charges and a coat of water, and oil has nothing to offer it. So the oil needs something in it that has.

::: figure fig:wrk-two-layers {fig=i2-13-two-layers width=1}
Water below, oil above. The extractant HL lives in the oil. At the border it gives H⁺ to the water and takes a metal ion up with it. A drawing.
:::

The something is a ligand with two sides. One side is a long, greasy tail of carbon, which keeps it in the oil. The other side is a hand with an OH group. At the border between the layers it can let go of its H⁺ and take hold of a metal. Two such ligands with one charge each make a complex $\ce{ML2}$ without any charge. From outside it is all grease. It goes into the oil, and the metal goes with it.

$$\ce{M^2+} + 2\,\ce{HL}_\text{(oil)} \rightleftharpoons {\ce{ML2}}_\text{(oil)} + 2\,\ce{H+}$$

Such a ligand is called an extractant. Look at the right side of the equation: for each metal that goes up, two H⁺ come down. So the acid of the water has a hand in it.

::: example ex:wrk-oil-and-acid (One unit of pH)
How does the amount in the oil depend on the pH?

*The constant* of the reaction is

$$K = \frac{[\ce{ML2}]_\text{oil}\,[\ce{H+}]^2}{[\text{M}]\,[\ce{HL}]_\text{oil}^2}$$

<!-- chb:allow Q003 M stands for any metal -->

*Ask for the ratio* of metal in the oil to metal in the water, and call it $D$:

$$D = \frac{[\ce{ML2}]_\text{oil}}{[\text{M}]} = K\,\frac{[\ce{HL}]_\text{oil}^2}{[\ce{H+}]^2}$$

Keep the extractant in large excess, so that $[\ce{HL}]$ stays practically the same. Then $D$ goes with $1/[\ce{H+}]^2$. One unit of pH more means ten times less H⁺, and $D$ becomes *a hundred* times larger.

*The half-way pH.* Where $D = 1$, and the two layers have the same volume, half of the metal is in the oil. Call this pH½. Then

$$\log D = 2\,(\text{pH} - \text{pH}_{1/2})$$

One unit above it, 99 % is in the oil. One unit below, 1 %.
:::

Every metal has its own pH½ for each extractant. If two metals have different ones, choose a pH between them, and one goes up and the other stays.

## Who goes first? {#sec:wrk-who-goes}

In 2005 Leszek Gotfryd measured the half-way pH of four metals with several extractants, at 20 °C [@gotfryd2005]. Here are two of them. Both hold with oxygen atoms on phosphorus. In A two of the four things on the phosphorus are carbon chains, in B they hang on it by oxygen.

| | zinc | copper | cobalt | nickel |
| --- | --- | --- | --- | --- |
| A, a phosphinic acid | 2.75 | 3.3 | 5.0 | 6.7 |
| B, a phosphoric acid | 1.8 | 3.1 | 3.6 | 4.2 |

::: figure fig:wrk-hands {fig=i2-13-oily-hands width=1}
Three extractants. In A and B an oxygen with H and an oxygen with a double bond sit on one phosphorus. C, an oxime, holds with an oxygen and a nitrogen. The long tails are drawn in grey.
:::

::: example ex:wrk-cobalt-from-nickel (Cobalt up, nickel down)
Which of the two parts cobalt from nickel better, and how well?

*The gap between the half-way points* is 6.7 − 5.0 = 1.7 for A and 4.2 − 3.6 = 0.6 for B.

*The ratio of the two $D$* at any pH is $10^{2 \times 1.7} = 10^{3.4} = 2500$ for A and $10^{1.2} = 16$ for B.

*Choose the pH in the middle.* For A this is 5.85. There $D$ of cobalt is $10^{2 \times 0.85} = 50$, so 98 % of the cobalt is in the oil. For nickel it is 1/50, so 2 % of it is there too. For B, at pH 3.9, it is 80 % of the cobalt and 20 % of the nickel.

*Judge.* One step with A does what several with B have to do. In practice one does not stop after one step anyway: the layers go through a row of tanks in opposite directions.

*Check.* 1/(1 + 1/50) = 0.980, and 1/(1 + 50) = 0.020. They add up to one, as they must for two points that lie the same way from the middle.
:::

::: figure fig:wrk-who-goes {fig=i2-13-who-goes-into-oil width=1}
The share in the oil against pH, for extractant A above and B below. The half-way points are measured [@gotfryd2005]. The curves are not: they are drawn through them with the rule of the example, for equal volumes and much extractant.
:::

## Why this order? {#sec:wrk-why-order}

Now read the table with Chapter 10 in mind. The row of Irving and Williams (@law:stb-irving-williams) says that nearly every ligand holds nickel better than cobalt, and copper best of all. With A and B nickel comes *last*, and zinc first. Has the row broken down?

Remember what is on the other side. The metal does not come from nowhere. It comes from six molecules of water, and it has to give these up. What decides is the *difference* between the ligand and the water.

A paper of 2026 measured the gaps for the metal in the oil and in the water [@raiguel2026]. For nickel in water the gap is $\qty{8500}{cm^-1}$. With extractant B it is smaller, $\qty{8140}{cm^-1}$. Nickel gets a bonus of 1.2 times the gap from its d electrons (@def:hmp-stabilization). So on the way into the oil it loses

$$1.2 \times (8500 - 8140) = \qty{432}{cm^-1} = \qty{5.2}{kJ/mol}$$

Zinc has ten d electrons. Its bonus is zero in the water and zero in the oil. It has nothing to lose, and goes first.

And if the ligand had a *larger* gap than water? Then all this must turn round. Extractant C holds with a nitrogen and an oxygen. For copper its gap is 15,200, against 12,400 in water and 11,600 with B. And with ligands of this kind the order is copper, nickel, cobalt, zinc [@raiguel2026]: the row of Irving and Williams again. In Gotfryd's hands zinc needed pH 6.1 with it, instead of 1.8 with B [@gotfryd2005].

::: figure fig:wrk-gap-decides {fig=i2-13-gap-turns-the-order width=1}
The gap of copper(II) with extractant B, with water, and with extractant C [@raiguel2026]. Left of water a metal with a d bonus loses on the way into the oil. Right of water it gains.
:::

So this job hangs on the *gap*, and on a comparison with water. It is the same table of humps that you drew in Chapter 7. There it was about heats that nobody notices. Here it decides which tank the cobalt is in.

The gap is not all. Between cobalt and nickel A is much better than B, although both hold with the same atoms. The shape of the tails and how much room there is have a part in it. Nobody would have found the 1.7 with a pencil.

And ask the first question of the passport once more: how many neighbours? In water cobalt(II) has six. In the oil with A or B its light is that of cobalt with *four*, in a tetrahedron [@raiguel2026]. Four take less room between bulky tails than six. The nickel of our little sum stays at six. According to the same paper this change does little to the order of the metals, so it is not the whole answer to the 1.7 either.

## And back again {#sec:wrk-back}

A metal in the oil is of no use to anybody. How does one get it out?

You have the answer already. One unit of pH less, and $D$ falls to a hundredth. When such oil meets acid, the reaction runs back: H⁺ goes to the ligand, the metal goes into the water, now without its neighbour. The oil with its ligand is as it was and goes back to the first tank.

::: figure fig:wrk-cycle {fig=i2-13-acid-takes-it-back width=1}
The round trip of a ligand. Left it takes cobalt at pH 5.85. Right it gives it to acid and has its H⁺ back. The metal goes through, the ligand stays. The paid coin is H⁺.
:::

Compare this with gadolinium. There a ligand that lets go in acid would be a failure. Here a ligand that did *not* let go would be useless, because one would need a new one for each metal ion. *Too strong* is a fault as well. The constant must be just large enough to turn round with a change of the acid.

(Such plants work with strong acids and with solutions that burn, in closed tanks and with trained people. This is a story about equilibrium and no instruction. And nobody opens a battery at home for its cobalt: batteries can catch fire, and they go to the collection point as they are.)

## A hand for iron {#sec:wrk-iron-catcher}

People are not the first who fish for metals. In soil with air in it iron is there as iron(III), and nearly all of it is solid rust. A fungus needs iron and cannot walk to it. So it sends out a molecule, the molecule takes one iron, and the fungus takes it up again.

::: figure fig:wrk-iron-catcher {fig=i2-13-iron-catcher width=1}
The iron catcher of a fungus, from its crystal [@hossain1997]. Three arms on one ring of six links hold the iron with six oxygen atoms at 197 to 203 pm. Hydrogen atoms are left out.
:::

Go through it with the tools of this volume. Iron(III) is small, with a high charge: hard. The catcher offers it oxygen, six times. The six come from one molecule, so one iron makes a whole coat of water free (@law:che-count-the-free). The five d electrons give no bonus and ask for no special shape. Nobody could have built it better from the table, and it is older than all tables.

And the return? The fungus has to get the iron out of its own claw. Here you can foretell again. Iron(II) is larger and has a smaller charge, so it is held much less by such oxygens. One electron, and the hand opens. It is the electron of the ink once more.

## What no table foretells {#sec:wrk-no-table}

You now have five jobs behind you, and in each one the four questions were enough to *understand*. Were they enough to *foretell*? Be honest.

::: figure fig:wrk-no-table {fig=i2-13-what-no-table-foretells width=1}
What you can say about a new ligand before anybody has made it, and what not.
:::

From a drawing you can say which atom is good for which metal, whether a claw or a ring will help, how many electrons will be single, and in which direction the row of the metals will go. You cannot say the constant to one power of ten. You cannot say how long the metal stays: that rings are slow is known because somebody measured it. You cannot say whether the complex dissolves in the oil or whether it falls out in the border as a third layer. And what it does in a living thing cannot be read from any table: nobody foresaw the long bacteria.

That is no weakness of the subject that you should be ashamed of. It is the reason why there is still work to do. I3 asks what happens when a metal binds to carbon, I6 what metals do in living things, and I7 what happens on the way, between the first and the last picture.

## The passport of the extractant {#sec:wrk-passport-oil}

| Question | Answer |
| --- | --- |
| Metal | cobalt(II) and nickel(II), seven and eight d electrons |
| Neighbours | oxygen atoms on phosphorus, outside a coat of grease |
| Gap | smaller than with water, so a metal with a d bonus loses |
| Spin | three single electrons in cobalt, two in nickel; without a role here |
| Strength and time | pH½ 5.0 and 6.7; the two layers were mixed for 10 minutes [@gotfryd2005] |
| **The job hangs on** | **a strength that can be turned round with acid, and the gap** |
| What goes wrong | too weak takes nothing, too strong gives nothing back |

::: check chk:wrk-oil
1. A water with zinc(II), copper(II) and nickel(II) stands at pH 5, in equal volumes with extractant A. Which metals are mostly in the oil? At which pH is half of the copper back in the water, and at which half of the zinc?
2. Somebody has a new extractant with pH½ = −3 for cobalt. She is proud of it. What will she curse later?
3. An extractant has a gap larger than that of water. Who goes first, nickel or zinc?
:::

**Look back.** A ligand with a greasy coat, a coin called H⁺, and a comparison with water. You have seen the same four questions five times now, and each time another one did the work. On the next page they are waiting in your kitchen.
