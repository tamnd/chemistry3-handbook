---
title: Lines That Run Side by Side
---

Now one partner after another, each with several cations of the family. That gives a heap of constants. Is there an order in the heap?

## Two models, and what each one foretells {#sec:may-two-models}

Go back to the question under "Predict". One partner is ten thousand times as fast with cation 1 as with cation 2. Before you look at data, let two people speak.

*The first one says:* a cation has its hunger, and that is a property of the cation. So the same factor must come out for each partner, ten thousand times and again ten thousand times. In a plot of $\lg k$ all partners then run *exactly parallel*. Calvin Ritchie proposed a rule of this kind in 1972 [@wikipedianucleophile2026].

*The second one says:* a quick partner takes everything and hardly looks. So the quicker the partner, the smaller the factor. In the plot, the high lines must be *flatter* than the low ones.

Do you see what would prove each of them wrong? Two lines with slopes that differ by more than their errors finish the first one. A high line that is as steep as a low one, or steeper, is bad for the second one.

::: figure fig:may-lines {fig=o3-10-side-by-side-lines width=1}
Five partners, with $\lg k$ against the cation. Calm cations stand at the left and hot ones at the right. Each line is drawn from the two numbers of the database, and the marks show the six cations of @fig:may-family.
:::

@fig:may-lines gives something to both of them. (Two of the partners are named here for the first time. Styrene is a liquid that catches fire, irritates the skin and may kill when it is swallowed and gets into the lungs. Propan-1-amine burns easily, eats the skin and is toxic on it [@pubchem2026]. Also here, we need the numbers only.) The lines rise together, so there is a hunger that belongs to the cation. But they do not all rise at the same pace. The slopes go from 0.56 to 0.95. If styrene gains a factor of ten thousand from one cation to another, propan-1-amine gains only about 230.

So is the second person right? The amine is the quickest of the five, and its line is the flattest. But look at the two lines at the bottom, and at styrene with 0.95 and (*Z*)-but-2-ene with 1.09 in the table below. The slopes of all these alkenes are near 1, and those of partners that give a *lone pair* are near 0.6. It looks as if the slope had to do with the kind of pair more than with the speed. We come back to this in Section 10.5.

## Three numbers {#sec:may-definitions}

Straight lines can be described with two numbers each. And each cation needs one number to get its place on the axis.

::: definition def:may-electrophilicity (Electrophilicity) {lean="none: a definition by measurement"}
The **electrophilicity** $E$ of a cation is its place on an axis that is common to all partners, chosen so that $\lg k$ is a straight line in $E$ for each partner. The cation with two methoxyphenyl groups has $E = 0$. The larger $E$, the hotter the cation.
:::

::: definition def:may-nucleophilicity (Nucleophilicity) {lean="none: a definition by measurement"}
The line of a partner in a given solvent at 20 °C has the slope $s_\mathrm{N}$, and it crosses $\lg k = 0$ at $E = -N$. The number $N$ is the **nucleophilicity** of the partner in this solvent.
:::

