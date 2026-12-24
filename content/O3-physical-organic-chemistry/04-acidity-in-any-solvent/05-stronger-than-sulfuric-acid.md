---
title: Stronger Than Sulfuric Acid
---

One end of the scale is still open. Suppose there is hardly any water in the bottle, and nearly all of the liquid is acid. The pH was made for thin solutions in water. What do we use here?

These are not acids for a kitchen or a classroom. Even common sulfuric acid burns skin and eyes badly [@njsulfuricacid2016]. This section reads a scale and tells a piece of history, and it does no more than that.

::: figure fig:sup-danger {fig=o3-04-danger-of-strong-acid width=1}
What the signs on such a bottle say: it eats skin and metal, and its vapour harms the lungs.
:::

## Where the pH ends {#sec:sup-beyond-ph}

In a thin solution a proton sits on water, and each proton is surrounded by so much water that it does not notice the others. Then the concentration of $\ce{H3O+}$ tells you what the acid can do. In strong sulfuric acid most of the water is used up. The protons sit on poorer hosts, on sulfuric acid itself, and such a host passes its proton on far more readily. So the power to give protons grows much faster than the amount of acid [@wikipediahammettacidity2026]. The concentration no longer tells you what the acid can do.

So stop counting protons, and ask a witness. Put a trace of a weak base into the acid, one so weak that in water it would never take a proton. Then look which share of it has got one. If the base has two colours, one with the proton and one without, your eye or a spectrometer can read the share.

## From two colours to a number {#sec:sup-h-zero}

