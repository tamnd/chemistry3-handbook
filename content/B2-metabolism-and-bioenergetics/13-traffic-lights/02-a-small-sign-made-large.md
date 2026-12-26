---
title: A small sign made large
---

A valve needs a sign. The sign must be a molecule, because an enzyme feels nothing else. Which molecule tells a road that its product is needed, or that there is enough of it?

## The product closes the first door {#sec:trf-first-door}

The simplest answer is the product itself. Let the last product of a road sit down on the *first* enzyme and make it slower. When the product is used up fast, little of it is there, and the first enzyme is open. When nobody needs it, it piles up and closes the door behind which it was made (@fig:trf-product-closes). This is feedback.

::: figure fig:trf-product-closes {fig=b2-13-product-closes-the-door width=1}
A road of four steps. The product sits down on the first enzyme, at a place of its own. The more product there is, the slower the first step. The blunt line means "closes".
:::

Why the first enzyme and not the last? Close the last door, and the substances in the middle pile up behind it. Close the first one, and the middle runs empty by itself.

You have seen the tool for this. A guest that sits at one place and changes another place makes an [[allosteric-effect|allosteric effect]] (@sec:hbn-news). The product does not look like the starting substance. So it needs a place of its own on the enzyme.

Glycolysis has such a door at its entrance. In muscle the enzyme of step 1 is slowed by its own product, glucose 6-phosphate. In liver cells another enzyme does the same step, and glucose 6-phosphate does not slow it [@morenosanchez2008]. A liver cell may take in more sugar than it needs, because it stores sugar for the whole body.

## An enzyme with two kinds of places {#sec:trf-two-places}

The product of glycolysis that counts most is ATP. Its sign works at step 3, and there something odd happens. The enzyme is called [phosphofructokinase]{.idx}. It *uses* ATP: it moves a phosphate from ATP to fructose 6-phosphate. And much ATP makes it *slower*.

A substance that is used and that closes at the same time needs two places. One is the working place, where ATP gives its phosphate away. The other one is far from it and only listens. X-ray pictures show both (@fig:trf-two-places).

::: figure fig:trf-two-places {fig=b2-13-two-places-one-enzyme width=1 interactive=two-places-one-enzyme}
Phosphofructokinase of a bacterium, with its guests, from 4PFK. Four equal chains, drawn as one ball for each amino acid. Fructose 6-phosphate and one ADP sit in the working place of each chain. A second ADP sits between two chains. In this bacterium ADP opens the gate at the second place. In our cells AMP does it.
:::

The entry 4PFK has the enzyme of a bacterium that lives in warm places [@evans1981]. In the working place an ADP lies beside the sugar, 14 Å from middle to middle, and their nearest atoms are 6 Å apart. In the second place lies another ADP, wedged between two chains. To the nearest sugar it is 23 Å from middle to middle, and 18 Å between the nearest atoms (computed from 4PFK). That is a long way for a small molecule, so these two guests never touch. The shape of the protein carries the news.

The enzyme has four chains and two shapes, as haemoglobin has. In the shape T it holds fructose 6-phosphate badly, and in the shape R it holds it well. In our cells ATP and AMP compete for the second place. ATP there favours T, and AMP favours R [@wikipediapfk2026]. The curve of the rate becomes an S, and the guest at the second place moves it (@fig:trf-rate-with-amp).

::: figure fig:trf-rate-with-amp {fig=b2-13-rate-with-and-without-amp width=1}
The rate of an enzyme with two shapes against the amount of fructose 6-phosphate. Right curve: much ATP in the second place. Left curve: AMP there. A model with invented constants, not a measurement.
:::

Read the two curves at the amount 3. With much ATP the enzyme has 9 percent of its full rate. With AMP it has 70 percent. The amount of the starting substance is the same, and the flow is eight times as large. This is a gate.

## Why not ATP itself? {#sec:trf-why-not-atp}

A gate that listens to ATP has a problem. A cell cannot let its ATP fall far, because too much depends on it. So the sign changes by a few percent, and that is a whisper.

Cells have an enzyme that makes the whisper loud. [Adenylate kinase]{.idx} moves one phosphate between two ADP:
$$ 2\,\mathrm{ADP} \rightleftharpoons \mathrm{ATP} + \mathrm{AMP}, \qquad K = \frac{[\mathrm{ATP}][\mathrm{AMP}]}{[\mathrm{ADP}]^2} \approx 1. $$ {#eq:trf-adenylate}

The two sides have nearly the same bonds, so the constant is close to 1 [@wikipediaadenylatekinase2026]. The enzyme is fast, and the three stay near this balance. Now look at the sizes. There is much ATP, little ADP and hardly any AMP.

::: example ex:trf-alarm (The alarm)
A red blood cell has 1.85 mmol/L ATP and 0.14 mmol/L ADP. Take $K = 1$. The cell uses ATP faster than it makes it, until ADP has doubled to 0.28 mmol/L. No molecule with adenine leaves the cell. How much ATP and how much AMP are there now?

*Solution.* Before: $[\mathrm{AMP}] = 0.14^2/1.85 = 0.011$ mmol/L. The store is $1.85 + 0.14 + 0.011 = 2.00$ mmol/L, and it stays.

After: ATP and AMP share what is left, $2.00 - 0.28 = 1.72$. Their product is $0.28^2 = 0.078$. The two numbers with this sum and this product are 1.67 and 0.047.

So ATP fell by 10 percent. AMP rose from 0.011 to 0.047, to more than four times as much.

*Check.* $1.67 \times 0.047/0.28^2 = 1.0$. The balance holds again.
:::

::: figure fig:trf-small-loss {fig=b2-13-small-loss-large-sign width=1 interactive=small-loss-large-sign}
ATP, ADP and AMP when the store is used, each divided by its value at the start. The lower axis is the loss of ATP. ATP moves a little, and AMP many times: 4.7 times at a loss of 10 percent. In the example the loss is 9.5 percent. Computed with the constant 1 and the store of a red blood cell.
:::

@fig:trf-small-loss shows the whole way. The rule behind it is short. At balance AMP goes with the *square* of ADP, and ADP starts from a small value. A large store loses a tenth, and the smallest one grows by a factor. So an enzyme that is opened by AMP hears a shout where ATP by itself would only whisper. In the muscle there is usually more than 100 times as much ATP as AMP [@wikipediaadenylatekinase2026].

## More than one voice {#sec:trf-more-voices}

It would be a fine story if AMP did the whole work. It does not. The wrist muscles of ten persons were measured at work in a laboratory [@conley1997]. The rate of glycolysis did not follow the amounts of ADP, of AMP or of phosphate. It followed how *often* the muscle was called. The authors say that this fits another sign, the calcium ions that also start the pull itself.

This makes sense for a muscle. A sign that comes only after ATP has fallen comes late. Calcium says "work begins now", and AMP says "the store goes down". One calls ahead, and the other one checks. Step 3 listens to several voices at once, and which one leads depends on the tissue and on the moment.

::: figure fig:trf-check-sign {fig=b2-13-check-sign width=1}
Two substances in an invented cell, before and after some work. The left pair of bars is substance X, the right pair is substance Y.
:::

::: check chk:trf-sign
Look at @fig:trf-check-sign. (a) Which of the two could be ATP, and which one could be AMP? (b) An enzyme has a place for each of them, and each place is half full when the substance has 0.5 mmol/L. Which place changes more? (c) Why must the place that listens be another one than the working place?
:::
