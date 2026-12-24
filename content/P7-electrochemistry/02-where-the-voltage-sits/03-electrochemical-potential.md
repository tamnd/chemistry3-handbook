---
title: When nobody wants to cross
---

Drop a clean zinc strip into water with some zinc ions in it. For a tiny part of a second, more ions leave the metal than come back. Then the traffic is even, and it stays even for as long as you like. Something turned the ions round. It was not a lack of zinc, and it was not a lack of room in the water.

::: figure fig:sit-zinc-comes-to-rest {fig=p7-02-zinc-comes-to-rest width=1}
The first moments of a zinc strip in water. Left: more ions leave than return. Middle: each one that left has made the metal more negative, and leaving gets harder. Right: as many come back as leave. Drawn with far too few particles, and the number of arrows is invented.
:::

## Two parts in one sum {#sec:sit-two-parts}

An ion that crosses a border changes its neighbours, and that has a price or a gain. It also changes its potential, and because it has a charge, that has a price or a gain, too. Volume P3 added the two for an ion at a wall between two waters (@der:pot-electrochemical). The same sum works at the border of any two phases, and for electrons as well.

::: definition def:sit-electrochemical-potential (Electrochemical potential) {lean="none: a definition"}
The **electrochemical potential** of a particle B with the charge number $z_\mathrm{B}$ in a phase with the inner potential $\varphi$ is
$$ \tilde\mu_\mathrm{B} = \mu_\mathrm{B} + z_\mathrm{B}F\varphi. $$ {#eq:sit-sum}
The first part is chemical, and the second is electric. The unit is J/mol. For electrons $z = -1$, so $\tilde\mu_\mathrm{e} = \mu_\mathrm{e} - F\varphi$.
:::

Watch the sign of the electron. A higher potential *lowers* its energy. In the staircase drawing a positive ion rolls down, and an electron rolls up.

::: law law:sit-equal-at-rest (Equal at rest) {lean="none: follows from the lowest Gibbs energy, as in P3"}
If a particle B can cross the border between two phases, then at rest
$$ \tilde\mu_\mathrm{B}^{\,1} = \tilde\mu_\mathrm{B}^{\,2}. $$ {#eq:sit-equal}
If the two are not equal, B goes toward the lower value.
:::

The first word of the law is the one that gets lost. *If* a particle can cross. The law says nothing about a particle that cannot. So before you use it, ask who holds the ticket for this border.

| Border | Who crosses | Who does not |
| -------------------------------- | ---------------------- | ---------------------- |
| copper and zinc that touch | electrons | the ions of the metals |
| zinc and water with zinc ions | $\ce{Zn^2+}$ | electrons |
| platinum and water with $\ce{Fe^2+}$ and $\ce{Fe^3+}$ | electrons, carried away by the ions | platinum ions |
| silver chloride and salt water | $\ce{Cl-}$ | electrons |

Here is the reason why the pile works and a ring of two metals does not. In a pure ring of metal electrons can cross every border, so their $\tilde\mu$ is equal everywhere, and nobody has a reason to run. Water breaks the chain. It lets ions through and holds electrons back, and the electrons on its two sides can have different values.

## Why it stops {#sec:sit-why-it-stops}

Put numbers on the zinc. Say that a zinc ion is lower by 40 kJ/mol in this water than in the metal, by its chemical part. The number is invented, because the true one is unknown, and you will see why. At the start the metal has no charge, and ions leave. The metal gets negative. Its potential sinks below the water, and now the charge part of an ion in the *water* is the higher one. It has to climb out. The step grows until the climb is 40 kJ/mol:
$$ 2F\,\Delta\varphi = \qty{40}{kJ/mol}, \qquad \Delta\varphi = \frac{40{,}000}{2 \times 96{,}485} = \qty{0.21}{V}. $$

::: figure fig:sit-two-parts-one-sum {fig=p7-02-two-parts-one-sum width=1}
One mole of zinc ions in the metal and in the water, before and after. The chemical part does not change. The charge part grows until the two sums are level. The 40 kJ/mol are invented.
:::

::: figure fig:sit-slide-the-charge {fig=p7-02-slide-the-charge width=0.9}
The sum for the two sides against the step of the potential. They meet at one step only. To the left of it ions leave, and to the right of it they come back. Computed for the invented 40 kJ/mol.
:::

A fifth of a volt needs the charge of about a nanogram and a half. So that is why it stops after nanograms: *charge is expensive.* A mole of ions costs almost 100 kJ for each volt and each charge number, and a trace of charge already makes a volt.

Compare it with sugar in tea, which goes on dissolving until the tea is full. Sugar has no charge, so its second part is zero, and only the first part can stop it.

## What cannot be taken apart {#sec:sit-not-apart}

Write the law for the zinc ion and solve for the step:
$$ \varphi_\mathrm{metal} - \varphi_\mathrm{water} = \frac{\mu_\mathrm{water} - \mu_\mathrm{metal}}{2F}. $$ {#eq:sit-step}
On the left is a step that you would like to know. On the right is a difference of two chemical parts, in water and in metal, between phases that have nothing in common. To measure it you would have to carry a zinc ion across without its charge. No such thing exists. An ion comes with its charge, always, and each measurement gives the sum.

But look at what happens when the water changes and the metal stays. In a thin solution $\mu_\mathrm{water} = \mu^\circ + RT\ln(c/c^\circ)$, by @eq:pot-solute. The unknown parts are the same before and after, so they drop out of the *change*:
$$ \text{change of the step} = \frac{RT}{2F}\ln\frac{c_\text{new}}{c_\text{old}}. $$ {#eq:sit-change}
For ten times less zinc this is $\frac{25.7}{2}\ln\frac{1}{10} = \qty{-29.6}{mV}$. This is the 30 mV of @fig:sit-move-the-steps. You may have met it as the law of Nernst (@law:ele-nernst), and Chapter 5 makes it exact.

::: figure fig:sit-parts-nobody-separates {fig=p7-02-parts-nobody-separates width=1}
What a meter gives, what people agree on, and what only a model can give. The last group is not wrong. It has its place in Chapters 4 and 14, with its name on it.
:::

## What a voltmeter compares {#sec:sit-voltmeter}

So a voltmeter cannot see one step. What does it see? Look at its two wires.

::: derivation der:sit-what-a-voltmeter-reads (What a voltmeter reads) {lean="none: two uses of the law of equal values at rest"}
*The question.* A cell has a wire of copper at each end, at one temperature. Which quantity does a voltmeter show, and what does it have to do with the reaction?

*The wires.* A voltmeter lets a tiny current pass and shows how strongly the electrons are pushed from one wire to the other. The push is the difference of $\tilde\mu_\mathrm{e}$. For one mole of electrons that go from left to right it is $\tilde\mu_\mathrm{e}^\mathrm{right} - \tilde\mu_\mathrm{e}^\mathrm{left}$. Divide by the charge $-F$, and you have volts:
$$ E = -\frac{\tilde\mu_\mathrm{e}^\mathrm{right} - \tilde\mu_\mathrm{e}^\mathrm{left}}{F}. $$ {#eq:sit-meter}
Both wires are the same metal, so $\mu_\mathrm{e}$ is the same in both and drops out. What stays is $E = \varphi_\mathrm{right} - \varphi_\mathrm{left}$, the distance between the two ends of the staircase.

*The inside.* Take zinc at the left and copper at the right. At each border use @law:sit-equal-at-rest for the one that crosses. Electrons cross from the wire to the zinc, so they have the same $\tilde\mu_\mathrm{e}$ in both. Zinc is made of ions and electrons, and so
$$ \mu(\ce{Zn}) = \tilde\mu(\ce{Zn^2+}) + 2\tilde\mu_\mathrm{e}^\mathrm{left}, \qquad \mu(\ce{Cu}) = \tilde\mu(\ce{Cu^2+}) + 2\tilde\mu_\mathrm{e}^\mathrm{right}, $$
with the ions as they are in the two solutions. Subtract the first from the second:
$$ 2\left(\tilde\mu_\mathrm{e}^\mathrm{right} - \tilde\mu_\mathrm{e}^\mathrm{left}\right) = \underbrace{\mu(\ce{Cu}) + \mu(\ce{Zn^2+}) - \mu(\ce{Zn}) - \mu(\ce{Cu^2+})}_{\Delta G} + 2F\left(\varphi_\mathrm{water}^\mathrm{left} - \varphi_\mathrm{water}^\mathrm{right}\right). $$
Put this into @eq:sit-meter:
$$ E = -\frac{\Delta G}{2F} + \left(\varphi_\mathrm{water}^\mathrm{right} - \varphi_\mathrm{water}^\mathrm{left}\right). $$ {#eq:sit-with-junction}

*Read it.* The steps at the metals are gone. If both waters have the same potential, the meter shows the Gibbs energy of the reaction and nothing else. If they have not, the difference between the two waters comes on top. @sec:sit-two-waters is about this last term.
:::

::: figure fig:sit-what-the-meter-compares {fig=p7-02-what-the-meter-compares width=1}
The electron in the left wire and in the right wire, drawn as two heights of $\tilde\mu_\mathrm{e}$. The meter shows the distance, divided by $-F$. The potential $\varphi$ runs the other way, because the electron is negative. For the cell of zinc and copper with 1.10 V.
:::

Test the formula where it must give zero. Let a zinc strip and a copper wire touch, and put one wire of the meter on each. There is a step of $\varphi$ between the two metals, perhaps half a volt. The meter shows nothing. It should not, because electrons can cross, and $\tilde\mu_\mathrm{e}$ is the same on both sides. The step in $\varphi$ is real, and a meter has no eye for it.

This settles Volta's question. His step exists, and it helps to make up the sum. But a meter does not measure the $\varphi$ of a metal against another metal. It asks electrons whether they would rather be elsewhere.

::: check chk:when-nobody-wants-to-cross
1. In a thin solution the amount of $\ce{Zn^2+}$ is doubled. By how much does the step between metal and water change, and which side gets more positive?
2. A piece of glass stands in salt water. Can you use @law:sit-equal-at-rest for the electrons in it? Give a reason.
3. The step at a silver strip in a silver solution gets higher by 10 mV. What is the change of the charge part for one mole of $\ce{Ag+}$, in kJ?
4. The wires of a cell are copper at the left and iron at the right, and both meter wires are copper. Does the iron change the reading?
:::
