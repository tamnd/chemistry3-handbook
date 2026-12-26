---
title: One Large or Three Small
---

## Two liquids and one guest {#sec:pre-two-liquids}

The powder is in the water, and so is everything else that water takes out of leaves: colours, sugars, acids. The instrument would choke on the mixture, or it would see ten things at once. We want one of them. An old way to get it uses a second liquid that does not mix with water. The two stand in a glass, one above the other, and the substance decides where it likes to be.

You know this from F2: shake, wait, and take one layer away ([[extraction]]). There the layers were a way to get a product. Here they are a way to get a number, so we ask how much stays behind. In this chapter the substance is called X and the second liquid is called B. Both are invented, and so are their numbers.

::: definition def:pre-liquid-extraction (Liquid-liquid extraction) {lean="none: a definition of a word, with nothing to prove"}
In a **liquid-liquid extraction** a substance goes from one liquid into a second one that does not mix with the first. The two are shaken until nothing changes any more, and then they are parted.
:::

::: figure fig:pre-two-layers {fig=a3-12-two-layers-one-guest width=1}
X likes B five times as much as water. In each square of the same size there are five times as many particles above the border as below it. X goes on crossing the border in both ways, and the numbers stay. A model.
:::

In E2 the ratio of the two concentrations got its name, the partition coefficient $K$ (@def:mvl-partition-coefficient). It speaks about *one* kind of particle. But an analyst has a problem that $K$ does not solve. In water, X may not stay X.

## A door that you can open and close {#sec:pre-door}

Suppose that X is a weak acid. In water a part of it has given its proton away and carries a charge. A charged particle feels well in water and hardly goes into B at all. So the water holds two forms of X, and only one of them can cross the border. The instrument will count both. What we need is a ratio for all of X together.