::: definition def:sup-acidity-function (Acidity function) {lean="none: a definition, with nothing to prove"}
Let B be a weak base without a charge, and let $\mathrm{p}K_{\ce{BH+}}$ be the number of the acid $\ce{BH+}$ on the scale of water. The **acidity function** $H_0$ of a liquid is
$$ H_0 = \mathrm{p}K_{\ce{BH+}} + \lg\frac{[\ce{B}]}{[\ce{BH+}]}. $$ {#eq:sup-h-zero}
In thin solutions in water $H_0$ is the pH. The lower $H_0$ is, the better the liquid gives its protons away.
:::

The name behind it is Louis Hammett, who proposed the function in 1932 with Alden Deyrup [@hammett1932]. He is the same man as in the Hammett equation of Chapter 7, but that is a different piece of work. The one is about acids, and the other is about guests on a ring.

Read @eq:sup-h-zero again. To get $H_0$ you must know $\mathrm{p}K_{\ce{BH+}}$, a number *on the scale of water*, of a base that takes no proton in water. That smells like a circle. How did Hammett get out of it? With a chain.

::: derivation der:sup-h0 (A chain of dyes) {lean="none: an argument with one assumption about activities that no proof can replace"}
Take two bases, 1 and 2. For each of them write the ratio that the colour shows as $I = [\ce{BH+}]/[\ce{B}]$.

*First step.* Base 1 is strong enough to be half with its proton in thin acid in water. There the pH is known, and the ratio gives $\mathrm{p}K_1 = \mathrm{pH} + \lg I_1$.

*Second step.* Go to a stronger acid, in which both bases show both of their colours. What this liquid does to a proton is not known. Call it $H_0$. For both bases it is the same:
$$ \lg I_1 = \mathrm{p}K_1 - H_0, \qquad \lg I_2 = \mathrm{p}K_2 - H_0. $$
Subtract, and the unknown is gone:
$$ \mathrm{p}K_2 = \mathrm{p}K_1 + \lg I_2 - \lg I_1. $$ {#eq:sup-chain}

*Third step.* Now $\mathrm{p}K_2$ is known, on the scale of water. Take base 2 to a still stronger acid, together with a base 3. And so on, down the scale.

*The weak place.* The second step says that the liquid treats the two bases alike. In strict words, the ratio of the activity coefficients of $\ce{BH+}$ and B is the same for both. For bases of one family this holds well. For bases that are built differently it fails, and then each family gives its own scale. So $H_0$ belongs to a kind of base as well as to a liquid.
:::

::: figure fig:sup-overlap {fig=o3-04-indicators-overlap width=1}
A model with five invented dyes. Each one changes its colour over about two units and hands the scale on to the next. Where two curves are both between 0 and 100 percent, the two dyes can be compared.
:::

The first dyes were anilines with groups that pull electrons and so make them poorer and poorer bases [@wikipediahammettacidity2026]. @fig:sup-overlap shows the principle with invented numbers.

## What the scale shows {#sec:sup-read-h-zero}

::: figure fig:sup-h-scale {fig=o3-04-h-zero-scale width=1}
From the pH of thin acids down to the strongest ones. The values are for pure liquids at room temperature, each of which burns skin and eyes [@pubchem2026], and come from a general article [@wikipediahammettacidity2026].
:::

Pure trifluoroacetic acid has −2.7, pure methanesulfonic acid has −7.9 and pure sulfuric acid −11.9. (All of them burn skin and eyes severely [@pubchem2026].) That is where the ruler of the old laboratories ended.

::: example ex:sup-h0 (Benzoic acid as a base)
*Benzoic acid is an acid. In a much stronger acid it takes a proton on its C=O oxygen atom, and the ion has the number −7.8 on the scale of water [@reich2024]. Which share of it has the proton in pure sulfuric acid, with $H_0 = -11.9$?*

*Solution.* From @eq:sup-h-zero, $\lg([\ce{B}]/[\ce{BH+}]) = H_0 - \mathrm{p}K_{\ce{BH+}} = -11.9 + 7.8 = -4.1$. So the ratio of $\ce{BH+}$ to B is $10^{4.1}$, or 13,000 to 1. Nearly every molecule has its proton.

*Check.* In a liquid with $H_0 = -7.8$ it would be one half. We are four units below that, so the answer must be near ten thousand to one.
:::

In the web edition you can slide $H_0$ and watch the share (@fig:sup-share).

::: figure fig:sup-share {fig=o3-04-share-against-h-zero width=1 interactive=share-against-h-zero}
The share of benzoic acid that has taken up a proton, against $H_0$. Within two units on each side of −7.8 it goes from 1 to 99 percent. The printed book shows $H_0 = -9$.
:::

::: pitfall pit:sup-not-a-ph (Minus twelve is not a pH)
If −12 were a pH, there would be $10^{12}$ mol of $\ce{H3O+}$ in a litre. A litre of water holds only 55 mol of molecules. The number says something else: this liquid puts protons on a weak base as well as such an impossible solution would [@wikipediahammettacidity2026]. $H_0$ measures what the liquid *does*, not what is in it.
:::

## Below twelve {#sec:sup-superacids}

::: definition def:sup-superacid (Superacid) {lean="none: a definition, with nothing to prove"}
A **superacid** is an acid with a lower $H_0$ than pure sulfuric acid.
:::

The word is from James Conant, who used it in 1927, and the border at sulfuric acid is from Ronald Gillespie, in 1971 [@wikipediasuperacid2026]. Such acids destroy skin and many materials at once, their vapour harms the lungs, and only a trained laboratory has them. The strongest of them have values below −20. Our two sources do not agree on how far down it goes. A list of values ends at about −28 [@wikipediahammettacidity2026], and the press release of a Nobel Prize speaks of acids that are $10^{18}$ times as strong as pure sulfuric acid [@nobelchemistry1994]. That would be about −30. Where the last witness is hard to find, the scale is blurred.

What makes them so strong? You know the answer already. It is the anion. If the anion hardly takes the proton back, then the proton is nearly free.

::: figure fig:sup-idle-anion {fig=o3-04-why-an-anion-that-does-nothing width=1}
The same charge, minus one, on a small ion and on a large one. In the large ion it is spread over many atoms, and no single atom has enough of it to hold a cation tightly.
:::

An ion that is large and has its charge spread over many atoms of fluorine or oxygen is a poor partner for everybody [@wikipediawca2026]. It is good for nothing, and that is its use. Chapter 14 comes back to it.

## The cations that stayed {#sec:sup-cations-stay}

For organic chemists the story of these acids has one great chapter. Some reactions run over a *carbocation*, a molecule with a plus on a carbon atom ([[carbocation]]). Since the 1920s Christopher Ingold and Edward Hughes in Britain and Hans Meerwein in Germany had good reasons to think so. But nobody had seen one of the simple ones. They live for a ten billionth to a millionth of a second, and then some neighbour with a lone pair takes them [@nobelchemistry1994]. A chemist could only argue from the traces.

In the early 1960s George Olah asked the question the other way round. What if there is no such neighbour? In a superacid at low temperature every lone pair is taken already. There the cations stayed, for as long as he liked, and he could record their NMR spectra like those of any other molecule. In 1994 he received the Nobel Prize "for his contributions to carbocation chemistry".

::: figure fig:sup-cations {fig=o3-04-cations-that-stay width=1}
One cation, two surroundings. On the left it lasts a millionth of a second at most. On the right, where nobody has a pair to give, it stays, and an instrument can look at it.
:::

One quarrel ended with it. For thirty years chemists had argued about the shape of one small cation: is it one bridged ion, or two ions that change into each other too fast to see? Around 1980, in the cold, the spectra agreed with the bridge [@nobelchemistry1994]. Chapter 14 tells this story as a case, with all its witnesses.

What does the cation in the strong acid *not* say? It says that such an ion can exist, and which shape it has. It does not say that a given reaction in alcohol or in water runs over it. For that you need the tools of the other chapters.

::: figure fig:sup-check-h0 {fig=o3-04-check-ph-or-h-zero width=1}
Four liquids, for @chk:sup-h0. Which of them has a pH?
:::

::: check chk:sup-h0
1. For which of the liquids in @fig:sup-check-h0 is pH enough, and which ones need $H_0$?
2. In a strong acid a dye with $\mathrm{p}K_{\ce{BH+}} = -4$ has its proton in all molecules that you can see, and a dye with −9 has it in none. What do you know about $H_0$?
3. Why must two neighbours in the chain of dyes both show a mixed colour in the *same* liquid?
4. Two families of bases give −11.9 and −12.6 for one liquid. Has one of the laboratories made a mistake?
:::
