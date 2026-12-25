---
title: Salt and small clusters
---

The solvent is a crowd that nobody chose one by one. In this section we do choose. First we add a few ions to the crowd, and then we take nearly all of the crowd away.

## Three things that a salt can do {#sec:ipr-three-salts}

**It makes the liquid more polar.** RX has no charge, and the pass as a whole has none. By the law of Brønsted and Bjerrum the line should be flat (@law:cro-salt). But the pass has two ends, one plus and one minus. The ions of a salt drift to the ends that pull them (@fig:ipr-salt-more-polar). So the pass becomes a little lower. The rate rises gently, in a straight line, and it does so with each salt.

::: figure fig:ipr-salt-more-polar {fig=o3-11-salt-makes-the-liquid-more-polar width=1}
The ions of a salt round a pass with two charged ends. The picture shows a moment. The ions come and go.
:::

**It takes the cation home.** If the salt has the anion that has left, it can brake the reaction. This is the common ion of Chapter 5 (@def:hid-common-ion). It works on *free* cations.

**It catches the separated pair.** This third effect needs a pair, and so it is the interesting one. Think it through before you see a curve. A separated pair has solvent between its ions. If an ion Z⁻ of the salt slips in, the old partner cannot come back any more (@fig:ipr-trap-between-two-ions). The pair with Z⁻ does not lead back to RX. It leads on to the product.

::: figure fig:ipr-trap-between-two-ions {fig=o3-11-trap-between-two-ions width=1}
A separated pair meets an ion pair of the salt. The anions change places, and the way back to RX is closed.
:::

What must the curve look like? With no salt a part $p$ of the separated pairs goes on. With enough salt each of them goes on. So the rate rises steeply at first, and then this gain is used up. After that only the gentle rise is left, the one of each salt. *Steep, then gentle:* that is the prediction.

::: derivation der:ipr-special-salt (The steep beginning) {lean="none: three ways out of one pair, all steps on the page"}
*One.* The separated pair has three ways: back with $r$, on with $o$, and into the trap with $q[\mathrm{S}]$, where S is the salt. The steady state is the same as in @der:hid-brake.

*Two.* The share that does not go back is
$$ \frac{o + q[\mathrm{S}]}{r + o + q[\mathrm{S}]} = \frac{p\,h + [\mathrm{S}]}{h + [\mathrm{S}]}, \qquad p = \frac{o}{r+o}, \quad h = \frac{r+o}{q}. $$ {#eq:ipr-special}

*Three.* Test the ends. Without salt the share is $p$. With much salt it is 1. Halfway between $p$ and 1 you are at $[\mathrm{S}] = h$.

*Four.* So the largest gain is $1/p$, and it tells you how many separated pairs used to go home.
:::

::: figure fig:ipr-three-salts-three-curves {fig=o3-11-three-salts-three-curves width=1}
Model. The rate, divided by the rate without salt, for three salts. Z takes no part except by its charge. The common ion brakes. The trap has a steep beginning, with $p$ = 0.5 and $h$ = 0.004 mol/L.
:::

Chemists have such curves in their papers under the names normal salt effect, common ion rate depression and special salt effect. We saw only the titles of these papers of the 1950s, and no numbers of theirs stand here. So @fig:ipr-three-salts-three-curves is a model with all that this means: it shows what you would look for.

There is a beautiful trick in the third curve. A salt that catches separated pairs takes out *one* of the ways home. If the rate of the product rises, and still stays lower than the rate at which the turning fades, a second way home must be left. Then the contact pair is the one that closes. So a salt can count the stops.

## A crowd of one {#sec:ipr-clusters}

How many solvent molecules make a solvent? One can ask this in a machine. In a gas at low pressure an ion flies with zero, one, two or three water molecules on it, and it meets a halide.

What do you foretell for hydroxide and a halide? The charge spreads on the way to the pass. By @law:ipr-charge-types water should slow the step. With one molecule of water on the hydroxide the reaction with iodomethane is about 1.6 times slower than with none [@xie2015]. (Iodomethane is a poison when it is breathed in or swallowed [@pubchemiodomethane2026]. The amounts in such a beam are tiny, and they stay in the machine.)

The direction is right, and the effect is small. What do more molecules do? A computation for bromoethane goes on to three [@fu2025]. Bromoethane is harmful, too, and suspected of causing cancer [@pubchembromoethane2026].

::: figure fig:ipr-cluster-by-cluster {fig=o3-11-cluster-by-cluster width=1}
Hydroxide with one, two and three water molecules, and in smooth water, on its way to bromoethane. The energies of the loose complex and of the pass are computed [@fu2025]. Zero is the energy of the two partners far apart.
:::

| Water on the hydroxide | Loose complex, kJ/mol | Pass, kJ/mol |
| --- | --- | --- |
| 1 | −60 | −47 |
| 2 | −49 | −21 |
| 3 | −36 | +14 |
| smooth water all round | 0 | +28 |

Read the last column from top to bottom. With one molecule of water the pass lies far *below* the start. The partners fall towards each other, and the pass is hardly a hindrance. Each further molecule lifts it by 26 and 35 kJ/mol. With the third one the pass is above the start for the first time, and the reaction has an ordinary climb.

So the solvent is not a background that is either there or not. It comes molecule by molecule, and the first few do most of the work. This is computed and not measured, and each program has its own errors of some kJ/mol. But no error of that size hides a rise of 61.

::: check chk:salt-and-small-clusters
1. @fig:ipr-check-three-curves has the rates of one compound with three salts, K, L and M. Name the effect of each.
2. For curve M read the largest gain. Which share of the separated pairs went home without salt?
3. Why must you test the common ion against another salt and not against nothing?
4. What does the third water molecule do to the pass in @fig:ipr-cluster-by-cluster? Why does it lift the pass more than the loose complex?
:::

::: figure fig:ipr-check-three-curves {fig=o3-11-check-three-curves width=1}
For check questions 1 and 2. The rate, divided by the rate without salt, for three salts. Model.
:::
