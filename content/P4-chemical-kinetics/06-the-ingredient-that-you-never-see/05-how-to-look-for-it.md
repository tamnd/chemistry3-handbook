---
title: How to look for it
---

A mouse lives in the kitchen. Nobody has seen it, but some bread is missing every morning. What can you do? You can put out something that it likes, and catch it. You can strew flour on the floor and look for its feet. You can sit in the dark with a lamp. Or you can bring a mouse from outside, let it run, and see if the bread goes in the same way.

People who hunt a hidden substance do these four things, and @fig:nev-four-ways has them on one page. Each of the four can tell you something, and each of them can fool you.

::: figure fig:nev-four-ways {fig=p4-06-four-ways-to-find width=1}
Four ways to look for a hidden substance, with what each one shows and how it can fool you.
:::

## Catch it {#sec:nev-catch}

Add something that eats the hidden substance faster than its usual partners do. If the hidden one is real, the product changes, or the rate does.

You know an example. In P2, nitric oxide went into the gas with the $\ce{N2O5}$, and the decay became 1300 times as fast (@sec:fas-not-the-first). Now you can say more. Which part of the $\ce{NO3}$ does the $\ce{NO}$ catch? At 25 °C the constant of $\ce{NO + NO3}$ is $\qty{2.6e-11}{cm^3/s}$ for a pair of molecules [@atkinson2004, page 1580]. For the closing with $\ce{NO2}$ it is $\qty{1.24e-12}{cm^3/s}$ at 1 bar. So $\ce{NO}$ is 21 times as hungry. With $x = [\ce{NO}]/[\ce{NO2}]$ the caught share is $21x/(1 + 21x)$.

| $[\ce{NO}]/[\ce{NO2}]$ | 0.01 | 0.1 | 1 | 10 |
| --- | --- | --- | --- | --- |
| Share that is caught | 17 % | 68 % | 95 % | 99.5 % |

::: figure fig:nev-catch-it {fig=p4-06-catch-it width=1}
Left, an $\ce{N2O5}$ opens and the $\ce{NO3}$ goes home. Right, an $\ce{NO}$ stands beside it and catches the $\ce{NO3}$. The door of the $\ce{N2O5}$ opens as often as before.
:::

When all are caught, more $\ce{NO}$ does not help. The rate stands still at $k_1[\ce{N2O5}]$, and you have measured the opening by itself. That is the strongest sign: *the rate rises with the catcher and then stops rising*. If the $\ce{NO}$ attacked the $\ce{N2O5}$ directly, the rate would go on rising with it.

How can a catcher fool you? By eating something else as well, or by opening a new way that was not there before. So you try two catchers that have little in common, and you look if both give the same number.

## Mark it {#sec:nev-mark}

Atoms of one element can have different masses. Nitrogen has a common kind with the mass 14 and a rare one with 15, and an instrument that weighs molecules tells them apart. So let us do an experiment in our heads. It stays in the head, because $\ce{NO2}$ damages the lungs (P2, Chapter 6). Think of a bulb with plain $\ce{N2O5}$ and with $\ce{NO2}$ that has the heavy nitrogen, a minute after the two have met.

::: figure fig:nev-marked-atoms {fig=p4-06-marked-atoms width=1}
A plain $\ce{N2O5}$ opens. Its $\ce{NO3}$ meets a marked $\ce{NO2}$ and closes with it. The new $\ce{N2O5}$ has one heavy nitrogen. An experiment in the head.
:::

If the $\ce{N2O5}$ falls apart in one go and never closes again, no heavy nitrogen can get into it. If it opens and closes, the marked atoms turn up in it, and early: a molecule opens after 23 seconds on the average, and it is gone for good only after eight hours. So after a minute most molecules have changed a partner, and the pressure has hardly moved.

This shows something that no rate can show. The rate tells you what is *lost*. The mark tells you what goes *to and fro* without any loss. But look at what the mark does not say. It says that a partner was changed, and it does not say how. Two $\ce{N2O5}$ that meet and swap would also spread the mark. You would find that out by changing the concentration: an opening does not care about it, and a meeting does.

## See it with light {#sec:nev-light}

