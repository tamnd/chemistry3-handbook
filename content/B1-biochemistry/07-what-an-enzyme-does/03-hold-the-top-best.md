---
title: Hold the top best
---

You want to build an enzyme. Somebody offers you a pocket that fits the substrate perfectly, with a partner for each group and no gap anywhere. Do you take it?

## The perfect fit does nothing {#sec:enz-perfect-fit}

Think of a stick that has to break. A box is made to measure for the straight stick, and it holds the stick firmly on all sides. Is the stick easier to break in this box, or harder? It is harder. To break, a stick must bend, and the box does not let it. A box with a *bent* inside is another matter. It holds the straight stick badly, and it holds the stick best at the moment when it is about to break.

Molecules are not sticks, but the energy tells the same story (@fig:enz-fits-top). When the substrate goes into a pocket that suits it, it goes down into a valley. From the bottom of this valley the way to the top is *longer* than before. If the top itself was not held, the reaction in the pocket is slower than in water.

::: figure fig:enz-fits-top {fig=b1-07-fits-the-top width=1}
Two pockets for one substrate, and their profiles. The first pocket holds the substrate best, and the hill grows. The second pocket holds the shape at the top of the hill best, and the hill shrinks. The grey line is the reaction in water. Drawn, not measured.
:::

So the question is not how well the pocket holds S. The question is *how much better it holds the top*. At the top of the hill bonds are half open and half closed, a charge has moved, a flat carbon atom has begun to stand up. This shape is what the pocket must fit.

## The factor in one formula {#sec:enz-factor-formula}

Let us put numbers to it. Say that the pocket makes S more stable by the energy $g_\mathrm{S}$, and the shape at the top by $g_\mathrm{top}$. Without the enzyme the hill is $\Delta G^\ddagger_\mathrm{un}$. In the pocket the bottom has gone down by $g_\mathrm{S}$ and the top by $g_\mathrm{top}$. So the hill is now
$$ \Delta G^\ddagger_\mathrm{cat} = \Delta G^\ddagger_\mathrm{un} - (g_\mathrm{top} - g_\mathrm{S}) . $$
We call the part in brackets $\Delta\Delta G$, "delta delta G", because it is a difference between two differences. Each of the two hills gives a rate constant (@eq:hil-from-height-to-k), and in the ratio everything cancels except this part:

