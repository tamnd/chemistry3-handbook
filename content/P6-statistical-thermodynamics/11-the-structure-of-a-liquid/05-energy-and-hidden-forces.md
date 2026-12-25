---
title: Energy and hidden forces
---

You have the curve. What is it good for? It carries more than distances. If you also know the energy of a pair, it gives the energy of the whole liquid.

## The energy of a liquid {#sec:rdf-energy}

Ask one atom. In the shell at $r$ it has $4\pi r^2\rho\,g(r)\,\mathrm{d}r$ neighbours. With each of them it has the energy $u(r)$. Add up all shells. Then do it for all $N$ atoms, and *take half*, because each pair was counted from both ends.

::: law law:rdf-energy (The energy from the distances) {lean="none: a counting argument, one line of the text"}
If the energy of a liquid is a sum over its pairs, then the part that comes from the forces is
$$ U_\mathrm{pot} = \frac N2\int_0^\infty 4\pi r^2\rho\,g(r)\,u(r)\,\mathrm{d}r. $$ {#eq:rdf-energy}
:::

Look at the "if". Chapter 10 found that three atoms together are not always the sum of their pairs (@sec:vir-not-enough). So this law has a condition, and we can test how well it holds.

::: example ex:rdf-energy-argon (Argon, from the rings to the heat)
Take the measured $g(r)$ of argon at 85 K, and the pair curve of Chapter 10. The table has the sum over the shells, for one atom, divided by $k$.

| from, to in nm | 0 to 0.35 | 0.35 to 0.42 | 0.42 to 0.519 | 0.519 to 0.85 | beyond |
| --------------------- | -----: | -----: | -----: | -----: | -----: |
| neighbours | 0.8 | 6.6 | 4.7 | 42 | many |
| half of the energy in K | +42 | −325 | −168 | −178 | −60 |

Table: The energy of one argon atom in the liquid.

The sum is −690 K. For a mole this is $-690\times8.3145 = -5.74$ kJ/mol.

And measured? At 85 K the energy of the vapour is higher than the one of the liquid by 5.82 kJ/mol [@nistgas2026], or 700 K for an atom. The kinetic energy is the same in both. So the liquid lies 700 K under its atoms, and we computed 690.

*Look back.* The pair curve came from a gas on a balance. The distances came from neutrons. The heat came from a table of boiling. Three measurements that know nothing of each other agree within 2 %.
:::

::: figure fig:rdf-energy-shells {fig=p6-11-energy-from-shells width=1}
Top: the measured $g(r)$ of argon at 85 K and the pair curve. Bottom: what each distance gives to the energy of one atom. The first shell gives two thirds.
:::

Is this agreement as good as it looks? Not yet. Put the same pair curve into the model of Section 3, at the same density and 85 K. Its atoms settle where *this curve* wants them, and the sum is −756 K. That is 8 % too deep. At 100 K it is the same story: the model has −698 K, and the table has 632 K between liquid and vapour.

Why did the measured distances do better? The real atoms sit 0.012 nm nearer to each other than our curve allows. There the curve is already a steep wall, and the first column of the table pays for it with +42 K. *So two errors have nearly cancelled.* The size in our curve is too large, and the energy of all pairs together is too deep. The first error is one that a gas cannot show well (@sec:vir-fit-hides). In the second one three atoms together may have a part (@sec:vir-not-enough), and this sum cannot tell how large it is. A number that agrees is not yet a proof.

There is a quicker way, with the valley that has straight walls, $\varepsilon/k = 93$ K. Each neighbour in the valley gives 93 K, and each pair counts for two atoms.

::: example ex:rdf-neighbours-of-argon (Neighbours from a heat)
How many neighbours in the valley does an argon atom need, if all the heat of 700 K comes from them?

$700 = n\times93/2$, so $n = 15$. At the boiling point, 87.3 K, the heat of 6.51 kJ/mol [@gosman1969, page 19] is $(6510 - 726)/8.3145 = 696$ K, less the work $RT$ against the air. The answer is the same.

But the measured curve has only 12.2 atoms up to 0.522 nm, where this valley ends.

*Look back.* The estimate is too high by a quarter. The reason is the edge. A valley with a flat floor has nothing beyond its edge. The real pull goes on: in the last example a third of the energy comes from beyond the first shell. For a pencil and one line this is not bad.
:::

::: figure fig:rdf-in-the-well {fig=p6-11-neighbours-in-the-well width=0.9}
A slice of the model at 100 K, simulated. The ring is the end of the valley with straight walls, 0.522 nm from the atom in the middle.
:::

## When there is nobody else {#sec:rdf-thin}

Think of a gas so thin that a pair is far away from all others. Then nothing changes the chance of a distance, except the energy of the pair itself. The place counts $\mathrm{e}^{-u(r)/(kT)}$ in place of one. That is what $g(r)$ asks for.

::: law law:rdf-thin-gas (The thin gas) {lean="none: the limit of a ratio of two configurational integrals"}
When the density goes to zero,
$$ g(r) \to \mathrm{e}^{-u(r)/(kT)}. $$ {#eq:rdf-thin-gas}
:::

::: derivation der:rdf-thin-gas (All the others go away) {lean="none: the limit of a ratio of two configurational integrals"}
Hold two atoms at the distance $r$ and sum over the places of the $N - 2$ others. Every way has the factor $\mathrm{e}^{-u(r)/(kT)}$ of our pair. The rest is a sum in which the two atoms act on the others. In a large volume with few atoms nearly every way has all the others far off. So the rest is the same number for each $r$, and it goes out when we divide by the value for a far pair. What stays is the factor alone.
:::

The model of the gas shows it (@fig:rdf-thin-gas). At 150 K and 0.2 atoms in 1 nm³ the highest value should be $\mathrm{e}^{118/150} = 2.20$, at 0.39 nm. The highest value of the model is 2.20 too. From 0.38 nm on no point is farther than 0.03 from the line.

::: figure fig:rdf-thin-gas {fig=p6-11-thin-gas-gives-the-pair width=0.9}
Argon at 150 K, 0.2 atoms in 1 nm³, simulated (points), and the factor of the pair alone (line).
:::

Do you see the bridge? Chapter 10 had $f(r) = \mathrm{e}^{-u(r)/(kT)} - 1$ under its sum. In a thin gas this is $g(r) - 1$. *The second virial coefficient is a sum over the structure of a gas.*

## The curve that is not the pair {#sec:rdf-mean-force}

Now the other way round. In a thin gas you take the logarithm of $g(r)$ and you have the energy of the pair, $u(r) = -kT\ln g(r)$. Why not do this with the liquid?

You may do it. But what comes out is something else, and it has its own name.

::: definition def:rdf-mean-force (Potential of mean force) {lean="none: a definition, with nothing to prove"}
The **potential of mean force** is $w(r) = -kT\ln g(r)$. Its slope is the mean force on two molecules that are held at the distance $r$, while all the others move.
:::

::: example ex:rdf-peak-to-energy (A peak as an energy)
A peak has $g = 3$. How deep is the potential of mean force there?

$-\ln 3 = -1.10$. So it is 1.1 $kT$ deep. At 85 K this is 93 K times $k$. A valley with $g = 0.5$ is a hill of $+\ln 2 = 0.69$ $kT$.

*Look back.* Three times as often sounds like a strong order. As an energy it is hardly more than the heat.
:::

@fig:rdf-two-curves has both curves for argon at 85 K. They are not the same. Look at 0.519 nm. The pair still pulls there: its curve is at −39 K and goes up with the distance. But the potential of mean force has a *hill* there, at +48 K. And at 0.70 nm it has a second valley, where the pair has nothing.

::: figure fig:rdf-two-curves {fig=p6-11-two-curves-that-differ width=1}
Argon at 85 K. The pair curve of Chapter 10, and $-T\ln g(r)$ from the measured curve. Both are energies divided by $k$.
:::

Where does the hill come from? From the others. Two atoms at 0.519 nm have a gap between them that is too small for a third atom. The crowd hits them from outside, and nobody hits them from the gap. So they are pushed together. This is the third rod of Section 2 once more.

You can have such a push with no pull in the world. On the full line of Section 2 two rods touch 2.78 times as often as by chance. This is a valley of $\ln 2.78 = 1.02$ $kT$, made only by the other rods. In a tray it is easy to see (@fig:rdf-gap). *Between two large balls that are close there is a gap that the small ones cannot enter. They push from all other sides.* Cooks and painters know mixtures in which large grains come together in this way when small ones are added. P13 has more about it.

::: figure fig:rdf-gap {fig=p6-11-gap-in-a-tray width=1}
Two large balls among small ones, drawn. No ball pulls. The coloured room is closed to the middles of the small balls. When the two large ones meet, their closed rooms overlap, and the small balls get more room.
:::

So keep the two apart. $u(r)$ belongs to two molecules, and it does not know the temperature. $w(r)$ belongs to two molecules *in a crowd*. It changes with the density and with the temperature. It is an energy and an entropy in one, like $A$.

::: check chk:rdf-energy
1. @fig:rdf-two-curves again. At which distance do both curves say "pulled together", and at which only one of them?
2. The pull of a pair is made twice as strong, and $g(r)$ stays about the same. What happens to $U_\mathrm{pot}$?
3. Hard balls have no energy but that of their flight. Is $w(r)$ zero for them?
:::
