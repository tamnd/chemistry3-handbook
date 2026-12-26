---
title: Chains That Sleep
---

A pair of electrons is a good end for a chain, but it asks for a flask without water, without air, and without any monomer that has a proton to give. Radicals are not so proud. They grow in water, they do not mind an O$-$H group, and they take nearly every monomer that has a double bond. If only they did not die.

For forty years that seemed to be the choice, order or ease. Radicals attract each other. You cannot forbid them to meet. So what can you do?

## The rule of the squares {#sec:ctl-squares}

Look again at what a radical does. It can take up a unit, with the rate $k_\mathrm{p}[\mathrm{M}][\mathrm{M}\bullet]$, or it can meet another radical, with the rate $2k_\mathrm{t}[\mathrm{M}\bullet]^2$. The first has one radical in it, and the second has two.

::: figure fig:ctl-squares {fig=m1-10-deaths-go-with-the-square width=1}
Growth and deaths against the level of the awake radicals, both set to 1 at the level of an ordinary flask. At a tenth of the level a tenth of the growth is left, and only a hundredth of the deaths. Computed.
:::

So if you lower the level of the radicals to a tenth, the growth falls to a tenth and the deaths fall to a hundredth. For each unit that joins there are ten times *fewer* deaths. Few radicals are peaceful radicals.

But few radicals also mean few chains, or so it seems. Take the ordinary flask, and make its level small. Then the chains are long and they still come one after the other. They are not of equal age. To have order we need *many* chains that all grow from the first minute, and we need few radicals. How can there be many growing chains and few growing ends?

## They take turns {#sec:ctl-turns}

They can take turns.

::: definition def:ctl-dormant (Dormant chain) {lean="none: a definition"}
A **dormant chain** carries a cap at its growing end. It cannot grow and it cannot die. But the bond to the cap opens again and again, and then the chain is awake for a moment.
:::

::: figure fig:ctl-one-awake {fig=m1-10-one-awake-many-asleep width=1}
A crowd with one chain awake. The grey caps close all others. In a real flask there are not some dozen sleepers for each awake chain but a hundred thousand.
:::

Nearly all chains sleep, at every moment. A cap comes off somewhere, the chain takes up a unit or two, and a cap closes it again. A second later it is the turn of another one. Over the hours each chain is awake as often as each other one. So all of them grow, and all have nearly the same age in *awake time*. This is what counts for @eq:ctl-poisson.

::: figure fig:ctl-sleep-and-grow {fig=m1-10-sleep-and-grow interactive=sleep-and-grow width=1}
**Let six chains take turns.** In each step one of them loses its cap, takes up one to three units and gets the cap back. Read the lengths. Who is ahead after four steps, and who after twelve? Here the turns are dealt out, two for each chain. By lot it takes many turns until the lengths are nearly equal *in comparison with their length*.
:::

How long is one chain awake? Let us take a flask whose constants we know.

::: example ex:ctl-awake (A sixth of a second)
Take the flask of Chapter 7 with dodecyl methacrylate, with so little starter that the level of the radicals is a fifth of the value there, $\qty{2.66e-8}{mol/L}$. The monomer has 0.67 mol/L and $k_\mathrm{p} = \qty{1281}{L/(mol s)}$. There are so many capped chains that each of them gets 100 units while half of the monomer goes. How many sleepers are there for one awake chain, and how long is each of them awake?

*The chains.* Half of the monomer is 0.335 mol/L. With 100 units for each chain there are $0.335/100 = \qty{3.35e-3}{mol/L}$ of chains. For one awake chain there are $3.35\times10^{-3}/2.66\times10^{-8} = 126{,}000$ sleepers.

*The time.* The monomer has the half-life $\ln 2/(k_\mathrm{p}[\mathrm{M}\bullet]) = 0.693/(1281 \times 2.66\times10^{-8}) = \qty{20340}{s}$, or 5.65 h.

*Awake.* Each chain has a share of $1/126{,}000$ of this time. That is 0.16 s.

*Look back.* A chain lies in this flask for nearly six hours. It is awake for a sixth of a second, and in this time it takes up its hundred units. In Chapter 7 a chain of this monomer had about a fifth of a second, all in one piece, and then it was dead. Here nearly the same time is cut into slices.
:::

::: figure fig:ctl-cap-energy {fig=m1-10-equilibrium-of-the-cap width=1}
The energy of a capped chain and of an open one. The valley of the sleepers is much deeper. The way up is the breaking of one weak bond, and the way back has nearly no hill. A sketch without numbers.
:::

The balance between sleeping and waking is a chemical equilibrium (@def:far-equilibrium), and it lies far on the side of the sleepers. For a cap Y that comes off as a radical or something like it,