$$ \frac{k_\mathrm{cat}}{k_\mathrm{un}} = e^{\Delta\Delta G/RT}, \qquad \Delta\Delta G = g_\mathrm{top} - g_\mathrm{S} . $$ {#eq:enz-factor}

This is the most useful line of the chapter. Read it from the right to the left. *An enzyme is as good as the difference between two holdings.* Make both stronger by the same amount, and a full enzyme is not faster at all.

::: example ex:enz-million (What does a million cost?)
How many kJ/mol does a factor of a million need at 25 °C? How many hydrogen bonds is this?

*Solution.* From @eq:enz-factor
$$ \Delta\Delta G = RT \ln 10^6 = \qty{2.479}{kJ/mol} \times \qty{13.8}{} = \qty{34.2}{kJ/mol} . $$
A hydrogen bond is worth 6 to \qty{30}{kJ/mol}. So between two and six of them are enough, if they are there *at the top* and not in the valley.

*Check.* A factor of ten is \qty{5.7}{kJ/mol}, and six of these are \qty{34.2}{kJ/mol}.
:::

This is less than you may have thought. One single bond between two carbon atoms has about ten times as much. The exponent does the rest (@fig:enz-factor-energy).

::: figure fig:enz-factor-energy {fig=b1-07-factor-to-energy width=0.95}
The factor against the energy, at 25 °C. On a scale of powers of ten it is a straight line. Three marks: a factor of ten, a million, and the twenty billion of the opening of this chapter. Computed.
:::

## A deep hole is no help {#sec:enz-deep-hole}

Suppose that a change in the pocket gives the substrate one more hydrogen bond, worth \qty{12}{kJ/mol}. The top does not feel it. What happens to $k_\mathrm{cat}$? The bottom of the valley sinks, the top stays, and the hill grows by \qty{12}{kJ/mol} (@fig:enz-deeper). A full enzyme is now $e^{12/2.479} = 127$ times *slower*.

::: figure fig:enz-deeper {fig=b1-07-deeper-hole-is-no-help width=1}
The same top with two valleys before it. In the deeper one the substrate sits better, and it has further to climb. Drawn, not measured.
:::

And when most pockets are empty, because there is little substrate? Then the way begins outside, at the free S. The depth of the valley on the way does not matter then, and only the top counts. So a deeper hole does not help here, and when the enzyme is full it harms. Chapter 8 of this volume takes this apart with a graph.

Why does a pocket hold the substrate at all then? A little is needed, so that the right guest comes in and stays long enough. How much is a little? Chapter 8 of this volume measures it.

## Where do the kJ come from? {#sec:enz-sources}

A molecule is at the top for about $10^{-13}$ seconds, the time $h/(k_\mathrm{B}T)$ in the equation of Eyring (@eq:pas-eyring). Nobody can put it into a bottle. But its shape is known well enough to say what holds it. There are four ways, and most enzymes use all of them.

- *Everything is in its place.* In water two partners must first meet, and in the right direction. In the pocket they lie side by side. This helps, but it has a limit. @exr:enz-two-groups shows that it cannot give ten powers of ten.
- *A charge meets its partner.* At the top an atom often carries a charge that it did not have before. A plus or an N-H of the pocket lies exactly there.
- *A proton is at hand.* A side chain gives one, or takes one, at the moment when it is needed. In water of pH 7 a free $\ce{H+}$ or $\ce{OH-}$ is rare.
- *Another road.* The enzyme makes a bond with a piece of the substrate for a short time. One high hill becomes two lower ones.

The next section shows all four in one enzyme.

How far can this go? Wolfenden and his group measured how long some reactions of life take *without* an enzyme (@fig:enz-slow). Nobody can wait for centuries. So such a number comes from hot water, where the reaction can be followed, and a calculation leads back to 25 °C [@wolfenden2008]. The slowest one is a step on the way to the letters of DNA. Its half-life in water is 78 million years [@radzicka1995]. With its enzyme it is 18 milliseconds [@wikipediaompdecarboxylase2026]. This is a factor of $1.4 \times 10^{17}$, or \qty{98}{kJ/mol}.

::: figure fig:enz-slow {fig=b1-07-slow-reactions-list width=1}
Half-lives in neutral water at 25 °C, without an enzyme: two phosphates [@radzicka1995], cane sugar [@wolfenden2008] and a link of a protein [@milo2015e]. The green line is one round of a common enzyme. Each step is ten times longer.
:::

The same paper says how firmly the enzyme holds the top. The constant is below \qty{5e-24}{mol/L} [@radzicka1995]. Multiply by the number of Avogadro. That is *three molecules in a litre*. If one could buy tops, three free ones in a litre would be enough to keep half of the pockets filled.

::: example ex:enz-heat-instead (Can heat do it?)
A reaction has a hill of \qty{80}{kJ/mol}. You have no enzyme but a stove. By what factor does the reaction get faster from 25 to 37 °C? What temperature do you need for a factor of a million?

*Solution.* We take the hill as the energy of activation $E_\mathrm{a}$ in the equation of Arrhenius (@eq:fas-arrhenius-two-point). From \qty{298.15}{K} to \qty{310.15}{K} it gives
$$ \exp\left[\frac{80\,000}{\qty{8.314}{}}\left(\frac{1}{\qty{298.15}{}} - \frac{1}{\qty{310.15}{}}\right)\right] = \qty{3.5}{} . $$
For a million the bracket with the two temperatures must be $\ln 10^6 \times 8.314/80\,000 = \qty{1.436e-3}{1/K}$. So $1/T = 3.354 \times 10^{-3} - 1.436 \times 10^{-3} = \qty{1.918e-3}{1/K}$, and $T = \qty{521}{K}$, which is 248 °C.

*Check.* A rule of the kitchen says "ten degrees more, two to four times faster". Twelve degrees and 3.5 times fit this rule.
:::

At 248 °C there is no cell and no liquid water in an open pot. And heat makes *every* reaction faster, also the ones that you do not want. The enzyme works at 37 °C, and it makes *one* reaction faster.

::: check chk:hold-the-top-best
1. Pocket A holds S with \qty{30}{kJ/mol} and the top with \qty{40}{kJ/mol}. Pocket B holds them with 10 and \qty{35}{kJ/mol}. Which one is faster when it is full?
2. @fig:enz-check-hill has two hills. By what factor is the second reaction faster at 25 °C?
3. An enzyme holds the substrate and the top equally well. How much faster is it than water?
4. A molecule looks like the top of the hill, but it is stable and does not react. What will it do in the pocket of the enzyme?
:::

::: figure fig:enz-check-hill {fig=b1-07-check-speed-from-hill width=0.95}
For check question 2. Two profiles on one scale. The hill of the first is 90 kJ/mol high, and the hill of the second is 67 kJ/mol high.
:::
