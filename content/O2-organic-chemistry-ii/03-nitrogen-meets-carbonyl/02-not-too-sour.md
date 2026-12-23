---
title: Not Too Sour
---

Acid helps the OH to leave. So put in more acid, and the imine comes faster. This sounds right, and up to a point it is right. Then it turns round.

Think of what else acid does. An amine is a base. In strong acid each amine takes a proton on its lone pair, and with it goes the pair that was to attack. An ammonium ion is no nucleophile. So the first move needs an amine *without* a proton, and the second one needs an OH *with* one. A glass can have only one pH.

::: figure fig:imi-two-needs {fig=o2-03-two-needs width=1}
How fast each of the two steps could go, against the pH, for a weakly basic amine whose acid has the number 6. The scale goes in powers of ten. At each pH the lower line is the slow step, and it is drawn dark.
:::

Follow the dark line in @fig:imi-two-needs from the left to the right. At pH 1 there is acid enough for the OH, but only one amine molecule in 100,000 is free. The attack is slow, and all else has to wait. At pH 9 nearly all of the amine is free. The attack is fast, but there is hardly any acid for the OH. Between the two ends the dark line has a top.

Measurements agree with this picture. In a review of many reactions of this family, the loss of water is the slow step between about pH 3 and pH 7, and acid speeds it up. Below about pH 3 the attack is slow, because the amine carries a proton. A pH near 4.5 is typically good for the reaction [@kolmel2017].

## How much of the amine is free? {#sec:imi-free}

This is a question from P2. For an acid and its base, @eq:pro-share gives the share of each at any pH. Written for our case, with $K_\mathrm{a}$ for the acid that the amine becomes and $h$ for the concentration of $\ce{H+}$, the free share is

