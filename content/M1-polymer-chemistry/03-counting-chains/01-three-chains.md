---
title: Three Chains
---

## Two honest answers {#sec:avg-two-honest-answers}

Take the smallest crowd that can teach us something: three chains on a table (@fig:avg-three-chains). Two of them have a molar mass of 10 kg/mol. The third has 40 kg/mol, four times as much.

::: figure fig:avg-three-chains {fig=m1-03-three-chains-on-a-table width=0.95}
The smallest crowd: two short chains and a long one. Each bead stands for the same mass of 5 kg/mol. Drawn, not to scale.
:::

What is the mean? Nobody would call this a hard question. Add up and divide by three: $(10 + 10 + 40)/3 = 20$. The mean is 20 kg/mol. (No chain on the table has this length, but means often behave so.)

Now ask in another way. Look at the beads and not at the chains. There are twelve beads. Put your finger on one of them without looking. In what kind of chain does it sit? Eight of the twelve beads are in the long chain. So a bead that is picked by chance has two chances in three to be in a chain of 40, and one in three to be in a chain of 10. In the mean it sits in a chain of $\tfrac{8}{12}\cdot 40 + \tfrac{4}{12}\cdot 10 = 30$.

Twenty or thirty? The chains say 20 and the beads say 30, and nobody has lied (@fig:avg-ask). We asked two different crowds. In the first each *chain* had one voice. In the second each *gram* had one voice, and the long chain has more grams.

::: figure fig:avg-ask {fig=m1-03-ask-the-chains-ask-the-grams width=1}
Who has a voice? On the left each chain speaks once. On the right each bead speaks once, and it tells the length of the chain in which it sits.
:::

You know this from daily life. Ask the bus company how full its buses are, and it says: thirty people in the mean. Ask the passengers, and they say: it was packed. In a full bus there are many people to complain, and in an empty bus there is nobody. The company counts buses, and the passengers count passengers.

## The two averages get names {#sec:avg-two-names}

Let $N_i$ be the number of chains that have the molar mass $M_i$. Together these chains have a mass that goes like $N_i M_i$.

::: definition def:avg-number-average (Number average) {lean="none: a definition of a mean; the Lean statement on both averages belongs to a later pass"}
The **number-average molar mass** is the total mass divided by the total number of chains, or better, by their amount of substance:

