---
title: Who Decides?
---

We have told a story: a wall, a corner, a face. It is a good story. But how do you know that it is true? Nobody has ever seen the wall push.

There is another story, and it is as good. Perhaps the metal has no say at all. Perhaps the *last unit of the chain* decides: its own methyl group stands in the way, and so the next unit fits better on the same side.

Both stories give a chain with nearly all groups on one side. How could you tell them apart from the finished plastic? Think about it before you read on. The help comes from an unexpected place: from the *errors*.

## What happens after an error? {#sec:tac-after-error}

::: figure fig:tac-signatures {fig=m1-11-one-error-two-signatures width=1}
One error, and what comes after it. Above the site decides, below the last unit.
:::

Suppose the metal decides. It has a corner, and one unit got in the wrong way. What does the next one do? The corner is as it was. So the next unit goes in correctly, as if nothing had happened. One single tooth of the comb stands on the wrong side, and it has a letter $r$ to its left *and* to its right (@fig:tac-signatures, above).

Now suppose the last unit decides, and it says "do as I do". One unit got in the wrong way. The next one looks at it and follows. And so does the next. The whole rest of the chain stands on the other side, and there is only *one* letter $r$.

So count the errors that come in pairs. That is the whole idea, and the rest is arithmetic.

::: figure fig:tac-coin-or-pattern {fig=m1-11-coin-or-pattern width=1 interactive=coin-or-pattern}
Three rules, and the same twenty lots for each. Let the chain grow unit by unit and count the letters. Drawn by a program, not measured.
:::

Let the chains grow in @fig:tac-coin-or-pattern. Under the rule of the site the letters $r$ come two by two. Under the rule of the end they come singly.

## Two laws {#sec:tac-two-laws}

To test with numbers we need the shares of the pieces of three: $mm$, $mr$ and $rr$.

