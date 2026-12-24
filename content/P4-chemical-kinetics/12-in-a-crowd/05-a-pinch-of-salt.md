---
title: A pinch of salt that takes no part
---

Two ions react in water. You add some potassium nitrate. Neither of its ions takes part, and at the end all of them are still there. Does the rate change?

It does, and in a direction that you can foretell. This is one of the few places where you learn something about a pass from a spoon of salt.

## A cloud changes the pair {#sec:cro-cloud}

A1 has the reason (@def:act-ionic-atmosphere). In a salt solution each ion has a little more of the other sign around it than of its own. This cloud is thin and it never rests, but in the mean it is there (@fig:cro-cloud). Seen from a distance, the cloud hides a part of the charge.

::: figure fig:cro-cloud {fig=p4-12-cloud-round-an-ion width=1}
One plus ion in a salt solution, and the same ion with a hundred moments laid over each other. In one moment you see hardly any order. In the sum there is more minus near the middle. Simulated with the simple theory for 0.1 mol/L.
:::

Now think of two ions of the *same* sign. They push each other away. With salt, each of them has a cloud of the other sign, and the push is weaker. They come together more often, and the rate goes *up*. Two ions of *opposite* sign pull at each other. The clouds weaken the pull, and the rate goes *down*. And if one partner has no charge, there is neither push nor pull that a cloud could weaken. Then salt should do nothing.

How much salt is there? The measure is the *ionic strength* $I$ (@def:act-ionic-strength), half of the sum of each concentration times the square of its charge. For potassium nitrate it is the concentration.

## The law {#sec:cro-salt-law}