$$ M_\mathrm{n} = \frac{\sum_i N_i M_i}{\sum_i N_i} . $$ {#eq:avg-mn}

Each chain has one voice.
:::

::: definition def:avg-mass-average (Mass average) {lean="none: a definition of a mean; the Lean statement on both averages belongs to a later pass"}
The **mass-average molar mass** gives each chain a voice in proportion to its mass:

$$ M_\mathrm{w} = \frac{\sum_i N_i M_i^2}{\sum_i N_i M_i} . $$ {#eq:avg-mw}

Each gram has one voice.
:::

The square in @eq:avg-mw looks strange, and it is the bus story again. One factor $M_i$ is the answer that a gram gives. The other says how many grams give this answer.

The small w comes from *weight*. Older books, and many new papers, say "weight average". What they mean is this mass average.

Often you do not know the numbers of the chains. You know which share $w_i$ of the *mass* belongs to each sort. The amount of chains in a gram of sort $i$ is $1/M_i$, so the two formulas get a second face:

$$ M_\mathrm{w} = \sum_i w_i M_i , \qquad \frac{1}{M_\mathrm{n}} = \sum_i \frac{w_i}{M_i} . $$ {#eq:avg-from-shares}

The first is a plain mean. The second is a mean of the inverses. You will need this pair all the time, because most instruments give shares of the mass.

::: example ex:avg-three-chains (Three chains, by hand)
The table has two chains of 10 kg/mol and one of 40 kg/mol.

*By number.* $M_\mathrm{n} = (2 \times \qty{10}{kg/mol} + \qty{40}{kg/mol})/3 = \qty{20}{kg/mol}$.

*By mass.* The squares are 100, 100 and 1600, and their sum is 1800. The sum of the masses is 60. So $M_\mathrm{w} = 1800/60 = 30$ in kg/mol.

*By the other way round.* The long chain has 40 of the 60, so its share of the mass is $w = 2/3$. Then $1/M_\mathrm{n} = \tfrac13/10 + \tfrac23/40 = 0.0333 + 0.0167 = 0.050$, and $M_\mathrm{n}$ is 20 again. Two ways to the same number are a cheap test. Use it.
:::

There is a picture for the two averages. Put the chains as small weights on a ruler, each at the place of its molar mass, and look for the point where the ruler balances (@fig:avg-seesaw). When all weights are equal, it balances at $M_\mathrm{n}$. When each weight is as heavy as its chain, the balance point runs to the right, to $M_\mathrm{w}$.

::: figure fig:avg-seesaw {fig=m1-03-seesaw-of-two-averages width=0.95}
The ruler balances at 20 when each chain counts the same, and at 30 when each chain counts with its mass.
:::

::: check chk:avg-two-averages
Four chains lie on the table: 10, 10, 10 and 50 kg/mol (@fig:avg-check-two-averages).

1. What are the two averages?
2. You cut the chain of 50 into five equal pieces. Which average changes more?
3. A friend says: "Your sample has a molar mass of 20." What do you ask back?
:::

::: figure fig:avg-check-two-averages {fig=m1-03-check-two-averages width=0.9}
A table for the check. Fill the empty fields first, then divide the sums.
:::

## The mixture of the beginning {#sec:avg-mixing}

Now to your guess. Ten grams of short chains and ten grams of long ones: is the mean 55,000 g/mol?

::: example ex:avg-mix-of-two (Ten grams and ten grams)
The two kinds have $M_1 = \qty{10000}{g/mol}$ and $M_2 = \qty{100000}{g/mol}$, and each has half of the mass.

*Count the chains.* The short ones are $10/10{,}000 = 0.0010$ mol. The long ones are $10/100{,}000 = 0.0001$ mol. For each long chain there are ten short ones!

*By number.* 20 g are spread over 0.0011 mol, so $M_\mathrm{n} = 20/0.0011 = 18{,}180$ g/mol.

*By mass.* $M_\mathrm{w} = 0.5\,M_1 + 0.5\,M_2 = \qty{55000}{g/mol}$.
:::

So the 55,000 was not a wrong number. It was the answer of the grams, and the question was about the chains. A chain that you pull out of this mixture is short in ten cases out of eleven. The mean length of a chain is therefore near the short end.

The two samples follow two different rules when you pour them together.

::: proposition prop:avg-mix (Mixing two samples) {lean="none: it follows in one line from the definitions of the two averages"}
Let two samples of the same polymer be mixed, with the shares $w_\mathrm{A}$ and $w_\mathrm{B}$ of the mass. Then the mass averages add with the masses, and the *inverses* of the number averages add with the masses:

$$ M_\mathrm{w} = w_\mathrm{A} M_\mathrm{w,A} + w_\mathrm{B} M_\mathrm{w,B} , \qquad \frac{1}{M_\mathrm{n}} = \frac{w_\mathrm{A}}{M_\mathrm{n,A}} + \frac{w_\mathrm{B}}{M_\mathrm{n,B}} . $$ {#eq:avg-mix}
:::

The reason is short. A gram keeps its chain when it is poured, so the answers of the grams are added. And the number of chains in the flask is the sum of the two numbers, which is what the second formula says.

Play with it in @fig:avg-mix-moves. Start with long chains only and add a few short ones. Which average drops first? Write down your guess before you move anything.

::: figure fig:avg-mix-moves {fig=m1-03-mix-two-samples interactive=mix-two-samples width=0.95}
Both averages of a mixture of chains of 10,000 and of 100,000 g/mol, computed. The number average falls steeply at the first few percent of short chains. The mass average walks down on a straight line.
:::

With 10 percent of the mass in short chains the mass average has lost 9 percent and stands at 91,000. The number average has lost nearly half, and it stands at 52,600. Keep this in mind for @sec:avg-dirt.

## How wide is the crowd? {#sec:avg-how-wide}

If all chains had one length, the chains and the grams would give the same answer. So the distance between the two answers tells how mixed the crowd is.

::: definition def:avg-dispersity (Dispersity) {lean="none: a definition of a ratio, with nothing to prove"}
The **dispersity** of a sample is the ratio of the two averages:

$$ \text{Đ} = \frac{M_\mathrm{w}}{M_\mathrm{n}} . $$ {#eq:avg-dispersity}
:::

The sign is a D with a stroke. You will also meet the old name "polydispersity index", PDI. The union of the chemists asked in 2009 to drop it, because a word that says "many" and "spread" says the same thing twice [@wikipediadispersity2026]. A sample in which all chains are equal has $\text{Đ} = 1$ and is called *uniform*. The proteins in your cells are of this kind: a cell builds each copy of one protein with the same number of units. No plastic is like that. The bottle of the beginning has $\text{Đ} = 53{,}070/18{,}310 = 2.90$.

What does 2.90 mean? A ratio is hard to feel. A scatter is easier, and the two are the same thing in different clothes.

::: derivation der:avg-dispersity-is-scatter (The dispersity is a scatter) {lean="none: a candidate for a later pass; the statement is that the mean of the square is the square of the mean plus the variance"}
Give each chain one voice. The mean of $M$ is $M_\mathrm{n}$. Let $\sigma$ be the standard deviation of $M$ over the chains.

The mean of the squares is always the square of the mean plus the square of the standard deviation. For our chains:

$$ \frac{\sum N_i M_i^2}{\sum N_i} = M_\mathrm{n}^2 + \sigma^2 . $$

The left side is also $M_\mathrm{w} M_\mathrm{n}$: multiply @eq:avg-mw by @eq:avg-mn, and the sum $\sum N_i M_i$ cancels. So $M_\mathrm{w} M_\mathrm{n} = M_\mathrm{n}^2 + \sigma^2$. Divide by $M_\mathrm{n}^2$:

$$ \text{Đ} - 1 = \left(\frac{\sigma}{M_\mathrm{n}}\right)^{2} . $$ {#eq:avg-scatter}
:::

Look at the right side. It is a square, so it is never negative. *The dispersity is never below 1*, and it is 1 only when no chain differs from the others. This also settles the promise of the beginning: the mass average is never the smaller one.

::: example ex:avg-scatter-of-1475 (What 2.90 means)
For the bottle of the beginning, $\sigma/M_\mathrm{n} = \sqrt{2.90 - 1} = 1.38$. The scatter of the chains is 1.38 times their mean. With a mean of 18,310 g/mol the scatter is about 25,000 g/mol.

Is this possible? The scatter is larger than the mean, and no chain can be shorter than nothing. It is possible, because the crowd is not even on both sides. Most chains are short, and a few are enormous.
:::

@fig:avg-width shows four crowds with the same number average. At 1.1 the chains are nearly alike. At 2 the crowd is so wide that no length stands out. You will meet the 2 again: Chapter 5 shows that blind chance gives it.

::: figure fig:avg-width {fig=m1-03-dispersity-as-width width=1}
Four crowds with the same number average of 20,000 g/mol and the dispersities 1.0, 1.1, 2 and 2.9. The curves show how many chains there are of each length. They are computed from a simple formula and stand for no real sample.
:::

::: check chk:avg-can-it-be-0-9
Three people report a dispersity (@fig:avg-check-can-it-be). Which report do you believe, and what do you ask the others?
:::

::: figure fig:avg-check-can-it-be {fig=m1-03-check-can-it-be-0-9 width=0.95}
Three claims. The numbers of the second are real: they come from a table of 1972.
:::
