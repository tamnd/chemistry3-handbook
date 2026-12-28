---
title: Nothing found
---

A report lands on the desk: "Tested, and no sign of harm was found." After @sec:dlt-worth you read a *yes* with care, knowing it is often weak. Now comes the other edge. The test did not cry "harmful"; it found nothing at all. Does "nothing found" mean "nothing there"? It does not, and the gap between the two is a number you can write down.

## Nothing found is not nothing {#sec:dlt-nothing}

Suppose harm is there, in a share $p$ of the substances, and your test would catch it if it looked at a harmful one. Test twenty substances and find no sign. Could harm still be common? Run the chance. If a share $p$ is harmful, one draw misses harm with chance $1 - p$, and twenty independent draws all miss with chance $(1 - p)^{20}$. Ask how large $p$ could be and still leave a fair chance, say one in twenty, of seeing no sign. Set $(1 - p)^{20} = 0.05$ and solve: $p = 1 - 0.05^{1/20}$, about 0.14. So twenty clean tests are at ease with a harm in as many as fourteen of every hundred substances. The cap holds only when the draws are independent and the test catches every harm it looks at; a test that can miss lets the true share climb higher still.

::: remark rem:dlt-rule-of-three (The rule of three) {lean="none: the quick form 3/n of a one-sided bound"}
See no sign in $n$ independent tests, and the share of harm could still be as high as about $3/n$, at roughly nineteen chances in twenty. The exact end is $1 - 0.05^{1/n}$; the quick $3/n$ is close and needs no calculator. Zero signs never prove zero harm; they only cap how much can hide.
:::

The quick rule is a gift for the back of an envelope: three over the number of tests. Twenty tests, and harm could reach $3/20$, about fifteen in a hundred; a hundred tests, and it drops to $3/100$, three in a hundred.

::: example ex:dlt-nothing-found (What zero tells you)
A screen looks at twenty substances and flags none. The quick rule gives $3/20 = 0.15$; the exact end is $1 - 0.05^{1/20} = 0.139$. Harm could still sit in about fourteen of a hundred. Widen the screen to a hundred substances, still with no flag, and the end falls to $3/100 = 0.03$, about three in a hundred. The clean report on twenty is a far weaker promise than the clean report on a hundred, though both found nothing.
:::

## The more you test, the less can hide

The cap falls as the tests pile up, but it never reaches zero. A handful of clean tests leaves a wide door open; it takes many to narrow it.

::: figure fig:dlt-zero-of-twenty {fig=t3-09-zero-of-twenty width=1}
The largest share of harm that still fits zero signs, against how many tests found nothing. At twenty tests harm could reach about fourteen in a hundred; at a hundred tests, about three. The dashed line is the quick rule, three over the number of tests, which runs just above the exact curve. Computed at about nineteen chances in twenty, no real substance.
:::

So the honest shape of a *no* is a bound, not a zero. "We ran twenty tests and found nothing" is a true sentence and a weak one; "we ran a thousand and found nothing" is the same sentence carrying far more weight. A reader who meets a clean report should ask not only what was found but how many substances were looked at, and how hard.

## And most substances are never tested

There is a last, larger silence. For a yes or a no to mean anything, a test had to be run, and for a great many substances none has been. When Judson and others gathered what the public record held on 9912 chemicals in the environment, drawing on more than two hundred sources, about a third had nothing at all, and only about a quarter had high-quality studies of their harm [@judson2009].

::: figure fig:dlt-known-and-not-known {fig=t3-09-known-and-not-known width=1}
Of 9912 chemicals in the environment, about a quarter had high-quality studies of their harm, a middle part had some information, and about a third had little or none in any public source. Counted by Judson and others 2009. A drawing.
:::

For many substances, then, "nothing found" is not even "we looked and nothing turned up". It is "nobody looked". That is the weakest report of all, and the easiest to mistake for safety. The three gates of @sec:dlt-reach and the small changes that close them are a way to lean less on a test that may never be run. Build the molecule so that a harm cannot pass a gate, and part of the safety sits in the design, not only in the record of testing.

::: figure fig:dlt-check-nothing-found {fig=t3-09-check-nothing-found width=1}
For the questions below. Two reports, each with zero signs found, one resting on twenty tests and one on a hundred. A drawing.
:::

::: check chk:dlt-nothing-found
1. Use the quick rule of three to cap the hidden share of harm for each report. Which report is the stronger one, and by how much?
2. A third report says "no sign in fifty tests". Where does its cap fall, between the other two? Give the quick number.
3. A label reads "no harmful effects known". In one sentence, say why that may mean no test was ever run, and what you would ask before you trusted it.
:::