There is a short way to the number, and it goes over the pass. By @law:pas-eyring the rate follows the number of pairs at the pass, and these are in balance with the partners. A balance in a salt solution counts with activities and not with concentrations. For A, for B and for the pair at the pass the activity coefficients are $\gamma_\mathrm{A}$, $\gamma_\mathrm{B}$ and $\gamma_\ddagger$. So
$$ k = k_0\,\frac{\gamma_\mathrm{A}\gamma_\mathrm{B}}{\gamma_\ddagger}, $$ {#eq:cro-gammas}
where $k_0$ is the constant without salt. What is the charge of the pair at the pass? Both partners are in it, so it is $z_\mathrm{A} + z_\mathrm{B}$. We do not have to know anything else about the pass. Now use the law of Debye and Hückel in the form with a divisor, $\lg\gamma = -0.509\,z^2 s$ with $s = \sqrt I/(1 + \sqrt I)$, three times:
$$ \lg\frac{k}{k_0} = -\qty{0.509}{}\,s\left[z_\mathrm{A}^2 + z_\mathrm{B}^2 - (z_\mathrm{A} + z_\mathrm{B})^2\right] = +\qty{0.509}{}\,s \cdot 2z_\mathrm{A}z_\mathrm{B}. $$
The squares are gone, and the product of the charges is left.

::: law law:cro-salt (The kinetic salt effect) {lean="none: a law of nature for thin solutions"}
In water at 25 °C the rate constant of a step between two ions changes with the ionic strength $I$ in mol/L as
$$ \lg k = \lg k_0 + \qty{1.02}{}\,z_\mathrm{A}z_\mathrm{B}\,\frac{\sqrt I}{1 + \sqrt I}, $$ {#eq:cro-salt}
up to about 0.1 mol/L. This is the **kinetic salt effect**. Below 0.001 mol/L the divisor is close to 1, and $\sqrt I$ by itself is enough.
:::

In @fig:cro-salt-lines you see five lines from one point. Equal signs climb, opposite signs fall, and with a neutral partner the line is flat. The slope is a whole number times 1.02. *So you can read the product of the charges from a graph.* Johannes Brønsted and Niels Bjerrum gave their names to this law, and tables of rate constants still use it to take the salt out of a measurement [@buxton1988, page 521].

::: figure fig:cro-salt-lines {fig=p4-12-salt-lines width=1}
The logarithm of $k/k_0$ against the salt in the form of @eq:cro-salt, for five products of charges. The upper axis has the ionic strength. Computed for water at 25 °C.
:::

::: example ex:cro-salt (Two and two)
Two ions react, one with two charges and one with one, both of the same sign. The product is +2. By which factor does the constant change at $I$ = 0.001, 0.01, 0.02 and 0.05 mol/L? And for −2?

*Solution.* At 0.01, $\sqrt I = 0.1$ and $s = 0.1/1.1 = 0.0909$. So $\lg(k/k_0) = 1.02 \times 2 \times 0.0909 = 0.185$, and the factor is 1.53. In the same way the others:

| $I$, mol/L | 0.001 | 0.01 | 0.02 | 0.05 |
| ------------ | ----- | ----- | ----- | ----- |
| product +2 | 1.15 | 1.53 | 1.79 | 2.36 |
| product −2 | 0.87 | 0.65 | 0.56 | 0.42 |
| +2 with $\sqrt I$ and no divisor | 1.16 | 1.60 | 1.94 | 2.86 |

*Look at the first column.* One millimole of a salt in a litre is a pinch, about a tenth of a gram. It changes the rate by 15 percent. Who measures the rates of ions and does not know the ionic strength has a hidden error in each number.
:::

What does one do about it? One adds *more* salt. This sounds odd, but it works. If a solution has 0.1 mol/L of a salt that takes no part, the few ions that react and vanish do not change the total. The constant then belongs to this salt solution, and it stays a constant during the run. In @fig:cro-add-salt you choose the charges and the salt.

::: figure fig:cro-add-salt {fig=p4-12-add-the-salt width=1 interactive=add-the-salt}
Three products of charges, each without salt and with $I$ = 0.05 mol/L. The bars are $k/k_0$. The partners with equal signs win, the partners with opposite signs lose. Computed from @eq:cro-salt. In the reader you choose both.
:::

## Where the law ends {#sec:cro-law-ends}

The law is one for *thin* solutions. How thin? Compare it with forms that carry more in them. @fig:cro-law-ends has three for a product of +2: the plain root, the root with its divisor, and the rule of Davies from A1 (@eq:act-davies). At 0.001 mol/L they agree to one percent. At 0.01 they give 1.60, 1.53 and 1.51. At 0.1 they give 4.4, 3.1 and 2.7, and nobody can tell from the theory which one is right.

::: figure fig:cro-law-ends {fig=p4-12-where-the-law-ends width=0.95}
Three forms of the law for the product +2, up to 0.1 mol/L. On the left they are one line. On the right the difference is larger than most errors of a measurement. Computed for water at 25 °C.
:::

The reason is in the cloud. At 0.1 mol/L it is about 1 nm thick, and that is as large as the pair itself (@eq:act-thickness). Then it matters *which* ions are in it, how large they are, and if one of them stands between the two partners. For two ions with the same sign, one single ion of the other sign can be a bridge. Berta Perlmutter-Hayman and Gabriel Stein looked at reactions between two minus ions, and they found that the ionic strength is no longer the right measure [@perlmutter1964]. We know only the summary of their paper.

And there is a second trap. A set of points far outside the law can still lie on a straight line. @fig:cro-salt-1979 shows eight points at 0.2 to 1.05 mol/L, for two minus ions with 2 and 1 charges. The line is straight, but its slope is 1.2 and not 2. If you used it to count charges, you would find a product of +1.2. The data lab of this chapter takes these points apart (@sec:the-salt-of-1979).

::: figure fig:cro-salt-1979 {fig=p4-12-salt-data-1979 width=1}
Points of 1979 for persulfate and iodide in water with potassium chloride at 25 °C. Solid: the best straight line through them. Dashed: a line with the slope of the plain law, 2.04, through the first point. Data: [@ahmed1979].
:::

::: check chk:a-pinch-of-salt
1. Three lines in @fig:cro-check-salt are for three reactions of ions. Read the product of the charges from each.
2. $\ce{Fe^3+}$ reacts with $\ce{SCN-}$, and somebody adds sodium perchlorate, which takes no part. Does the constant of this step go up or down?
3. An ester without a charge reacts with $\ce{OH-}$. What does the law say about salt?
4. A friend finds $\lg k$ against $\sqrt I$ as a straight line between 0.5 and 1 mol/L and says: "The law holds up to 1 mol/L." What do you answer?
:::

::: figure fig:cro-check-salt {fig=p4-12-check-salt width=1}
For check question 1. Three invented reactions between ions in water at 25 °C.
:::
