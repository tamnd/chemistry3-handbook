---
title: Milk That Sets
---

In the evening the milk runs like water. In the morning a spoon can stand in it. Nobody has thickened it with starch, and no water has gone. How can an acid turn a litre of liquid into something that you can cut?

## A night in the dairy {#sec:mbc-night-in-the-dairy}

A dairy does not wait for luck. It heats the milk first and lets it cool until it is warm, and then it adds bacteria on purpose. For yoghurt there are two kinds, *Lactobacillus bulgaricus* and *Streptococcus thermophilus* [@wikipediayoghurt2026].

::: definition def:mbc-starter (Starter culture) {lean="none: a definition"}
A **starter culture** is a known group of living microbes that is added to a food in great number, so that these microbes do the work and not some others.
:::

The heating has two reasons. It kills microbes that nobody wants, and it changes the coat of the casein balls (@sec:egg-heated-milk). The great number has a reason too. The first group that is large makes the acid, and in the acid the others grow slowly or not at all.

But acid is not a wall. Some harmful bacteria can stand it, and they have made people ill. Heat before and acid after are both needed, and one of them cannot replace the other [@wikipediayoghurt2026]. This is one reason why nobody makes yoghurt for this chapter.

Milk of cows holds about 4.8 % of lactose [@wikipedialactose2026]. Milk is not always the same. This chapter computes with 47 g in a litre, which is a little on the low side. The bacteria take it in, cut it with water into glucose and galactose, and make lactic acid:

$$ \ce{C12H22O11 + H2O -> 4 C3H6O3} $$ {#eq:mbc-lactose}

::: figure fig:mbc-ph-of-setting-milk {fig=e3-12-ph-of-setting-milk interactive=ph-of-setting-milk width=1}
The pH of milk with a starter culture, against the time. The filled dots are three published points for the milk of sheep [@carboni2026]. The line is a model: a smooth curve that we drew through them. In the grey band the milk sets. The circle at the right shows how much of the lactic acid is not split into ions at four hours. In the moving version you choose the time.
:::

Read @fig:mbc-ph-of-setting-milk from the left. For the first hour hardly anything happens. The bacteria are few, and they have to grow. Then the pH falls fast. In the measurement it was at the most 0.02 in each minute [@carboni2026]. The drawn line knows only three points and is less steep. After about five hours the curve bends and gets flat. The bacteria are now sitting in their own acid, and it slows them down.

The hours depend on the milk, the bacteria and the warmth. In another laboratory the milk of cows took 6 hours and 20 minutes to pH 4.6 at 42 °C, and the first curd was found after 2 hours and 47 minutes [@karwacka2024].

## How much sugar is gone? {#sec:mbc-how-much-acid}

Here is the answer to the question of the start.

::: example ex:mbc-yoghurt (The sugar that became acid)
*A litre of milk holds 47 g of lactose, 342.3 g/mol. How much lactic acid, 90.08 g/mol, could it give? Yoghurt holds about 1 % of lactic acid, or 10 g in a litre. Which share of the lactose is this?*

47 g is $47/342.3 = \qty{0.137}{mol}$. By @eq:mbc-lactose it could give four times as much, 0.549 mol of lactic acid, and that is

$$ \qty{0.549}{} \times \qty{90.08}{} = \qty{49.5}{g}. $$

The yoghurt holds 10 g. The share is $10/49.5 = 0.20$, a fifth.

*Check.* 49.5 g is more than 47 g. The difference is the water that cut the lactose: $0.137 \times 18.0 = \qty{2.5}{g}$.
:::

One percent is a round number and a little high. Two yoghurts of one study had 0.74 % and 0.87 % [@wajs2023].

And there is a second correction. A fifth is right if the bacteria use both halves of the lactose. Some of them do not. A strain of *Streptococcus thermophilus* gave much lactic acid and used the galactose only in part [@lugli2025]. If the galactose is left over, twice as much lactose must be cut for the same acid, two fifths. A measurement lies between the two: in the milk of sheep 28 % of the lactose was gone [@carboni2026].

So "all" is wrong, and "a half" is still too much. Most of the sugar of the milk is still in the yoghurt. It tastes less sweet because it is sour. The work stops long before the sugar is used up, and what stops it is the acid.

## Milk holds the pH up {#sec:mbc-milk-holds-ph}

One percent of lactic acid in pure water would be a much more acid drink than yoghurt.

::: example ex:mbc-milk-is-a-buffer (The same acid in water and in milk)
*Lactic acid has $\mathrm{p}K_\mathrm{a} = 3.86$ [@pubchem2026]. Which pH has 10 g of it in a litre of pure water? Yoghurt with this amount has a pH of about 4.5. Which share of the acid is unsplit at pH 4.6?*

10 g/L is $c = 10/90.08 = \qty{0.111}{mol/L}$. For a weak acid in water @eq:pro-short gives

$$ \mathrm{pH} \approx \tfrac12(\mathrm{p}K_\mathrm{a} - \lg c) = \tfrac12(\qty{3.86}{} + \qty{0.95}{}) = \qty{2.4}{} . $$

For the share that is unsplit take the equation of the buffer, @eq:buf-ratio, and solve it for the acid:

$$ \text{unsplit share} = \frac{1}{1 + 10^{\,\mathrm{pH} - \mathrm{p}K_\mathrm{a}}} . $$ {#eq:mbc-unsplit}

At pH 4.6 this is $1/(1 + 10^{0.74}) = 1/6.5 = 0.15$.

*Check.* At $\mathrm{pH} = \mathrm{p}K_\mathrm{a}$ the formula gives $1/2$, as it must. At pH 4.6 the pH is higher, so less than a half is unsplit.
:::

Where does the H⁺ go? At pH 4.5 about 81 % of the acid is split. That sets 0.09 mol/L of H⁺ free, and only 0.00003 mol/L is found in the liquid. The milk has caught all the rest. Its phosphate, its citrate and the side groups of its casein take it. Milk is a buffer.

::: figure fig:mbc-buffer {fig=e3-12-buffer-of-milk width=1}
The pH against the lactic acid that was made. The line for water is computed. The line for milk is a model: we let the milk take the same amount of H⁺ on each step of pH, and we set this amount so that 10 g/L leads to pH 4.5. An open curve for real milk was not found.
:::

This has a use for the bacteria, and none of them knows it. In pure water their first gram of acid would stop them. In milk they can go on for hours. The buffer of the milk decides how much sugar is gone at the end.

## The ball loses its push {#sec:mbc-loses-its-hair}

Now the thickness. Casein swims in the milk in balls, and each ball has a coat of loose chain ends with minus charges (@def:egg-casein-micelle). The coats push each other away.

::: figure fig:mbc-loses-hair {fig=e3-12-casein-loses-its-hair width=1}
Casein balls at three pH values. Left, fresh milk: minus charges on the coat, and the balls push each other off. In the middle, the charge gets small and the coat falls flat. Right, at pH 4.6: no charge in total, and the balls hold on to each other in a net. Drawn as an idea, not to scale.
:::

The H⁺ of the acid sits down on the minus groups. At pH 4.6 casein has as many plus as minus charges [@wikipediacasein2026]. Then nothing pushes any more. The balls stick, one to the next, in chains and at last in one net through the whole jar. The water has not gone. It is caught in the net, as in a sponge with holes too small to see.

The net does not wait for exactly 4.6. Milk that was heated for ten minutes at 80 °C began to set at pH 5.13, and unheated milk at pH 4.66 [@ahmadi2024]. That is the grey band in @fig:mbc-ph-of-setting-milk.

And it needs peace. The same acid that is poured in at once gives lumps, because it is there before the balls can order themselves. Bacteria make it slowly and in every drop of the milk at the same time.

## Two roads to a cheese {#sec:mbc-two-roads}

A jelly of milk is not yet a cheese. For cheese the net has to pull together and let the water go, and the net can be made in two ways.

::: figure fig:mbc-acid-or-enzyme {fig=e3-12-acid-or-enzyme width=1}
Two roads from milk to cheese. Above, the acid of the bacteria takes the charge away, and the curd is soft. Below, an enzyme cuts the coat off, the pH stays high, calcium stays in the balls, and the curd is firm.
:::

Fresh cheese goes the way of the acid, as yoghurt does. Most hard cheeses go the way of an enzyme, chymosin. It cuts the coat off, and the milk sets at a pH of about 6.6 [@wikipediarennet2026; @salvador2022]. @sec:egg-two-roads has both roads in detail.

You may think that the second road needs no microbes. It does. A starter culture is added there too, and it goes on making acid in the curd. The lactose that is left in the young cheese becomes lactic acid, and the pH falls to about 5.

## Holes from the second shift {#sec:mbc-holes}

Some cheeses have holes. In these cheeses a second group of bacteria works after the first one. It cannot be seen in the first days. It lives on what the first group threw out, on lactate:

$$ \ce{3 C3H6O3 -> 2 C3H6O2 + C2H4O2 + CO2 + H2O} $$ {#eq:mbc-holes}

Three lactic acids become two propionic acids, one acetic acid, one carbon dioxide and one water. The worker is *Propionibacterium freudenreichii* [@wikipediapropionibacterium2026].

::: figure fig:mbc-holes {fig=e3-12-holes-in-cheese width=1}
How a hole gets into a cheese. The first bacteria make lactate. The second ones turn lactate into two other acids and a gas. The gas moves through the firm paste to a weak place and blows a bubble there.
:::

The two acids give the cheese its nutty smell. The gas gives the holes. 5 g of lactic acid are 0.0555 mol, and a third of that is 0.0185 mol of $\ce{CO2}$, nearly half a litre of gas. Most of it stays dissolved or leaves through the rind, and a small part blows the holes.

Why are there a few large holes, and not a million small ones? A bubble needs a place to begin. In this century it was found that specks of hay dust from the stable do this job. Where the holes became few, a powder of hay in the milk brings them back. And for a long time holes were a fault that the makers tried to avoid [@wikipediaemmental2026].

In one study of such a cheese the pH went from 5.09 on the first day up to about 5.4 after 48 days [@gagnaire2022]. A cheese can get less sour while it ages. The strongest of the acids, lactic acid, is being eaten.

::: check chk:mbc-same-milk
@fig:mbc-check-milk shows three foods from one milk.

1. Which of them was set by acid, and which by an enzyme?
2. In which of them did a second group of bacteria work?
3. One of them has a pH of 4.4, one of 5.4. Which is which?
4. Somebody says: "The holes come from air that was stirred in." Name one fact against it.
:::

::: figure fig:mbc-check-milk {fig=e3-12-check-same-milk width=1}
Three foods from the same milk: a jar that was set by its own acid, a piece of firm cheese, and a piece with holes.
:::

**Look back.** Bacteria turn about a fifth of the lactose into lactic acid, and their own acid stops them. Milk is a buffer and holds the pH near 4.5. There casein has no charge in total, and the balls join to a net. Cheese can take the same road or let an enzyme cut the coat off. In the next section the food is a bean, and it has almost no sugar that a cell could take in.