::: law law:may-equation (The equation of Mayr) {evidence=lab:may-two-numbers lean="none: a rule found by measurement"}
For a nucleophile and an electrophile, of which one or both react at a carbon atom, at 20 °C
$$ \lg k = s_\mathrm{N}\,(N + E). $$ {#eq:may}
Here $k$ is in L/(mol s). When the partner is the solvent itself, $k$ is in s⁻¹.
:::

This is the **Mayr equation**, also called the equation of Mayr and Patz after the paper of 1994 that proposed it [@mayrpatz1994]. $E$ is no energy here, although it has the letter. In this chapter it is always this pure number.

::: figure fig:may-n-and-s {fig=o3-10-what-n-and-s-are width=1}
What the two numbers of a partner are. $N$ says where the line crosses zero, so it says with which cations the partner just begins to react at one litre per mole and second. $s_\mathrm{N}$ says how steeply it goes on from there.
:::

Why $N + E$, and not the height of the line at $E = 0$, as in most equations of this kind? Look at @fig:may-n-and-s. The height at zero may lie far from everything that one can measure. The amine would be read off at $\lg k = 7.5$, and a slow partner deep below the floor. The crossing at $\lg k = 0$ is a place where a rate is easy to measure. So $N$ stays near to the data [@mayr2012].

Who decided that the zero is just there? Somebody had to. The cation with two methoxyphenyl groups was given $E = 0$, and one simple alkene was given the slope 1 [@wikipedianucleophile2026]. All other numbers follow from the rates.

| Partner | In | $N$ | $s_\mathrm{N}$ |
| ------------------------ | ------------------------ | ------------ | ------------ |
| (*Z*)-but-2-ene | dichloromethane | −2.44 | 1.09 |
| styrene | dichloromethane | 0.78 | 0.95 |
| methylenecyclopentane | dichloromethane | 2.82 | 0.90 |
| water | water | 5.20 | 0.89 |
| 80 % ethanol | itself | 6.68 | 0.85 |
| chloride ion | 80 % ethanol | 13.00 | 0.60 |
| propan-1-amine | water | 13.33 | 0.56 |

All numbers are from the database of the group in Munich, at 20 °C [@mayrdatabase2026]. "80 % ethanol" is made of 80 parts of ethanol by volume and 20 parts of water, measured before they are mixed. (*Z*)-But-2-ene is a gas that catches fire extremely easily, ethanol catches fire easily, and dichloromethane is suspected of causing cancer [@pubchem2026]. Methylenecyclopentane catches fire easily too, and it may kill when it is swallowed and gets into the lungs [@nextsds2026].

## How a short ruler becomes a long one {#sec:may-chain}

One thing should bother you. In @fig:may-lines styrene has a constant with the calmest cation, $3 \times 10^{-5}$. Another partner has one with the hottest, beyond $10^{9}$. No machine measures both. And no partner can be measured with *all* cations: the hot ones are gone before the partner comes, and the calm ones wait for years.

You know a way out from Chapter 4, where a chain of dyes carried a scale far away from the pH. Here it is again.

::: figure fig:may-chain {fig=o3-10-chain-of-overlaps width=1}
A model of the chain. Each partner can be measured with some cations only. Because neighbours share cations, the short pieces fit together into one scale.
:::

A weak partner is measured with hot cations and a strong one with calm cations. In the middle they share some. The shared cations fix how the two pieces lie to each other. Then all numbers, those of all cations and all partners, are fitted at the same time, so that the sum of the misses is as small as possible. With such *reference* cations the group covers 32 powers of ten. In the words of its paper, that is from billionths of a second to $10^{15}$ years [@mayr2012].

## Two runs for a new partner {#sec:may-new-partner}

The cations have their numbers now. So a new partner costs little. How many runs does it need?

::: derivation der:may-two-runs (N and slope from two constants) {lean="none: two linear equations"}
Let a partner have the constants $k_1$ and $k_2$ with cations $E_1$ and $E_2$. Write @eq:may twice:
$$ \lg k_1 = s_\mathrm{N}(N + E_1), \qquad \lg k_2 = s_\mathrm{N}(N + E_2). $$
Subtract, and $N$ is gone:
$$ s_\mathrm{N} = \frac{\lg k_1 - \lg k_2}{E_1 - E_2}. $$ {#eq:may-s}
Put this back into the first line:
$$ N = \frac{\lg k_1}{s_\mathrm{N}} - E_1. $$ {#eq:may-n}
Two runs are enough for the two numbers. They are not enough to see whether the line is straight.
:::

::: example ex:may-new-partner (Two runs with a pyridine)
*4-(Dimethylamino)pyridine, DMAP for short, is fatal in contact with skin and toxic when swallowed [@pubchem2026]. We need two of its measured rates only. In acetonitrile, a liquid that catches fire easily and is harmful to breathe or swallow, it has $\lg k = 6.16$ with a cation of $E = -5.53$ and $\lg k = 3.77$ with one of $E = -9.45$ [@mayr2012]. What are its numbers?*

*Solution.* From @eq:may-s, $s_\mathrm{N} = (6.16 - 3.77)/(9.45 - 5.53) = 2.39/3.92 = 0.61$. From @eq:may-n, $N = 6.16/0.61 + 5.53 = 15.6$.

*Check.* The database has 0.62 and 15.51, from more runs [@mayrdatabase2026]. The second way is to foretell a third constant. For $E = -7.02$ our numbers give $\lg k = 0.61 \times 8.6 = 5.2$. The picture of the paper shows 5.39. That is a factor of 1.4 and nothing to be ashamed of.
:::

::: figure fig:may-two-runs {fig=o3-10-two-runs-one-partner width=1}
Two runs, one line, and what the line does not know. If each $\lg k$ may be off by 0.1, all lines in the grey fan are allowed. Between the two points the fan is narrow, and outside it opens.
:::

@fig:may-two-runs has the advice for the laboratory in it. Take two cations that lie far apart. And if you can, take a third one, for the only question that two points never answer: is it a line?

In the lab on paper of this chapter you do the same with seven measured constants (@lab:may-two-numbers).

::: figure fig:may-check-place {fig=o3-10-check-place-a-partner width=1}
A model partner with two runs, for @chk:may-place.
:::

::: check chk:may-place
1. Read the two points in @fig:may-check-place. What are $s_\mathrm{N}$ and $N$ of this partner?
2. What does the line say for the cation with $E = -4.72$?
3. Someone measures only one constant and takes $s_\mathrm{N} = 0.6$ from similar partners. For which new cations is that good enough?
4. Two partners have the same $N$ but different slopes. With which cation are they equally fast?
:::