::: law law:tac-site (If the site decides) {lean="none: a model of shares that are measured"}
Each unit takes the right side with the share $\sigma$, whatever the unit before it did. Then
$$ mm = 1 - 3\sigma(1-\sigma) , \qquad mr = 2\sigma(1-\sigma) , \qquad rr = \sigma(1-\sigma) , $$ {#eq:tac-site}
and therefore
$$ \frac{2\,rr}{mr} = 1 . $$ {#eq:tac-site-test}
:::

::: law law:tac-coin (If the last unit decides) {lean="none: a model of shares that are measured"}
Each unit takes the side of the unit before it with the share $P$. Then
$$ mm = P^2 , \qquad mr = 2P(1-P) , \qquad rr = (1-P)^2 , $$ {#eq:tac-end}
and therefore
$$ \frac{4\,mm\,rr}{mr^2} = 1 . $$ {#eq:tac-end-test}
:::

The second law is a coin for *letters*. Each letter is thrown by itself, with the share $P$ for $m$. That is why $mm$ is simply $P$ times $P$. The first law is a coin for *units*, and then the letters are no longer free of each other.

::: derivation der:tac-site-pentad (From one share to three, and to five) {lean="none: products and sums of shares, written out in full"}
*What we assume.* The site takes the right side with the share $\sigma$ and the wrong side with $1 - \sigma$. It has no memory.

*Three on one side.* All three are right, or all three are wrong:
$$ mm = \sigma^3 + (1-\sigma)^3 = 1 - 3\sigma(1-\sigma) . $$

*In turn.* Right, wrong, right, or wrong, right, wrong:
$$ rr = \sigma^2(1-\sigma) + \sigma(1-\sigma)^2 = \sigma(1-\sigma) . $$
In the last step we took out $\sigma(1-\sigma)$, and what stays in the bracket is $\sigma + (1 - \sigma) = 1$.

*The rest.* The three shares add up to 1, so $mr = 2\sigma(1-\sigma)$. This is twice $rr$, for each $\sigma$.

*Five on one side.* The same again with five:
$$ mmmm = \sigma^5 + (1-\sigma)^5 . $$ {#eq:tac-pentad}

*Backwards.* A paper gives $mm$, and we ask for $\sigma$. From @eq:tac-site, $\sigma(1-\sigma) = (1 - mm)/3$. This is a quadratic equation, and its larger solution is
$$ \sigma = \frac{1 + \sqrt{1 - \tfrac43(1 - mm)}}{2} . $$ {#eq:tac-sigma}
:::

Where is the *coin* of the beginning? Put $\sigma = 1/2$ or $P = 1/2$. Both laws give 25, 50 and 25 percent, and both tests give 1. A coin passes both, because with a coin nobody decides anything.

## Where the numbers come from {#sec:tac-where-from}

How can one count pieces of three in a plastic? With a magnet. The carbon atom of a methyl group sends out a signal in a magnetic resonance spectrum (Volume A2), and the place of its line depends a little on its neighbours. A methyl group in the middle of $mm$ stands near 21.5 ppm, in the middle of $rr$ near 20 ppm [@wang2023].

::: figure fig:tac-spectrum {fig=m1-11-triads-in-a-spectrum width=1}
Three groups of lines for the methyl carbon atom. Above a chain by the coin, below a sample with 87 % of $mm$. The places are from a paper [@wang2023], the heights follow the shares, and the shapes are drawn.
:::

The areas under the three groups are the three shares (@law:shi-area-counts in Volume A2). So the four numbers that this chapter promised are three areas and one more, the area of the line for $mmmm$.

::: example ex:tac-test (Who decides in the box?)
A paper of 2023 has a polypropylene made at one kind of metal site [@barranco2023]. It gives $mm = 87.0\,\%$, $mr = 8.5\,\%$ and $rr = 4.4\,\%$.

*The test of the site.* $2 \times 4.4 / 8.5 = 1.04$.

*The test of the end.* $4 \times 87.0 \times 4.4 / 8.5^2 = 21$.

The first number is close to 1, and the second one is far from it. The site decides. If the last unit had decided, with the same share of $mm$ there would be hardly any $rr$: 0.5 % and not 4.4 %.
:::

Three areas, two divisions, and the second story is out. Is the first one proved with this? No. It has only passed a test in which it could have failed. Then give it a harder one.

## A number that nobody told us {#sec:tac-foretell}

We took $mm$, $mr$ and $rr$ from the paper. From nothing but $mm$ we get $\sigma$, and from $\sigma$ the law foretells the share of *five* on one side. The paper has measured this too.

::: example ex:tac-foretell-mmmm (Foretell five from three)
*First sample.* $mm = 0.870$. So $\sigma = \tfrac12\left(1 + \sqrt{1 - \tfrac43 \times 0.130}\right) = 0.955$.

Then $mmmm = 0.955^5 + 0.045^5 = 0.793$. The paper measured 0.786.
:::

::: example ex:tac-second-sample (The same with another catalyst)
The paper has a second catalyst, and its chains are much longer. Here $mm = 0.895$, so $\sigma = 0.964$ and $mmmm = 0.831$. The paper measured 0.827.
:::

::: figure fig:tac-pentads {fig=m1-11-pentads-foretold width=1}
All nine samples of the paper: the share of $mmmm$ foretold from $mm$ only, against the measured share.
:::

It fits for all nine (@fig:tac-pentads). The largest gap is 1.8 percentage points. But look closely: *all* the points lie a little above the line, and none below. Chance would hardly do this nine times. So there is something small that the simple law does not know. It can be the reading of the areas, or a few units of another kind in the chain. It is not a mixture of good and bad sites: this would push the points *below* the line, as a problem shows (@exr:tac-two-sites). The paper gives no errors for its shares, and so we cannot tell.

::: figure fig:tac-two-models {fig=m1-11-test-of-two-models width=1}
The nine samples between the two laws. The straight line is the site, the curve the end of the chain.
:::

@fig:tac-two-models shows all nine in the field of both laws. How sure is the test? The shares are printed with one digit after the point, and the three add up to between 99.2 and 100.0. If each share is wrong by half a point, the site test of the first sample can come out anywhere between 0.87 and 1.23. That is wide. And the other test is still at least fifteen. So 1.04 is luck, but the *judgement* is not.

::: example ex:tac-how-many-errors (How many errors in a thousand?)
The share of the wrong side is $1 - \sigma$. For the first sample it is $1 - 0.955 = 0.045$: 45 of 1000 units. For the second one it is 36.

Compare this with the 21 % and 17 % of pieces of five that are not $mmmm$. One wrong unit sits in five pieces of five, so it spoils five of them. This is why the shares of $mmmm$ look so much worse than the chains are.
:::

## One kind of site or many? {#sec:tac-one-kind}

There is a second way to look at the metal, and you know it already. If all sites are alike, and each chain comes off by chance, then the law of Flory holds, and the dispersity is 2 (Chapter 5). If there are many kinds of sites, and each kind has its own mean length, the mixture is broader.

::: figure fig:tac-dispersity {fig=m1-11-dispersity-of-one-site width=1}
Dispersity of samples from three papers. The dashed line is one kind of site and nothing but chance.
:::

In @fig:tac-dispersity the catalysts with one kind of site lie between 1.8 and 2.9, round the line [@barranco2023; @xu2019]. Most of the solid ones lie far to the right, one at 16 [@wang2023]. The three open points are one-site catalysts on a filler, a powder of silica in the plastic. They have 4.4 to 4.9. So on the filler the sites are no longer all alike.

But don't read it the other way round. One solid catalyst has 2.4 and looks like a single site in this picture. A number near 2 *allows* one kind of site. It does not show it.

And a warning for the test of the site. It does not see a mixture. At each kind of site $mr$ is twice $rr$, so it is twice $rr$ in the mixture too, and the test gives 1. Only the share of five on one side comes out larger than the law foretells.

::: check chk:tac-decides (Who decides?)
::: figure fig:tac-check-decides {fig=m1-11-check-who-decides width=1}
Three samples with their shares. Made up for this check.
:::

1. Make both tests for A, B and C.
2. Who decides in A? In B?
3. What do you say about C?
4. In which of the three would you find a single $r$ with many $m$ on both sides?
:::