::: definition def:pre-distribution-ratio (Distribution ratio) {lean="none: a definition of a ratio, with nothing to prove"}
The **distribution ratio** $D$ of a substance is its concentration in the second liquid divided by its concentration in the first one, with *all its forms* counted together:
$$ D = \frac{c_\mathrm{B}(\text{all forms})}{c_\mathrm{water}(\text{all forms})} . $$ {#eq:pre-ratio}
:::

If there is only one form, $D$ and $K$ are the same. If a second form stays in the water, $D$ is smaller than $K$. By how much? In the water there is the form that can cross, with the concentration $c$, and the charged one. By the law of the weak acid the charged form has $c \cdot K_\mathrm{a}/[\mathrm{H^+}]$ (@def:pro-ka). So all of X in the water is $c\,(1 + K_\mathrm{a}/[\mathrm{H^+}])$, and in B it is $K c$. Divide the two:

$$ D = \frac{K}{1 + K_\mathrm{a}/[\mathrm{H^+}]} = \frac{K}{1 + 10^{\,\mathrm{pH} - \mathrm{p}K_\mathrm{a}}} . $$ {#eq:pre-d-ph}

::: example ex:pre-door (The same guest at three pH values)
X has $K = 5.0$ and $\mathrm{p}K_\mathrm{a} = 4.0$. How large is $D$ at pH 2, at pH 4 and at pH 6?

- At pH 2: $5.0/(1 + 0.01) = 4.95$. Nearly all of X has its proton and can cross.
- At pH 4: $5.0/(1 + 1) = 2.5$. Half of X is charged.
- At pH 6: $5.0/(1 + 100) = 0.050$. Hardly any X can cross.

*Is it sensible?* $D$ is never larger than $K$. And the substance itself has not changed. We changed the water.
:::

So the pH is a door. In sour water X moves over to B, and all things that like water stay behind. Now take the layer of B and shake it with a little fresh water that is *not* sour. X comes back into this water, and all things that like B stay in B. X has gone through the door twice, and each time it has left other company behind. This is how a chemist cleans a sample without ever seeing it.

## What is left behind {#sec:pre-left}

Now the numbers. Water with the volume $V_1$ holds X. You have the volume $V_2$ of B, and you cut it into $n$ equal portions. After each shaking you take B away and pour the next portion in. F2 has found the law for this (@law:dis-many-portions). We write it with $D$, because now all forms count.

::: law law:pre-left-behind (What portions leave behind) {evidence=xp:dis-partage lean="none: it is the law of F2 with D in the place of K"}
If $D$ is the same in each step, then after $n$ portions with together the volume $V_2$ the share
$$ \left( \frac{V_1}{V_1 + D V_2/n} \right)^{n} $$ {#eq:pre-left-behind}
of the substance is still in the first liquid.
:::

::: example ex:pre-three-portions (15 mL, in one, three or five portions)
50 mL of water hold X, and $D = 5$. We have 15 mL of B. How much is left in the water?

- *One portion:* $50/(50 + 75) = 0.40$, so 40 percent.
- *Three portions of 5 mL:* $(50/75)^3 = 0.296$, so 29.6 percent.
- *Five portions of 3 mL:* $(50/65)^5 = 0.269$, so 26.9 percent.

*Is it sensible?* One small portion takes less than a large one. But the second portion comes in empty, and into an empty layer X goes as eagerly as the first time.
:::

::: figure fig:pre-one-three {fig=a3-12-one-large-three-small width=1}
The same 15 mL of B, in one portion and in three. The number beside the water is the share of X that is still in it. A model.
:::

@fig:pre-portions lets you play. Choose how much X likes B, and choose how many portions you make.

::: figure fig:pre-portions {fig=a3-12-portions interactive=portions width=1}
What is left in 50 mL of water after 15 mL of B, against the number of portions. In print you see three values of $D$. In the web edition you choose $D$ and the number of portions. Computed.
:::

## The floor {#sec:pre-floor}

From one portion to three we gain 10 percent, and from three to five not even 3. What if somebody had endless patience and used a thousand tiny portions?

::: derivation der:pre-limit-of-portions (Endless patience) {lean="none: the limit is worked out in the text, and the exponential function is not defined here"}
Take one over the share of @eq:pre-left-behind and write $x = D V_2/V_1$ for the only number that counts:
$$ \frac{1}{\text{share}} = \left( 1 + \frac{x}{n} \right)^{n} . $$
The bracket is a growth by a small step, done $n$ times. It is the interest of a bank that pays a year's interest $x$ in $n$ parts. With more and more parts it does not grow without end, but comes near to $e^{x}$. So the share that is left comes near to
$$ e^{-x} = e^{-D V_2/V_1} $$ {#eq:pre-floor}
and never gets below it.
:::

In our example $x = 5 \times 15/50 = 1.5$, and $e^{-1.5} = 0.223$. *No patience in the world gets more than 77.7 percent of X out of this water with 15 mL of B.* @fig:pre-floor has the floor as a line.

::: figure fig:pre-floor {fig=a3-12-never-below-this-line width=1}
What is left, for one to ten portions with together 15 mL. The points come nearer and nearer to the floor and never touch it. Computed for $D = 5$.
:::

And the other way? Suppose that we want 99.9 percent of X, so that a thousandth is left.

::: example ex:pre-all-at-once (Ten litres, or eight small portions)
How much B does it take in one go, and how many portions of 15 mL are needed?

In one go the bracket $1 + D V_2/V_1$ has to be 1000. So $V_2 = 999 \times 50/5 = 9990$ mL, or 10 litres.

With portions of 15 mL each one leaves a share of 0.40. So $0.40^n = 0.001$, and $n = \log 1000/\log 2.5 = 7.5$. Eight portions are enough, and this is 120 mL.

*Is it sensible?* The factor $0.40$, taken eight times, gives $0.40^8 = 0.00066$. Yes, this is less than a thousandth. And 120 mL are 83 times less than 10 litres.
:::

## The pink cup is the same sum {#sec:pre-rinse}

Back to the cup. There are no two liquids in it now, only water and water. But look at what you do. A little red water stays behind. You pour clean water in, everything mixes, and you pour it out. Again a little stays behind, and it is as strong as the water that you have poured away. The film in the cup is the first liquid, the rinse water is the second one, and the colour likes both of them equally. So $D = 1$, and the film has the part of $V_1$. F2 calls it the law of the rinse (@law:mak-rinse).

::: example ex:pre-rinse (The prediction)
2 mL stay behind each time. What is left of the red after one rinse with 30 mL, and after three with 10 mL?

- One rinse: $2/(2 + 30) = 0.0625$, so 6.3 percent.
- Three rinses: $\left(2/(2 + 10)\right)^3 = (1/6)^3 = 0.0046$, so 0.46 percent.

The second way is $0.0625/0.0046 = 13.5$ times better.
:::

::: figure fig:pre-rinse {fig=a3-12-rinse-is-the-same width=1}
One cup is rinsed once with 30 mL, the other one three times with 10 mL. The red is what has stayed behind. A model.
:::

How near was your guess? Most people say 3 times, because there are three rinses. But the shares *multiply*. Why is the gain so much larger here than with X and B? There $x$ was 1.5, and here it is $30/2 = 15$. When a rinse can take much, it pays to do it again.

*And when is the cup clean?* Never completely. After each rinse there is a sixth of what there was. The better question is: *clean for what?* For drinking, one wash is plenty. For a needle that has just touched a strong sample and will touch a weak one next, it is not (@sec:pre-last-sample).

This sum has a condition, and it is the word "mixes". If the clean water runs down in the middle and does not touch the film on the wall, then nothing in the formula is right. So a minute under the open tap is one rinse, and a bad one, if the water does not mix with the film.

::: check chk:pre-left-behind
1. @fig:pre-check-left shows three curves for 50 mL of water and portions of 10 mL each. Which one belongs to $D = 5$?
2. What is left of a substance with $D = 5$ after two portions of 10 mL?
3. A friend says: "I shake the first portion for an hour instead of a minute, then I save the second one." What do you tell her?
:::

::: figure fig:pre-check-left {fig=a3-12-check-left-behind width=0.9}
For @chk:pre-left-behind. What is left in 50 mL of water after each further portion of 10 mL of B, for three substances. Computed.
:::