$$ f = \frac{K_\mathrm{a}}{K_\mathrm{a} + h}. $$ {#eq:imi-free}

::: example ex:imi-free-amine
**A strong base has little to give in acid.** *The acid of propan-1-amine has the number 10.69 at 25 °C [@iupac2026]. Which part of the amine is free at pH 3, 5, 6 and 9?*

*Solution.* Divide @eq:imi-free by $K_\mathrm{a}$. Then $f = 1/(1 + 10^{10.69 - \mathrm{pH}})$.

- pH 3: $1/(1 + 10^{7.69}) = 2.0 \times 10^{-8}$, one molecule in 49 million.
- pH 5: $1/(1 + 10^{5.69}) = 2.0 \times 10^{-6}$.
- pH 6: $1/(1 + 10^{4.69}) = 2.0 \times 10^{-5}$.
- pH 9: $1/(1 + 10^{1.69}) = 0.020$, so 2.0 %.

*Check.* As long as the pH is far below the number, one step of pH is worth a factor of ten. From pH 5 to 6 it is ten. From pH 6 to 9 it is three steps, and a thousand times $2.0 \times 10^{-5}$ is 0.020. The curve bends only near 10.69, where half of the amine is free.
:::

Compare this with the weakly basic amine of the prediction. With the number 6, at pH 3 one molecule in a thousand is free. That is about 50,000 times as many as for propan-1-amine. A weaker base is a poorer nucleophile as a rule, but in acid it has far more free molecules.

## Where is the top? {#sec:imi-top}

Two steps in a row, and one number that both of them need, $h$. This calls for a small model. A model leaves things out, and we say which.

::: derivation der:imi-top-of-the-curve (The top of the curve) {lean="none: a model of two steps in a row, with its limits in the text"}
Let the attack go at the rate $k_1 f$ for one molecule of the carbonyl compound, with the amine in excess. Let the loss of water go at the rate $k_2 f h$. It needs the amine that was added, so it has the factor $f$ again, and it needs a proton, so it has $h$.

When two steps stand in a row, the *times* add up, and not the rates. The time for both is
$$ \frac{1}{r} = \frac{1}{k_1 f} + \frac{1}{k_2 f h} = \frac{k_2 h + k_1}{k_1 k_2 f h}. $$
Turn it over, and write $a$ for $k_1/k_2$. This $a$ is a concentration of $\ce{H+}$. It is the one at which both steps are equally fast.
$$ r = k_1\,\frac{f h}{a + h} = k_1 K_\mathrm{a}\,\frac{h}{(K_\mathrm{a} + h)(a + h)}. $$ {#eq:imi-rate}
Where is this largest? Turn the fraction over once more and multiply out:
$$ \frac{(K_\mathrm{a} + h)(a + h)}{h} = \frac{K_\mathrm{a} a}{h} + h + (K_\mathrm{a} + a). $$
The bracket at the end does not change with $h$. The two terms before it have the product $K_\mathrm{a} a$, whatever $h$ is. Two positive numbers with a fixed product have the smallest sum when they are equal. So the time is shortest at
$$ h = \sqrt{K_\mathrm{a}\,a}. $$ {#eq:imi-top}
On the scale of pH a square root is a half. The top lies in the middle between the number of the amine's acid and the pH at which the slow step changes.
:::

What did the model leave out? It lets the first step run without help from an acid. It says nothing about the buffer, which can help as well. And it takes the pocket of a protein for a glass of water, which it is not. So take the *form* of the curve from it, and not the third digit.

You might be tempted by a shorter way: take the share of free amine times the share of C=O that carries a proton, and look for the largest product. Try it. Below the number of the amine, one step up in pH makes the first share ten times as large and the second one ten times as small. The product stays the same, and there is no top at all. The top comes from the *change of the slow step*.

::: figure fig:imi-bell {fig=o2-03-bell-of-the-ph width=1}
The model for the amine with the number 6 and a change of the slow step at pH 3. The top is at pH 4.5. One pH unit to the left or right costs little, and three units cost nearly everything.
:::

::: example ex:imi-best-ph
**Two amines, two tops.** *Suppose that the slow step changes at pH 3 for both amines. Where is the top for the amine with the number 6, and where for propan-1-amine with 10.69? How high is the rate two units beside the top?*

*Solution.* By @eq:imi-top the first top is at $(6 + 3)/2 = 4.5$. This is the typical value of the review, and we have chosen the 3 so that it comes out. The second top is at $(10.69 + 3)/2 = 6.8$. This is a computed example and no measurement.

For the first amine at pH 6.5, @eq:imi-rate gives 26 % of the top, and the same at pH 2.5. For propan-1-amine at pH 4.8 and pH 8.8 it is still 99 %. Its curve has a broad flat roof from about pH 4 to pH 9.

*Check.* The roof ends where one of the two brackets of @eq:imi-rate changes its mind, at the pH 3 and at the number of the amine. For the first amine these are only three units apart, so the curve is a hill. For the second one they are almost eight units apart, so it is a table mountain.
:::

This is the answer to the second question of the prediction. The best glass is not the same one, and for the stronger base it hardly matters which glass you take, as long as you stay on the roof. But look at the *height*. In the model with equal $k_1$, the roof of propan-1-amine lies about 46,000 times lower, because so little of it is free. In a real flask the stronger base attacks faster, so $k_1$ is larger and part of this is made good. How much, the model cannot tell.

You can move both numbers in @fig:imi-slide.

::: figure fig:imi-slide {fig=o2-03-ph-of-an-imine width=1 interactive=ph-of-an-imine}
The rate of the model for one pH and one amine. The mark on the curve is the glass in front of you, and the two bars show which step is the slow one.
:::

## A hill that changes its place {#sec:imi-hills}

The same thing can be drawn as a way over two passes. There is one valley between them, the molecule with OH and N on one carbon atom.

::: figure fig:imi-slow-step {fig=o2-03-slow-step-changes width=1}
The way over two passes at pH 1 and at pH 7. The heights are drawn from the model, as differences between the two passes. The highest pass is marked in each.
:::

At pH 1 the first pass is the highest one, because most of the amine sits in a deeper valley with its proton. At pH 7 the second pass is the highest one. At pH 3 both have the same height, and there the slow step changes. In O1 you learned to look for *the* highest pass (@sec:hil-far-and-fast). Here a few drops of acid decide which one it is.

::: misconception mis:imi-more-acid
"Acid is a catalyst here, so more acid is always better." It is true above the top and false below it. The bell in @fig:imi-bell has two sides. Ask which partner needs the proton and which one is spoiled by it, as at the opening of this section, before @sec:imi-free. We looked for a study that counts how many learners think so, and found none.
:::

::: figure fig:imi-check-glasses {fig=o2-03-check-three-glasses width=1}
For the check: three glasses and three amines. The number on each card belongs to the acid that the amine becomes.
:::

::: check chk:imi-glasses
1. @fig:imi-check-glasses has the numbers 5, 7 and 9 on the cards. Put each amine beside the glass that is nearest to its top. The slow step changes at pH 3 for all of them.
2. At which pH is half of an amine with the number 7 free? And 1 % of it?
3. A friend measures the rate at pH 2 and at pH 7 and finds the same value for both. Is it possible that the pH does not matter in this reaction?
4. Why does the free share $f$ stand in both steps of the model, although the attack happens only once?
:::
