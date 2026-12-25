---
title: Dead end or way?
---

Say that the curve bends, and that A and B do form a pair. "So the reaction goes through the pair." This does not follow, and a great many people have written it.

::: figure fig:hid-way-and-dead-end {fig=o3-05-way-and-dead-end width=1}
Two models. In A the pair is a station on the way to the product. In B the pair is a car park: whoever stands there has to come back before the trip goes on.
:::

In both models of @fig:hid-way-and-dead-end a pair of A and B forms fast and falls apart fast. In model A the pair turns into P. In model B it does nothing. The product comes from a free A that meets a free B, in one step, with the constant $k_2$. What rate law does model B have? Guess before you read on: will it bend?

## The same curve twice {#sec:hid-same-curve}

::: derivation der:hid-dead-end-same-bend (A dead end gives the same bend) {lean="none: one balance and one division, all steps on the page"}
*One.* Only free A reacts, so the rate is $r = k_2[\ce{A}][\ce{B}]$. Here $[\ce{A}]$ is free A and not all of A.

*Two.* The fast balance gives the pairs, $[\ce{X}] = K[\ce{A}][\ce{B}]$. All of A is $c = [\ce{A}] + [\ce{X}] = [\ce{A}](1 + K[\ce{B}])$.

*Three.* So the free A is $[\ce{A}] = c/(1 + K[\ce{B}])$. Put it into the first step and divide by $c$:
$$ k_\mathrm{obs} = \frac{k_2[\mathrm{B}]}{1 + K[\mathrm{B}]}. $$ {#eq:hid-dead-end}

*Four.* Compare this with @eq:hid-bend. Write $k$ for $k_2/K$, and the two laws are the same, letter by letter.
:::

Why does the rate of model B stop rising? More B helps each free A, and it also takes free A away. In the end both effects cancel. The curve comes from another story and has the same shape.

::: figure fig:hid-same-bend-twice {fig=o3-05-same-bend-twice width=1}
Model. The law of model A with $k$ = 2.0 per second, and the law of model B with $k_2$ = 40 L/(mol s), both with $K$ = 20 L/mol. The dashes of B lie on the line of A at each concentration.
:::

No run of this kind can separate the two, however good it is. If your error were a thousandth, you would only know better that both fit. This is the point of Chapter 1 in its sharpest form: a rate law tells you what is in the highest pass, and how many of each. In both models one A and one B are there. A pair in a valley and a free A with a free B have the same composition.

The numbers do not mean the same. In model A the ceiling is the speed of the pair. In model B the pair has no speed at all, and the ceiling is $k_2/K$. The half point is $1/K$ in both. So if there is a pair, the bend tells you at which concentration half of A is in it. It does not tell you what the pair does.

And there may be no pair at all. Let A open slowly to a cation that can go home before B catches it. Then $k_\mathrm{obs} = k_1k_2[\ce{B}]/(k_{-1} + k_2[\ce{B}])$, and this curve has the same form, too. Here nothing is full. The ceiling is $k_1$, the speed at which A opens by itself. So ask first whether you can see the pair, by a colour or a band, or whether A changes slowly when no B is there.

## The first milliseconds {#sec:hid-first-moments}

Where do the two models differ? Ask what each of them foretells *before* the balance has formed. At the moment of mixing all of A is free, and there is no pair.

- In model A no pair means no product. The product starts late.
- In model B all of A is free, and free A is what reacts. The product starts at full speed, and then slows down while pairs form.

::: figure fig:hid-first-milliseconds {fig=o3-05-first-milliseconds-differ width=1}
Model. The product in the first 20 milliseconds, with 0.050 mol/L of B. Later both lines have the same slope. A comes from below, and B from above.
:::

For @fig:hid-first-milliseconds the pair forms with 2000 L/(mol s) and falls apart with 100 per second. With 0.050 mol/L of B the balance is reached with the rate constant $2000 \times 0.050 + 100 = 200$ per second, in steps of 5 milliseconds. After that both models make product at 1.0 per second. But A has lost 5 milliseconds, and B has won 5 milliseconds. The two starts lie 10 milliseconds apart, and that is the mean life of a pair, 1/100 of a second. After 20 milliseconds 1.5 % of A has become product in one model, and 2.5 % in the other. Now you have two numbers that disagree, and an experiment can rule one of them out.

::: figure fig:hid-stopped-flow-machine {fig=o3-05-stopped-flow-machine width=1 interactive=stopped-flow-by-time}
A machine for the first milliseconds, as a sketch. Two syringes push two liquids through a mixer. The mixture is stopped, and a beam of light watches it.
:::

You cannot do this with a flask and a stopwatch. Pouring takes a second, and by then everything is over. The machine in @fig:hid-stopped-flow-machine mixes in about a thousandth of a second (@def:jum-stopped-flow). Even so it has a blind time at the beginning (@def:jum-dead-time). And its clock has an error. If a pair lives for a shorter time than this error, the two models look the same again. Then you make the pair live longer, in the cold. Volume P4, Chapter 13 tells how the machine works and who thought of it.

## Other ways to ask {#sec:hid-other-ways}

The first milliseconds are the cleanest question, but not the only one.

**Look at the pair itself.** If the pair has a colour of its own, measure how fast the colour fades and how fast the product grows. This helps less than it seems. When the balance is fast, both models let the colour fade at the same rate as all of A. A colour tells you *that* there is a pair and how much, and this is a good test of $K$. It does not tell you the way.

**Change the pair and not the pass.** Put a group on A that makes the pair tighter by hydrogen bonds at a far corner. In model B a tighter pair only costs speed. In model A it may cost or win, depending on what the pass feels. That is a test of a family of molecules, and it needs all the care of Chapter 7.

**Catch the pair.** If a third substance turns the pair into something new, and the old product gets less in the same measure, then the pair was there. In model B this is true as well, because the pairs and the free A are one pool. You see how stubborn the question is.

| What you look at | Model A foretells | Model B foretells | Separates? |
| --- | --- | --- | --- |
| $k_\mathrm{obs}$ against B | a bend | the same bend | no |
| colour of the pair | fades with A | fades with A | no |
| product in the first milliseconds | a late start | an early start | yes |
| all of A already in pairs at the start | full speed at once | nearly none at first | yes |

The last row turns the question round. How could you start with pairs? You could mix A and B under conditions in which the pair forms and the pass is too high, for example in the cold. Then you change the conditions in a jump. What happens in model B? The pair must first fall apart.

And if neither model fits? Both can be true together. A flask may hold one pair that points the right way and another that lies the wrong way round. Then a part of A waits in the car park while the other part travels.

::: check chk:dead-end-or-way
1. A fit gives $K$ = 50 L/mol and a ceiling of 0.30 per second. What is $k$ in model A? What is $k_2$ in model B?
2. @fig:hid-check-dead-end has three maps. In which of them is X on the way? In which of them does $k_\mathrm{obs}$ bend with B? All balances are fast.
3. The pairs of a model fall apart with 5000 per second. How far apart are the starts of model A and model B? Can you see it, if your clock is good to half a millisecond?
4. Finish the sentence: "The bend rules out that A and B react in one step, and that ______".
:::

::: figure fig:hid-check-dead-end {fig=o3-05-check-dead-end width=1}
For check question 2. Three maps with one hidden substance X. A double arrow is a fast balance.
:::
