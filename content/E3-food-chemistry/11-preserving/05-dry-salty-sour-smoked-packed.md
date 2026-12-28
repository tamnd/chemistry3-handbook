---
title: Dry, Salty, Sour, Smoked, Packed
---

People kept food long before anybody knew a microbe. They dried fish on a line, put cabbage in brine, hung ham in the smoke and boiled fruit with sugar. Each of these old arts puts one thing in the way of the guests. What is it each time?

## Three ladders {#sec:hur-ladders}

Microbes have limits. A food office in the United States has put them together for the most dangerous bacteria: the lowest water activity, the lowest pH and the lowest temperature at which each one was seen to grow [@fdapathogen2011].

::: figure fig:hur-ladder {fig=e3-11-ladder-of-limits width=1}
Three ladders for six bacteria: the lowest value at which growth was seen, one condition at a time [@fdapathogen2011]. The office calls them extreme limits. They replace no rule.
:::

Here is the first half of the answer to the opening question. *There is no hurdle that stops all of them.* *Staphylococcus aureus* is the champion in dry places. It grew at a water activity of 0.83. *Salmonella* is the champion in sour places, down to pH 3.7. *Listeria* is the champion in the cold. Each one is weak where another one is strong.

::: figure fig:hur-map {fig=e3-11-map-of-food width=1 interactive=map-of-food}
Five foods on a map of water activity and pH, and the corners of five bacteria. A bacterium can grow to the right of its corner and further up. Slide the water activity, the pH and the temperature, and see who is still in the game. Foods from [@marquezgonzalez2022; @buhler2026; @prisacaru2025; @wikipediahoney2026; @wikipediamilk2026] and Chapter 1.
:::

The curd of the last sections lies at 0.98 and pH 5.7. Four of the five bacteria can grow in it, so it needs heat or cold. The jam and the honey lie outside of every corner. But look out for the wrong reading of such a map. A food outside of a corner is a place where this bacterium does not *grow*. It can still be there and wait. And moulds and yeasts are not on this map at all. They go on where bacteria stop, down to about 0.80 and further (@sec:jam-limits).

*Drying* and *salting* and *sugar* all do the same thing. They lower the water activity. Chapter 1 has the numbers and the reason.

## An acid that gets in {#sec:hur-acid}

Sourness has two parts, and only one of them is the pH. Some acids stop microbes at a pH at which others do nothing. Why?

A weak acid stands in water in two forms. One form still has its proton: HA. It has no charge, and it can pass through the oily wall of a cell. The other form has lost it: $\ce{A^-}$. It has a charge, and the wall holds it off.

::: figure fig:hur-acid-wall {fig=e3-11-acid-through-the-wall width=1}
The whole acid passes the wall of the cell, and the ion does not. Inside it is less sour, so the acid splits there and leaves its proton. Drawn as an idea.
:::

Inside the cell the pH is near 7. There HA splits, and the proton stays in. The cell has to pump it out again and pays for each one. More HA comes in, and the cell gets tired or too sour inside. So the *share that is not split* does the work. It comes from the acid constant (@eq:pro-split):

$$ \frac{[\ce{HA}]}{[\ce{HA}] + [\ce{A^-}]} = \frac{1}{1 + 10^{\,\mathrm{pH} - \mathrm{p}K_\mathrm{a}}} $$ {#eq:hur-share}

::: example ex:hur-acid (Where benzoic acid works)
**In which foods does benzoic acid help?** *It has $\mathrm{p}K_\mathrm{a} = 4.20$. Which share is not split at pH 3, 4, 5 and 6?*

*Solution.* At pH 3 the share is $1/(1 + 10^{-1.2}) = 0.94$. At pH 4 it is $1/(1 + 10^{-0.2}) = 0.61$, at pH 5 $1/(1 + 10^{0.8}) = 0.14$ and at pH 6 $1/(1 + 10^{1.8}) = 0.016$.

*Check.* At pH 4.2 it must be one half, and 0.61 at pH 4 lies a little above. So in a soft drink at pH 3 nearly all of the acid can get in. In milk at pH 6.8 only one part in 400 can, and it would be of little use there. *These shares say where an acid can work. They give no amount for a food.*
:::

::: figure fig:hur-share {fig=e3-11-share-not-split width=1}
The share that is not split against the pH. Sorbic and acetic acid have the same $\mathrm{p}K_\mathrm{a}$ of 4.76, so they share one curve [@wikipediasorbicacid2026]. That of benzoic acid is 4.20 [@wikipediabenzoicacid2026]. Computed with @eq:hur-share.
:::

Sorbic acid keeps its proton up to a higher pH than benzoic acid, so it still has a chance in foods that are only a little sour. Acetic acid is the acid of vinegar. It has the same curve as sorbic acid, yet much more of it is needed. The curve tells you how much of an acid *can* get in. It does not tell you what this acid does inside. For that one has to test it.

These acids are also on labels, with E numbers. Chapter 13 is about them.

## Smoke, pack and nitrite {#sec:hur-smoke}

Three more things stand on labels. Here they are facts about products from a factory and no more. This book gives no way to do any of them at home.

*Smoke* puts small amounts of many substances on the surface: phenols, acids and formaldehyde. Some of them hold back microbes, and the phenols also slow the work of oxygen on fat [@wikipediasmoking2026]. But smoke stays at the surface. A smoked fish is protected by salt, by drying and by the cold that comes after, and the smoke helps at the skin.

*Packing* does two jobs. It keeps new guests out, and it can take the air away. Without oxygen moulds and many spoilers cannot live, and the fats keep longer. But a pack without air is home to the bacteria that hate air. *Clostridium botulinum* is one of them. So a food that is packed without air needs a second hurdle, and in the shop this is most often the cold.

*Nitrite* is a salt that factories use in many meat products, within limits set by law. It does two things. It gives the pink colour, because the NO from it binds to the iron of the red protein of the meat, and it slows the growth of *Clostridium botulinum* [@wikipediacuring2026]. What is known about nitrite and people is a question for Chapter 14.

So every old art has its one trick, and every trick has its gap. How can a salami hang in a shop for months, then, with no single hurdle that would be enough?

::: check chk:dry-salty-sour-smoked-packed
1. Use @fig:hur-ladder. A food has a water activity of 0.90 and pH 6. Which of the six bacteria could still grow in it if it is warm?
2. At which pH is 90 percent of sorbic acid not split?
3. A cook says "smoked fish keeps, because the smoke has gone all through it". What is wrong?
4. Why is a pack without air a good idea for nuts and not enough for a raw sausage?
:::