$$ \ce{P-Y <=> P^. + Y}, \qquad K = \frac{[\mathrm{P}\bullet][\mathrm{Y}]}{[\mathrm{P{-}Y}]} , \qquad [\mathrm{P}\bullet] = K\,\frac{[\mathrm{P{-}Y}]}{[\mathrm{Y}]} . $$ {#eq:ctl-balance}

One thing more is needed, and it is easy to forget. The turns must be *short*. If a chain that wakes up takes 500 units before the cap comes back, some chains have had one turn and others none, and the crowd is wide again. A good cap comes back after a few units at most.

## The price {#sec:ctl-price}

The awake chains are radicals, and they are free to meet. A cap does not forbid it. It makes it rare. So some chains die in each controlled growth of radicals, and one can count them beforehand.

::: law law:ctl-price (What control costs) {lean="none: a count of chains"}
Let $X_{\mathrm{n},0}$ be the mean length that the same flask, at the same level of radicals, would give without caps. If the controlled chains have $X_\mathrm{n}$ units, the share of dead chains is about
$$ \frac{X_\mathrm{n}}{X_{\mathrm{n},0}} . $$ {#eq:ctl-price}
And each radical that a starter brings in makes at most one dead chain: one if a hydrogen atom moves at the death, a half if two chains join (@law:rdc-pairs-or-single).
:::

*Why it is so.* Without caps there is one dead chain for each $X_{\mathrm{n},0}$ units that join. This count does not ask whether other chains are asleep nearby. In the time in which each of our chains gets $X_\mathrm{n}$ units, there come $X_\mathrm{n}/X_{\mathrm{n},0}$ dead chains for each of them.

::: example ex:ctl-dead-chains (Who is dead in the morning?)
The flask of @ex:ctl-awake would make chains of about 1000 units without caps at the start. Which share is dead when the chains have 100 units? And which share would be dead with the starter and the styrene of Chapter 7, where the chains had 17.6 units?

The 1000 units hold for the first moment. Until the chains have 100 units, half of the monomer goes, and with less monomer the chains get shorter. The mean over this time is $1000 \times 0.5/\ln 2 = 720$ units. So the share is $100/720 = 0.14$. One chain in seven is dead.

For the other flask the rule gives $100/17.6$, which is more than one. This means that nearly all chains would be dead before they are long. There caps are of no help.

*Look back.* Control wants few radicals, and few radicals are slow. You pay with time. And it wants short chains. A controlled growth to 100 units is easy, and one to 10,000 units is hard.
:::

The international union of chemists therefore asks not to say "living" for a growth with radicals. It speaks of *reversible-deactivation radical polymerization*: the caps put the chains to rest, and they give them back [@wikipediardrp2026]. Many chemists say "controlled". We do too.

## The cap that never dies {#sec:ctl-extra}

There is one more riddle. In @eq:ctl-balance the level of the awake chains depends on the level of the free caps, $[\mathrm{Y}]$. Who sets that? Nobody pours it in with such care.

The flask does it itself. Look at a flask in which only capped chains are at the start. Bonds open, and each opening gives one chain and one cap. Now two chains meet and are dead. Two caps are left over. They have no chain to go back to, and *a cap cannot join with another cap*. So with each pair of deaths two free caps are added, and they stay.

More free caps mean that each awake chain is closed sooner. So fewer chains are awake, and fewer die. The deaths slow themselves down (@fig:ctl-extra). After a few chains in a hundred have died, the flask is calm.

::: figure fig:ctl-extra {fig=m1-10-the-extra-radical-wins width=1}
Free caps, awake chains and dead chains against the time in a flask that begins with capped chains only. The scale of both axes goes in steps of ten. The caps rise and the awake chains fall, and in ten hours only about one chain in a hundred dies. Computed with constants that we chose.
:::

Chemists call this the *persistent radical effect*. Two of them met it in 1936, long before anybody thought of polymers. They heated a molecule that breaks into two unlike radicals, and nearly nothing happened: 87 percent of it was still there. One radical could join with its own kind, and the other one, a relative of Gomberg's (@sec:rad-bottle), could not. So the lazy one stayed until it was in excess, and it caught each partner before two partners could meet [@wikipediapersistentradical2026].

::: check chk:ctl-who-is-awake (Who is awake?)
::: figure fig:ctl-check-awake {fig=m1-10-check-who-is-awake width=1}
Three small crowds of chains. A grey cap means asleep, a bright dot awake. A black end is dead.
:::

1. In which crowd is the next death most likely?
2. In which crowd do all chains have a chance to become equally long?
3. In crowd P two awake chains meet and join. What happens to the number of chains, of awake ends and of free caps?
:::
