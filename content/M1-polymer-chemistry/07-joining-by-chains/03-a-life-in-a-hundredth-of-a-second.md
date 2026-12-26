---
title: A Life in Hundredths of a Second
---

We know how many chains are alive, and we know how many die in a second. Then we also know how long one of them lives. You did this sum with the bath: a stock is a flow times a stay (@sec:nev-stock).

## How long does it live? {#sec:rdc-life}

The stock is $[\mathrm{M}\bullet]$, and the flow through it is the rate of the deaths, $2k_\mathrm{t}[\mathrm{M}\bullet]^2$. So the mean life is

$$ \tau = \frac{[\mathrm{M}\bullet]}{2k_\mathrm{t}[\mathrm{M}\bullet]^2} = \frac{1}{2k_\mathrm{t}[\mathrm{M}\bullet]} . $$ {#eq:rdc-life}

::: example ex:rdc-one-life (One life)
*Styrene.* $\tau = 1/(2 \times 3.95 \times 10^{8} \times 2.98 \times 10^{-8}) = \qty{0.042}{s}$.

*Methyl methacrylate.* 0.086 s. *Dodecyl methacrylate.* 0.19 s.

*What does it do in this time?* Beside a radical of styrene stand 0.67 mol/L of monomer. It takes up $k_\mathrm{p}[\mathrm{M}] = 341 \times 0.67 = 228$ units in a second, so one unit in 4.4 thousandths of a second. In its whole life these are $228 \times 0.0424 = 9.7$ units.

*Look back.* A chain of styrene is born, takes up ten units and is dead, all within a twentieth of a second. The reaction runs for hours.
:::

::: figure fig:rdc-one-hour {fig=m1-07-one-hour-of-short-lives width=1}
Forty lives in one hour, one in each row, drawn by lot. Each life is drawn as a dot, about 600 times wider than it is. In its true width no printer could show it.
:::

Spend a minute with @fig:rdc-one-hour. An hour has 85,000 such lives, one after the other. A chain that was born in the first minute has been dead for 59 minutes. It does not grow any more, and it will not wake up. The chains that you find in the flask after an hour are nearly all dead, and they were made one by one, all through the hour. *This* is the picture to keep. The chains do not grow together. They are made one after the other, each of them in a moment.

::: figure fig:rdc-life-steps {fig=m1-07-life-of-one-radical interactive=life-of-one-radical width=1}
**Step through one life.** A radical starts, takes up one unit after the other, and meets a second chain. Read the clock below the picture. The numbers are mean values of the model for styrene at 60 °C. In a real flask the gaps are not equal.
:::

## Units for each start {#sec:rdc-units}

::: derivation der:rdc-units-per-start (Units for each start) {lean="none: a ratio of two rates"}
A radical takes up units with the rate $k_\mathrm{p}[\mathrm{M}]$ as long as it lives. So one start gives
$$ \nu = k_\mathrm{p}[\mathrm{M}] \, \tau = \frac{k_\mathrm{p}[\mathrm{M}]}{2k_\mathrm{t}[\mathrm{M}\bullet]} $$ {#eq:rdc-units}
units in the mean. This is also the rate of the growth divided by the rate of the deaths.
:::

Volume P4 has a chain length too, and there the turns were counted for a start with *two* radicals (@def:whl-chain-length). Our $\nu$ counts them for one radical. So the number of P4 is $2\nu$.

::: figure fig:rdc-three-lives {fig=m1-07-three-monomers-three-lives width=1}
Three monomers in the same solution, at 60 °C: the life of one chain, the units that it takes up in each second, and the product of both. Computed from the constants of the paper.
:::

Why does dodecyl methacrylate make such long chains (@fig:rdc-three-lives)? Its radical grows four times as fast as that of styrene. But it also lives more than four times as long, and this is the larger part. The usual reason that chemists give is the bulk of the long tails: two such ends come together slowly in the liquid. Who meets nobody lives long.

## Pairs or single? {#sec:rdc-pairs}

$\nu$ is not yet the length of a chain that you can take out of the flask. This depends on the last moment.

::: law law:rdc-pairs-or-single (Pairs or single) {lean="none: a count of chains"}
If all chains end by joining, a dead chain has the units of two starts, $X_\mathrm{n} = 2\nu$. If all of them end by handing over a hydrogen atom, it has the units of one, $X_\mathrm{n} = \nu$. If the share $\lambda$ of the deaths hands over a hydrogen atom,
$$ X_\mathrm{n} = \frac{2\nu}{1 + \lambda} . $$ {#eq:rdc-pairs}
:::

The rule is a count. A death takes two radicals with $2\nu$ units together. One dead chain comes out of it, or two. In the mean it is $1 + \lambda$ chains.

::: example ex:rdc-pairs (How long are they?)
*Styrene.* $\nu = 9.7$ and $\lambda = 0.1$ give $X_\mathrm{n} = 2 \times 9.7/1.1 = 17.6$ units.

*Methyl methacrylate.* $\nu = 48$ and $\lambda = 0.63$ give $X_\mathrm{n} = 96/1.63 = 59$ units.

*Dodecyl methacrylate.* $\nu = 163$, and with the same $\lambda$ it is 199 units. The paper took the 0.63 for this one too, and says that this is an assumption.

*Look back.* The paper has 18, 59 and 199 in its table [@alghamdi2024]. That is no proof that we are right. The authors did not count these chains. They computed the lengths, with the same equation and the same constants. What they *measured* is the curve of the masses from a gel column (Chapter 3), and they looked at how its top moves when it gets warmer. We come to this in @sec:rdc-heat.
:::

Eighteen units are a short chain. No cup could be made of it. The solution in this experiment was thin on purpose, and it had much starter, because the authors wanted short chains.

::: example ex:rdc-thousand (A thousand in a third of a second)
*What we want.* The claim of the first page: a thousand units in a third of a second, and less than one hundredth after an hour.

*Pure styrene.* A litre has 8.35 mol. A radical takes up $341 \times 8.35 = 2850$ units in a second. For 1000 units it needs 0.35 s.

*The flask.* If each radical lives 0.35 s, the level is $[\mathrm{M}\bullet] = 1/(2k_\mathrm{t}\tau) = \qty{3.6e-9}{mol/L}$. The monomer goes with $k_\mathrm{p}[\mathrm{M}\bullet] = \qty{1.2e-6}{1/s}$. In an hour this is 0.44 percent.

*Look back.* We kept the constants of the thin solution. In a liquid that gets thick, long chains find each other less easily, so they live longer. The numbers show the size of things, and no more.
:::

## Two histories of the length {#sec:rdc-two-histories}

::: figure fig:rdc-two-histories {fig=m1-07-length-against-conversion-twice width=1}
The mean length of all chains made so far against the share of the links or units that have reacted. Step growth starts at one and shoots up at the end. Chain growth is there at once and falls a little. Computed: $X_\mathrm{n} = 1/(1-p)$ of Chapter 4 for the first, the flask with styrene for the second, with constant initiator.
:::

Take a sample at 1 percent, at 10, at 50, and measure the mean length each time. If the points start high and stay, single chains were made one by one. If they lie on the floor for a long time, all have grown together. One graph is enough to tell the two (@fig:rdc-two-histories).

Why does the blue line fall a little? The monomer gets less, so a radical takes up fewer units in its life. At half of the monomer a new chain is only half as long as the first ones. The old ones are still there, so the mean falls more slowly.

::: check chk:rdc-which-growth (Which growth?)
::: figure fig:rdc-check-growth {fig=m1-07-check-which-growth width=0.85}
Mean length against conversion for three samples. The curves are invented.
:::

1. Which of the three curves in @fig:rdc-check-growth is a step growth? Which is a chain growth with short lives?
2. The third one is a straight line through zero. Every chain is alive from the start to the end. How do they grow? (Chapter 10 has such chains.)
3. For which of the three do you find plenty of monomer *and* long chains at 20 percent?
:::