$\ce{NO3}$ takes in red light, most of all at a wavelength of 662 nm [@atkinson2004, page 1611]. Rates of its steps were measured by watching this light get weaker [@atkinson2004, page 1580]. So why does nobody see it in the bulb of 1921? The stock is too small. There, one in 17 million is $\ce{NO3}$.

What helps is a flash. If you make a lot of B in a moment, it stands far above its steady state, and for a short time there is something to see. @fig:nev-seen-by-light shows such a record. A band comes at once and then goes, and its fall gives the time of stay.

::: figure fig:nev-seen-by-light {fig=p4-06-seen-by-light width=1}
The light that a hidden substance takes in after a flash. The grey band is the noise of the instrument. The fall gives a stay of 20 millionths of a second. Invented.
:::

How can light fool you? It shows *something* with a colour. A dead end can have a colour too: a substance that forms on the side, does nothing, and goes back. To be on the way, the band must fall as fast as the product grows. Chapter 13 builds the instruments for this.

## Make it from another side {#sec:nev-other-side}

If B is on the way from A to C, then B from any other source must turn into C as well, and at the speed that the mechanism needs. For $\ce{NO3}$ this has been done. Other reactions make it, without any $\ce{N2O5}$, and its steps were then measured one at a time [@atkinson2004, page 1580]. The numbers of this chapter for $\ce{NO3}$ come from there.

This is the hardest of the four tests. A mechanism brings a list of steps, and each step brings a constant. Constants that were measured elsewhere, put together, must give the rate of the whole. There is no free number left with which to repair a bad mechanism. For $\ce{N2O5}$ we cannot finish this test here, because we took the constant of step 2 from the rate of the whole (@ex:nev-n2o5).

## Add some of the product {#sec:nev-add-product}

There is a fifth test, and it needs no new substance. Say that the first step sets something free, $\ce{A <=> B + P}$, and that $\mathrm{B} \longrightarrow \mathrm{C}$ follows. The way back now needs a P. So P from outside sends more B home, and the reaction gets *slower*. The five lines give
$$ r = \frac{k_1k_2[\mathrm{A}]}{k_{-1}[\mathrm{P}] + k_2}. $$ {#eq:nev-with-product}

::: figure fig:nev-added-from-outside {fig=p4-06-added-from-outside width=1}
The share of A that is left, with no P at the start and with P from outside. The slower fall is the sign of a way back. Computed with invented constants.
:::

With no P at the start the reaction begins with $k_1$ and becomes slower and slower, because it makes its own brake. A chemist who follows only one run sees a strange order. A chemist who adds P sees the reason. Does this work for $\ce{N2O5}$ with $\ce{NO2}$? No, and @eq:nev-n2o5-law says why: there the $\ce{NO2}$ helps the way on as much as the way back. The test finds nothing, and the hidden substance is there all the same.

## When the search finds nothing {#sec:nev-nothing}

That is a general truth. A search that finds nothing does not say "there is no B". It says "there is less B than I can see". With @eq:nev-stock this can be a useful number. A flow and a limit for the stock give a limit for the stay. If the flow is known, and the instrument sees nothing, then B stays *shorter* than so and so long.

Is there a proof that a hidden substance exists? For a rate law there is none, as you learned in P2 (@sec:fas-two-mechanisms). What you can have is many tests of different kinds that could each have failed and did not. For $\ce{NO3}$ the list is long by now. For others it is short, and a good paper says so.

::: check chk:how-to-look-for-it
1. You add a catcher. The rate doubles. You add ten times as much, and the rate is the same as with the first amount. What do you conclude?
2. A band of light comes after a flash and falls within a microsecond. The product grows over a millisecond. Is the band the hidden substance on the way?
3. Why did we need the heavy nitrogen to see that $\ce{N2O5}$ opens and closes, when we already had the rate?
4. @fig:nev-check-search has three stories and three tests. Which test tells most in which story?
:::

::: figure fig:nev-check-search {fig=p4-06-check-search width=1}
For the check question 4. Three stories on the left, three tests on the right, and no lines between them yet.
:::

You can now foretell a substance, weigh its control and plan a search for it. But all of this was on paper. With two jugs and a bowl you can see a small stock beside a large flow on your own table.
