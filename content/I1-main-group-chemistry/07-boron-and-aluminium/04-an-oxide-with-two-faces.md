---
title: An oxide with two faces
---

In Volume S13 you put seven oxides in a row (@sec:tre-seven-oxides). On the left stood the bases, on the right the acids, and in the middle one that would not choose. That was aluminium oxide. Now you know enough to see why it behaves like that, and to compute it.

## Acid or base? Both {#sec:bor-both}

::: figure fig:bor-two-faces {fig=i1-07-oxide-with-two-faces width=0.9}
One white solid in three glasses, drawn and not photographed. In the acid it is gone, in the base it is gone, and in plain water it lies at the bottom. This is work for a laboratory, since both liquids attack skin and eyes.
:::

Take aluminium hydroxide, $\ce{Al(OH)3}$, a white powder that sits in the ore. Its OH groups have lone pairs on oxygen. A proton can settle on each of them and make water, and the water goes away with the aluminium ion. So the solid dissolves in an acid, as the hydroxide of any metal does:
$$ \ce{Al(OH)3(s) + 3H+(aq) <=> Al^3+(aq) + 3H2O(l)} $$

But aluminium is a taker too, like boron one row higher. A further hydroxide ion brings its pair, and the solid dissolves in a base:
$$ \ce{Al(OH)3(s) + OH-(aq) <=> Al(OH)4^-(aq)} $$

::: definition def:bor-amphoteric (Amphoteric oxide or hydroxide) {lean="none: a definition, with nothing to prove"}
An oxide or a hydroxide is **amphoteric** when it reacts with acids *and* with strong bases, and dissolves as a positive ion in the first and as a negative ion in the second.
:::

Water does the same with protons: it can give one and take one (@sec:pro-one-pair). The word is Greek and means "both". It says nothing about "a little of each".

## The valley {#sec:bor-valley}

So aluminium hydroxide dissolves on the left of the pH scale and on the right. Somewhere between them it must dissolve least. Where is this place, and how little is it?

::: example ex:bor-hydroxide (Two lines make a valley)
<!-- chb:allow N007 the values are from Technical Note 270-3, in data/I1/group-13, and the volume names no table -->
*The energies.* The tables give for gibbsite, the common crystal of $\ce{Al(OH)3}$, $\Delta_\mathrm{f}G^\circ = \qty{-1143.7}{kJ/mol}$. They give −485.3 for $\ce{Al^3+}$, −1297.9 for $\ce{Al(OH)4-}$ and −237.2 for liquid water [@wagman1968].

<!-- chb:allow N007 the values are from Technical Note 270-3, in data/I1/group-13, and the volume names no table -->
*In acid.* $\Delta G^\circ = -485.3 - 3 \times 237.2 + 1143.7 = \qty{-53.2}{kJ/mol}$. At 25 °C one power of ten in $K$ costs 5.708 kJ/mol. So $\log K = 53.2/5.708 = 9.32$, and
$$ [\ce{Al^3+}] = 10^{\qty{9.32}{}}\,[\ce{H+}]^3. $$

<!-- chb:allow N007 the values are from Technical Note 270-3, in data/I1/group-13, and the volume names no table -->
*In base.* We write the second reaction with water, $\ce{Al(OH)3 + H2O <=> Al(OH)4^- + H+}$, so that both lines have the same $[\ce{H+}]$. Here $\Delta G^\circ = -1297.9 + 1143.7 + 237.2 = \qty{+83.0}{kJ/mol}$, $\log K = -14.54$, and
$$ [\ce{Al(OH)4-}] = 10^{\qty{-14.54}{}}/[\ce{H+}]. $$

*The numbers.* One step of pH to the right divides the first by 1000 and multiplies the second by 10.

| pH | $\ce{Al^3+}$ (mol/L) | $\ce{Al(OH)4-}$ (mol/L) | sum |
| --: | --: | --: | --: |
| 3 | 2.1 | $3 \times 10^{-12}$ | 2.1 |
| 5 | $2.1 \times 10^{-6}$ | $3 \times 10^{-10}$ | $2.1 \times 10^{-6}$ |
| 6 | $2.1 \times 10^{-9}$ | $2.9 \times 10^{-9}$ | $5.0 \times 10^{-9}$ |
| 7 | $2.1 \times 10^{-12}$ | $2.9 \times 10^{-8}$ | $2.9 \times 10^{-8}$ |
| 9 | $2 \times 10^{-18}$ | $2.9 \times 10^{-6}$ | $2.9 \times 10^{-6}$ |
| 12 | $2 \times 10^{-27}$ | $2.9 \times 10^{-3}$ | $2.9 \times 10^{-3}$ |

*The lowest point* lies near pH 6.1, with $5 \times 10^{-9}$ mol/L.
:::

Two straight lines in a graph with powers of ten, one falling three steps for each step of pH and one rising by one: that is all (@fig:bor-valley). In acid three protons are needed for each aluminium, so the wall is steep. In base one hydroxide ion is enough, so it is less steep.

