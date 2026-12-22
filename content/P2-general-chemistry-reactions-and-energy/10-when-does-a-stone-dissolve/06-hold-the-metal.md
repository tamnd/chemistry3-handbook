---
title: Hold the metal
---

There is a riddle left from Section 3. Silver chloride in strong salt water dissolves better than in pure water. Both ions of the product are there, chloride even in great excess, and by the law nearly all the silver should fall. More than 99.99 percent of the silver that is dissolved in that water breaks the rule. Or does it?

The law speaks of $[\ce{Ag+}]$, of free silver ions with only water around them. It does not say how much silver there is in all. If something in the water takes free silver ions and holds them, the product falls, and the solid sends out more. We know this leak. In Section 4 a proton caught the carbonate. Now something catches the *metal*.

## Two chlorides on one silver {#sec:sto-chloride}

What holds a silver ion in salt water is chloride itself. A silver ion can take a second chloride ion after the first:
$$ \ce{AgCl(s) + Cl-(aq) <=> AgCl2-(aq)}. $$
An ion with other ions or molecules bound to it is called a [complex]{.idx}, and what is bound is a [ligand]{.idx}. A ligand has a pair of electrons to give, and the metal ion has room for it. You know such a ligand well. In plain water each silver ion has water molecules around it.

So chloride does two things to silver chloride. As a partner in the crystal it drives silver out of the water. As a ligand it takes silver into the water. @fig:sto-chloride-forms takes the curve of @fig:sto-common-ion-curve apart. The free ion falls, as the law demands. The whole molecule $\ce{AgCl(aq)}$ does not care. The complexes rise. Whichever is highest rules the sum.

::: figure fig:sto-chloride-forms {fig=p2-10-chloride-forms width=1}
The dissolved silver over silver chloride, one line for each form. The thick line is the sum. Computed with the constants of the U.S. Geological Survey [@ball1991, Table 2].
:::

The law was never broken. In the sea the product of the *free* ions is $1.8 \times 10^{-10}$ as everywhere.

## Ammonia {#sec:sto-ammonia}

A better ligand for silver is ammonia. A silver ion binds two molecules of it, one on each side, in a straight line:

::: reaction rxn:sto-silver-ammonia (Silver and ammonia)
$$
\ce{Ag+(aq) + 2NH3(aq) <=> Ag(NH3)2+(aq)}
$$
:::

The Gibbs energies of the National Bureau of Standards give $K = 10^{7.24} = 1.7 \times 10^7$ for it at 25 °C [@wagman1969]. The nitrogen atom has a lone pair, and it points at the silver (@fig:sto-silver-ammonia).

::: figure fig:sto-silver-ammonia {fig=p2-10-silver-ammonia width=1}
Silver chloride in water with ammonia. A silver ion leaves the crystal and meets two ammonia molecules. They hold it between them, and it cannot settle again. The chloride stays in the water, free.
:::

How much free silver is left? It depends on the ammonia. @fig:sto-shares has the three forms. With a thousandth of a mole of free ammonia in a litre, one silver ion in twenty is free. With a tenth of a mole it is one in 170,000.

::: figure fig:sto-shares {fig=p2-10-complex-ladder width=1}
The share of silver without ammonia, with one molecule and with two, against the free ammonia in the water. Computed from the Gibbs energies of the National Bureau of Standards [@wagman1969].
:::

::: example ex:sto-ammonia (Silver chloride in ammonia)
How much silver chloride dissolves in water with \qty{1.0}{mol/L} of ammonia? Add the two steps:
$$ \ce{AgCl(s) + 2NH3(aq) <=> Ag(NH3)2+(aq) + Cl-(aq)}, $$
$$ K = 1.8 \times 10^{-10} \times 1.7 \times 10^{7} = 3.1 \times 10^{-3}. $$
If $s$ dissolves, there is $s$ of the complex, $s$ of chloride, and $1.0 - 2s$ of ammonia is left:
$$ \frac{s \times s}{(1.0 - 2s)^2} = 3.1 \times 10^{-3}. $$
Both sides are squares. The root is $s/(1.0 - 2s) = 0.0557$, and so $s = 0.0557/1.111 = 0.050$.

That is \qty{0.050}{mol/L}, or 7.2 g in a litre. In pure water it was 1.9 mg. A white solid that no one would call soluble has gone into the clear water nearly four thousand times better.
:::

Is the leak always large enough? It has to beat the solid. The three silver salts of @fig:sto-halides have the same leak, and very different products. The chloride dissolves well in ammonia, the bromide a little, and the iodide hardly at all. Chemists have used this for a long time to tell the three apart. In film for photographs the light-sensitive grains are silver bromide, and ammonia is too weak for them. There another ligand, thiosulfate, takes away what the light has not touched.

::: figure fig:sto-halides {fig=p2-10-halides-in-ammonia width=1}
Three silver salts in pure water and in water with 1.0 mol/L of ammonia, in grams for each litre, on a log axis. Ammonia helps each of them by nearly the same factor. The iodide starts so low that the help is not enough. Computed from the constants of this chapter.
:::

This is a sight for a laboratory and not for the kitchen, also for a second reason. Silver and ammonia can form explosive compounds. PubChem has the case of a mixture with silver nitrate, ammonia and sodium hydroxide that exploded when it was stirred [@pubchem2026]. In a laboratory such a solution is made in drops, made harmless at once, and never kept.

## One law, two leaks {#sec:sto-two-leaks}

Look back at the whole chapter from here. The stone obeys one sentence: the product of its free ions stays. Everything that we did to a stone was one of four moves.

| What you do | What it changes | Example |
| --- | --- | --- |
| add one of its ions | the product goes up, solid falls | salt in water over silver chloride |
| take the negative ion | the product goes down, solid dissolves | acid on a shell, carbon dioxide on a hill |
| take the metal ion | the product goes down, solid dissolves | ammonia on silver chloride |
| change the temperature | the number $K_\mathrm{sp}$ itself | the crust in a kettle |

The first three leave the constant alone. So when somebody tells you that something "increases the solubility product", ask for a thermometer.

::: check chk:hold-the-metal
1. Silver chloride is in ammonia water, and all of it has dissolved. You add nitric acid. White solid falls. Why? Which ion does the acid catch?
2. In sea water with \qty{0.55}{mol/L} of chloride, what is the concentration of free $\ce{Ag+}$ over solid silver chloride?
3. Why does ammonia not help barium sulfate into water?
4. Which of the four moves is "soften the water with a powder that catches calcium"?
:::
