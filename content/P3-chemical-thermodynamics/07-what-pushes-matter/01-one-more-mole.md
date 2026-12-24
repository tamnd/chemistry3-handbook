---
title: One more mole
---

So far the systems of this volume had a fixed amount of matter in them. Heat crossed the border and so did work, but no molecule did. Real life is less tidy. A puddle dries, sugar dissolves, a leaf drinks. In each case matter leaves one place and enters another, and we need an account for it.

Look at a large glass of sugar water on a table, at a fixed temperature and a fixed pressure. The system is what is in the glass. Now one grain of sugar crosses the border and dissolves. The temperature and the pressure are what they were, and still the Gibbs energy of the system has changed, because there is more of the system. Chapter 6 wrote $\mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p$. For the grain this says zero, so a term is missing.

## A term for each substance {#sec:pot-open-account}

::: derivation der:pot-open-account (The Gibbs energy of a system with an open border) {lean="none: the total differential of F1, Chapter 6, with a name for each slope"}
The state of a mixture of A and B is fixed by its temperature, its pressure and the two amounts. So $G$ is a function of four variables, $G(T, p, n_\mathrm{A}, n_\mathrm{B})$. A small change of all four at once is the sum of four slopes, each times its own small step (@der:var-total in volume F1):
$$ \mathrm{d}G = \left(\frac{\partial G}{\partial T}\right)_{p,n}\mathrm{d}T + \left(\frac{\partial G}{\partial p}\right)_{T,n}\mathrm{d}p + \left(\frac{\partial G}{\partial n_\mathrm{A}}\right)_{T,p,n_\mathrm{B}}\mathrm{d}n_\mathrm{A} + \left(\frac{\partial G}{\partial n_\mathrm{B}}\right)_{T,p,n_\mathrm{A}}\mathrm{d}n_\mathrm{B}. $$
The first two slopes are taken with both amounts held fixed. That is a closed system, and Chapter 6 found them already: they are $-S$ and $V$. The last two are new. Each asks how much $G$ rises when a little of one substance is added and nothing else is changed. Give them the letters $\mu_\mathrm{A}$ and $\mu_\mathrm{B}$. Then
$$ \mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p + \mu_\mathrm{A}\,\mathrm{d}n_\mathrm{A} + \mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}. $$
With more than two substances there is one such term for each, and we write them as one sum:
$$ \mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p + \sum_\mathrm{B} \mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}. $$ {#eq:pot-dg}
:::

In a sum like this one the index B runs over all substances. It is the same index that volume P2 writes as J in its Chapter 3. Where only two substances are there, we call them A and B, and A is the one that there is more of, as the water.

::: definition def:pot-chemical-potential (Chemical potential) {lean="none: a definition, with nothing to prove"}
The **chemical potential** of a substance B in a mixture is the slope of the Gibbs energy with the amount of B, while the temperature, the pressure and all other amounts stay the same:
$$ \mu_\mathrm{B} = \left(\frac{\partial G}{\partial n_\mathrm{B}}\right)_{T,\,p,\,\text{other } n}. $$ {#eq:pot-mu}
Its unit is the joule for each mole, J/mol.
:::

Read it as a price. If you want one more mole of B in this mixture, $\mu_\mathrm{B}$ is what it costs in Gibbs energy. But be careful with the words "one more mole". A mole of sugar is 342 g, and in a small glass it would change the whole mixture and its price. There are two honest ways out. You add a thousandth of a mole and multiply the cost by a thousand. Or you think of a lake, in which one mole more or less is not noticed. Both give the slope of @fig:pot-price-of-one-more.

::: figure fig:pot-price-of-one-more {fig=p3-07-price-of-one-more width=1}
The Gibbs energy of a mixture against the amount of B in it, computed from a model with 1 mol of A. The slope at a point is the chemical potential of B there. The more B is in the mixture, the steeper the curve: the next mole costs more.
:::

The curve in the figure first falls a little, has its lowest point near 0.05 mol, and then climbs, steeper and steeper. The first bit of B even lowers $G$, and a mixture with little B takes more of it at a low price. When B is common there, the price is high. You will see in @sec:pot-solute that this shape comes from a logarithm.

::: example ex:pot-read-a-slope (Two slopes from one curve)
The system is the mixture of @fig:pot-price-of-one-more, 1 mol of A with some B, and B crosses the border. The curve reads 4.56 kJ at 1.0 mol of B and 5.20 kJ at 1.1 mol. How large is $\mu_\mathrm{B}$ between them? Compare with the start, where the curve goes from −0.03 kJ at 0.10 mol to 0.26 kJ at 0.20 mol.

First pair: $(5.20 - 4.56)/0.10 = \qty{6.4}{kJ/mol}$. Second pair: $(0.26 + 0.03)/0.10 = \qty{2.9}{kJ/mol}$. So the same mole costs twice as much where B is common. A small detail: neither number belongs to one point. Each is a mean over the step, and a smaller step comes nearer to the slope.
:::

## The same price in the other account {#sec:pot-same-price-in-u}

Chapter 6 has a second account, for the internal energy. What is the price of a mole there? Start from $G = U - TS + pV$, so $U = G + TS - pV$, and take the small change of each term:
$$ \mathrm{d}U = \mathrm{d}G + T\,\mathrm{d}S + S\,\mathrm{d}T - p\,\mathrm{d}V - V\,\mathrm{d}p. $$
Put @eq:pot-dg in the place of $\mathrm{d}G$. The terms with $\mathrm{d}T$ cancel, and so do the terms with $\mathrm{d}p$. What stays is
$$ \mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V + \sum_\mathrm{B}\mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}. $$ {#eq:pot-du}

The same $\mu_\mathrm{B}$ stands in both. This is how Josiah Willard Gibbs found it. He defined his "potential" from the energy, and he added at once that other quantities serve as well, if the right things are held fixed [@gibbs1906, page 93]. In @eq:pot-du these are the entropy and the volume. Nobody can hold the entropy of a glass fixed while sugar falls in. So we use $G$, where a thermostat and the open air do the work.

But @eq:pot-du shows something that @eq:pot-dg hides. Look at its three terms side by side, as in @fig:pot-three-pushes.

::: figure fig:pot-three-pushes {fig=p3-07-three-pushes width=1}
Three terms of one equation. In each of them a quantity that pushes stands before a quantity that moves.
:::

In front stands a quantity that does not depend on the size of the system: $T$, $p$ and $\mu$. Behind it stands the change of a quantity that does: $S$, $V$ and $n$. Two bodies with different temperatures exchange entropy, and we call it heat. Two gases with different pressures exchange volume, when a piston lets them. The volume goes to the gas with the *higher* pressure, and this is what the minus sign in front of $p\,\mathrm{d}V$ says. So there should be a rule of the same kind for the third pair. @sec:pot-downhill derives it.

## The sum with no correction {#sec:pot-plain-sum}

How large is the whole Gibbs energy of a mixture, if you know the two prices? You might fear a difficult integral, because the prices move while you mix. There is a way around it, and it needs no calculus beyond a constant slope. @fig:pot-add-in-one-ratio has the idea.

::: derivation der:pot-plain-sum (The Gibbs energy is a plain sum)
The mixture is built in thought, and in one ratio. An empty glass has the temperature $T$ and the pressure $p$. It gets drop after drop, and each drop has the composition of the finished mixture, with the mole fractions $x_\mathrm{A}$ and $x_\mathrm{B}$. If the total amount grows by $\mathrm{d}n$, then $\mathrm{d}n_\mathrm{A} = x_\mathrm{A}\,\mathrm{d}n$ and $\mathrm{d}n_\mathrm{B} = x_\mathrm{B}\,\mathrm{d}n$.

What are the prices along this way? $\mu_\mathrm{B}$ does not depend on how much mixture there is. To see this, think of two equal glasses that become one. $G$ is twice as large, and so are all amounts. A slope is a change of $G$ divided by a change of $n$, and the factor 2 cancels. So $\mu_\mathrm{B}$ depends on the temperature, the pressure and the ratio of the substances, and on nothing else. All three are constant while we build. By @eq:pot-dg, with $\mathrm{d}T = 0$ and $\mathrm{d}p = 0$,
$$ \mathrm{d}G = \mu_\mathrm{A}x_\mathrm{A}\,\mathrm{d}n + \mu_\mathrm{B}x_\mathrm{B}\,\mathrm{d}n = (x_\mathrm{A}\mu_\mathrm{A} + x_\mathrm{B}\mu_\mathrm{B})\,\mathrm{d}n. $$
The bracket is constant. An empty glass has $G = 0$. So the sum of all steps, from 0 to $n$, is the bracket times $n$. And $n x_\mathrm{A}$ is $n_\mathrm{A}$, so
$$ G = n_\mathrm{A}\mu_\mathrm{A} + n_\mathrm{B}\mu_\mathrm{B}. $$ {#eq:pot-sum}
$G$ is a state function. It does not remember how the glass was filled. So the result holds for each way of making the mixture, also when all the water went in first.
:::

::: lean der:pot-plain-sum
**A computer checked this.** Lean checked @eq:pot-sum for any number of substances, not only for two. It also checked that the prices are the same in a large and in a small glass of the same mixture. Two things went in. For a small step of all amounts together, @eq:pot-dg gives the change of $G$. And two times the mixture has two times the Gibbs energy, and so on for each factor. For a drop of a fog this fails, because its surface counts too.
:::

::: figure fig:pot-add-in-one-ratio {fig=p3-07-add-in-one-ratio width=1}
The glass is filled with drops that all have the composition of the end. The prices never change on this way, so the sum has two terms and no integral.
:::

This is a surprise, and it is worth a second look. The two prices are not those of the pure substances. They are prices *in this mixture*. With them the sum is exact, and no correction for mixing has to be added. The correction hides in the prices.

For a pure substance there is one term. Then $G = n\mu$, and $\mu$ is the Gibbs energy of one mole, $\mu = G_\mathrm{m}$. That gives us numbers to start with. For ice and liquid water at −10 °C, volume P2 computed that one mole of ice lies 0.22 kJ below one mole of water (P2, Chapter 4). So at −10 °C the $\mu$ of ice is 0.22 kJ/mol lower than the $\mu$ of water.

One question is left open, and you may have asked it. What is $\mu$ itself, and not a difference? There is no answer to it, as there is none for the enthalpy. Tables choose a zero for the elements and count from there. In this chapter only differences appear, so the zero drops out each time.

::: check chk:one-more-mole
1. @fig:pot-check-price shows the Gibbs energy of two mixtures against the amount of B. In which of them is $\mu_\mathrm{B}$ larger at the marked point? In which is $G$ larger?
2. A bottle holds 2 mol of A and 3 mol of B. The prices in this mixture are $\mu_\mathrm{A} = \qty{-1.0}{kJ/mol}$ and $\mu_\mathrm{B} = \qty{-2.0}{kJ/mol}$. How large is $G$? You pour half of the bottle away. What happens to $G$, and what happens to $\mu_\mathrm{B}$?
3. A friend says: "The Gibbs energy of a mixture is the sum of the Gibbs energies of the pure substances." Which one word in the sentence would you change?
:::

::: figure fig:pot-check-price {fig=p3-07-check-price width=0.8}
For question 1. Two mixtures, 1 and 2, with a dot on each curve.
:::
