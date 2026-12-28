---
title: Count with Ions
---

Open another book, or listen to somebody from another university, and you may hear the count of $\ce{HMn(CO)5}$ in these words: "Manganese(I) has 6, hydride has 2, five carbon monoxide have 10, that is 18." They do not have the 7 that you wrote, and they do not have the 1. Yet the total is the same. Is that luck?

## Cut each bond to one side {#sec:ctn-one-side}

::: figure fig:ctn-cut-one-side {fig=i3-02-cut-to-one-side width=1}
The bond between a metal and a methyl group, cut in two ways. Above in the middle: each side keeps one electron. Below to one side: the methyl group takes both and has the charge 1−, and the metal has the charge 1+.
:::

This time an X neighbour takes the *whole* pair when it leaves. It goes as an ion: $\ce{H-}$, $\ce{Cl-}$, $\ce{CH3-}$, and the ring as $\ce{C5H5-}$. The metal is left behind with a positive charge. This charge is the oxidation number that you know from P2.

An L neighbour takes its own pair in both ways of cutting. Nothing changes for it.

::: definition def:ctn-ionic-count (The ionic count) {lean="none: a rule for counting, with nothing to prove"}
Take each X away with both electrons of the bond, and find the **oxidation number** of the metal: the charge of the complex plus 1 for each X. The number of the group minus the oxidation number gives the d electrons. Then add 2 for each L *and* 2 for each X, for a flat neighbour the electrons of its ion, and 1 for each bond to another metal. The charge has been used already, so it is not subtracted a second time.
:::

The ring has six electrons as an ion, five of its own and one from the metal. Six in a flat ring is a number that you may know from benzene. This is a reason why many people like the ionic count: its pieces are often ions that one finds in a salt.

::: example ex:ctn-same-total-other-way (One square, counted twice)
*The question.* Count $\ce{IrCl(CO)(PPh3)2}$ in both ways. People call it Vaska's complex, after the chemist who studied it. Iridium is in group 9. (The name comes back in Chapter 7.)

*With neutral pieces.* Iridium 9, chlorine 1, carbon monoxide 2, two phosphines 4. No charge. Together 16.

*With ions.* The complex has no charge, and there is one X. So the oxidation number is 1, and iridium(I) has $9 - 1 = 8$ d electrons. The four neighbours bring 2 each, also the chloride. That is 8. Together $8 + 8 = 16$.

*The total* is 16 in both ways, and not 18. Do not go back to look for an error. There is none.
:::

::: figure fig:ctn-two-counts {fig=i3-02-two-counts-one-total width=1}
Six complexes, counted in both ways. The columns are different, and the last one is the same.
:::

## Why the total cannot change {#sec:ctn-why-same}

Go through @fig:ctn-two-counts line by line and look at a complex with one X. In the second count the metal has one electron less, and the neighbour brings one more. What one side loses, the other side wins. With two X it happens twice.

::: figure fig:ctn-pair-goes {fig=i3-02-where-the-pair-goes width=1}
One electron changes its column. In the covalent count it stands with the metal, in the ionic count with the neighbour. The number of dots is the same.
:::

::: proposition prop:ctn-both-counts-agree (Both counts agree) {lean="none: a short identity of sums that is given in full below"}
For each complex in which every neighbour is an L, an X or a flat neighbour, the covalent count and the ionic count give the same total.
:::

::: derivation der:ctn-both-counts-agree (Both counts, letter by letter) {lean="none: the sum is given in full"}
Let the metal have the group $g$. The complex has the charge $q$, $l$ neighbours of the kind L, $x$ of the kind X and $m$ bonds to other metals.

The covalent count is
$$N = g + 2l + x + m - q.$$

For the ionic count, each X leaves with the charge 1−. So the oxidation number is $q + x$, and the metal has $g - q - x$ d electrons. Each L and each X brings 2:
$$N' = (g - q - x) + 2l + 2x + m = g + 2l + x + m - q.$$

This is the same expression. A flat neighbour fits in as well. The allyl group is one L and one X, with $2 + 1 = 3$ electrons as a neutral piece and $2 + 2 = 4$ as an ion. The ring Cp is two L and one X, 5 and 6.
:::

So you may choose. In this volume the covalent count comes first, because it needs no oxidation number and has fewer steps in which you can go wrong. But chemists speak of "a $\mathrm{d}^8$ metal" and of "rhodium(I)" all the time, and these words come from the ionic count. So you need both. There is one thing that you must never do. Do not begin with one and end with the other.

::: pitfall pit:ctn-mixed-counts (Six and one)
"Manganese(I) has 6, hydrogen brings 1, five carbon monoxide bring 10, that is 17." The 6 comes from the ionic count and the 1 from the covalent one. When you take a count that ends at 17 or at 19, look at this first.
:::

## What is the oxidation number, then? {#sec:ctn-assigned}

::: figure fig:ctn-assigned {fig=i3-02-oxidation-number-is-assigned width=1}
The ion $\ce{[ReH9]^2-}$. Nine hydrogen atoms stand round rhenium at 167 to 170 pm, measured in a crystal of its potassium salt [@cod1520899]. The oxidation number 7 stands on another card, because nobody has measured it.
:::

Take a strange case and count it both ways. In $\ce{[ReH9]^2-}$ rhenium holds nine hydrogen atoms. Rhenium is in group 7.

- With neutral pieces: $7 + 9 + 2 = 18$. The metal is an atom.
- With ions: oxidation number $-2 + 9 = 7$, no d electron left, and nine hydrides with a pair each. $0 + 18 = 18$. The metal has the charge 7+.

One crystal, two stories: a rhenium atom without any charge, and a rhenium ion with seven. Which one is true? Neither. To give or take a pair as a whole is a rule of the game, and in a real bond the pair is shared. For seven charges on one atom you would have to pay an enormous price, and next to nine particles with a minus the electrons would flow back at once. The measured thing is the distance, and it is written on neither of the two cards.

So the oxidation number is not the charge on the metal. It says how many electrons we have put on the side of the neighbours. That is useful all the same. In Chapter 7 a step raises it by two, and everybody can check it with a pencil.

::: remark rem:ctn-measured-counted-assigned (Three words of this volume)
*Measured* is a distance, a band, a magnet, a mass. *Counted* is the total: a sum that everybody gets if the formula and the kind of bonding are right. *Assigned* is the oxidation number, and with it the number of d electrons. When you read a sentence about a metal, ask which of the three it is.
:::

::: figure fig:ctn-check-both {fig=i3-02-check-both-ways width=1}
For @chk:ctn-both-ways. Three complexes, two ways.
:::

::: check chk:ctn-both-ways
Fill the empty places of @fig:ctn-check-both for $\ce{HRh(CO)(PPh3)3}$, $\ce{[Fe(CO)4]^2-}$ and $\ce{Cp2Ru}$.

1. What is the total in both ways?
2. Which oxidation number has each metal?
3. One of the three oxidation numbers is negative. What does that say, and what does it not say?
:::