::: figure fig:bor-valley {fig=i1-07-solubility-valley width=1 interactive=slide-the-ph}
Dissolved aluminium over pH, above solid gibbsite at 25 °C. Broken lines: two ions only, from the tables of 1968. Full line: five species, from the database of a program for ground water. Each step upwards is a factor of 100.
:::

How far can you trust it? We asked a second source, the database of the program PHREEQC, with which geologists compute ground water [@parkhurst2013]. It makes the acid side sixteen times smaller and the base side nearly the same. The reason is the line for $\ce{Al^3+}$: 7 kJ/mol between two tables are a factor of 16. The second source also knows three ions and molecules on the way, $\ce{AlOH^2+}$, $\ce{Al(OH)2+}$ and $\ce{Al(OH)3}$ dissolved as a molecule. Near pH 6 they are not few. With them the lowest point is $1.2 \times 10^{-8}$ mol/L at pH 6.3, so our two lines had promised too little at the bottom.

What do both agree on? A valley, with its floor between pH 6 and 6.5, and a rise by a factor of a hundred thousand and more on both sides. At the floor a cubic metre of water dissolves about one milligram of the mineral. In the moving figure you walk through the valley and see which species has the word.

One more doubt, and it is the largest. Freshly fallen hydroxide is not gibbsite. It is a jelly without order, and by the same database it dissolves nearly 500 times better. Order needs time. So for a real glass of water ask first how old the solid is.

## Who else has two faces? {#sec:bor-who-else}

::: figure fig:bor-map {fig=i1-07-amphoteric-map width=1}
Oxides with two faces in the table of the elements. Dark: named in nearly every book. Light: also in the longer lists, where not all books agree. After [@wikipediaamphoterism2026].
:::

Look where they lie in @fig:bor-map: on both sides of the stairs between metals and non-metals. It is the same middle in which aluminium stands. Move left or down, and the oxide becomes a plain base. Move right or up, and it becomes an acid, as $\ce{B2O3}$ is one. Zinc stands apart. So the stairs are a trend and no law.

The metal's charge has a say too. An ion that is small and has many charges pulls hard at the electrons of an OH group. The bond from oxygen to hydrogen gets weak, or a further $\ce{OH-}$ is welcome. A large ion with one charge pulls weakly, and the OH group leaves as it is.

::: misconception mis:bor-metal-oxide-is-base (A metal oxide is a base)
<!-- chb:allow W006 the wrong idea in the words of the people who hold it -->
*"Metal oxides are bases, non-metal oxides are acids."* It is a good first rule, and you learned it as one. People get into trouble when they use it as a definition: aluminium oxide dissolves in a base, so it must be a non-metal oxide, or it cannot be true. (We know no study that has counted how many think so.)

@fig:bor-misconception-oxide sets the rule beside five oxides. The rule predicts, the solubility decides (@sec:bor-valley). By @ex:bor-hydroxide the aluminium in water of pH 12 is a hundred thousand times that at pH 7. No oxide that is "only a base" does this.
:::

::: figure fig:bor-misconception-oxide {fig=i1-07-misconception-oxide-is-base width=1}
The rule and what five oxides do. In two rows the first rule is wrong.
:::

## Rain with acid in it {#sec:bor-acid-rain}

::: figure fig:bor-acid-rain {fig=i1-07-acid-rain-and-roots width=1}
Water in a soil with gibbsite, at pH 6 and at pH 4. The dots stand for dissolved aluminium. Their number is not to scale: the true ratio is nine thousand to one.
:::

The steep wall of the valley has been felt in forests and lakes. Aluminium is in every clay soil, and nobody notices, for near pH 6 it stays in the solid. Smoke from coal and oil brings acids into the rain. "Acid rain leaches aluminum from the soil", writes the environment agency of the United States, and the water carries it into streams, where it can harm fish. At pH 5 most eggs of fish do not hatch [@epaacidrain2026].

Compute it with the five species. At pH 6 the water over gibbsite holds 0.4 micrograms of aluminium in a litre. At pH 4 it holds 3.9 milligrams, nine thousand times as much. A real soil is not a jar with gibbsite: clay and humus hold aluminium too, and they give it back at their own pace. The factor will be another one, but the direction is the same. Two steps on the pH scale look small only as long as you forget the power of three.

::: figure fig:bor-check-faces {fig=i1-07-check-two-faces width=0.95}
For the check: three oxides, A, B and C, each shaken with an acid and with a strong base. Invented.
:::

::: check chk:an-oxide-with-two-faces
1. In @fig:bor-check-faces, which of the oxides is a base, which an acid, and which has two faces? Give one element for each.
2. The two walls of the valley have different slopes. What would the slopes be for zinc hydroxide, $\ce{Zn(OH)2}$, which dissolves as $\ce{Zn^2+}$ and as $\ce{Zn(OH)4^2-}$?
3. A swimming pool gets a salt of aluminium, so that fine dirt is caught in the flakes of its hydroxide. Why does the keeper watch the pH?
4. "At pH 7 water is neutral, so there no aluminium dissolves." What is wrong with the reason, and what with the result?
:::

The chemistry of this section would be a curiosity of the laboratory if it did not have a second life. Somebody used the right-hand wall of the valley to make a metal cheap.
