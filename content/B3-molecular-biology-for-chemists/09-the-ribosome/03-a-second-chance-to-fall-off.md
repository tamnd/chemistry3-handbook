---
title: A second chance to fall off
---

Dozens of kinds of loaded transfer RNA drift through the cell, and nearly all of them are wrong for the word in place A. The ribosome has no eyes and no list. It has only pairs of letters, and pairs of letters hold weakly. How can such a poor judge be right 999 times out of 1000, or even more often?

## Nearly right {#sec:rbs-nearly-right}

Most of the wrong ones are no problem. If two of three letters do not fit, almost nothing holds the transfer RNA, and it is gone. The danger comes from a few that are *nearly* right.

::: figure fig:rbs-nearly {fig=b3-09-right-wrong-nearly width=1}
The word UUC and three transfer RNAs. The letters above stand from 3′ to 5′. Below is the first pair with its atoms, as it would stand in a free helix. The dashed lines mark the places of the sugars in a usual pair.
:::

Look at the middle picture of @fig:rbs-nearly. The word is UUC and it means phenylalanine. The transfer RNA carries leucine. Two of its letters pair well. At the first letter G meets U, and this pair also has two hydrogen bonds. It is the same pair that is allowed at the third letter of a word (@sec:cdn-wobble). Here, at the first one, it would be an error.

The ribosome does not count bonds. It feels whether the three pairs have the usual form, with the sugars in the usual places. A shifted pair fits less well, so this transfer RNA is held less well, and it falls off sooner. *Sooner, but not at once.* That is the whole trouble.

## One test {#sec:rbs-one-test}

We make it as plain as possible. A partner sits in place A. Two things can happen to it. It falls off, or it goes on into the chain. Which of the two comes first is a matter of chance, and the faster one comes first more often.

::: figure fig:rbs-in-and-out {fig=b3-09-in-and-out width=1}
One test with invented rates. The nearly right partner comes in as easily as the right one, and it goes on as easily. It only falls off 100 times as fast.
:::

Look at the two last boxes of @fig:rbs-in-and-out. Of 11 right ones one goes on, and ten fall off first. Of 1001 nearly right ones one goes on. So the ribosome prefers the right one by a factor of $1001/11 = 91$. The factor in the falling off is 100, so nearly all of it is used.

Now make the ribosome hurry. Let both go on with 1000 per second in place of 1. Of the right ones 99 % go on. Of the nearly right ones it is one half. The factor is now 2, and the care is gone. *A test needs time, for only time shows who falls off.*

And if it takes all the time in the world? Then the factor becomes 100 and no more. This limit has nothing to do with how clever the machine is. It comes from the energy. If a nearly right partner is held less well by $\Delta\Delta G$, and nothing else is different, the best share of errors is
$$ f = \mathrm{e}^{-\Delta\Delta G / RT} $$ {#eq:rbs-one-test}
for equal numbers of both (@eq:dhm-share-of-errors). At 37 °C a share of 1 in 100 needs 12 kJ/mol, and a share of 1 in 10,000 needs 24 kJ/mol. One shifted pair does not give so much.

## Look again {#sec:rbs-look-again}

In 1974 John Hopfield saw a way around the limit. It needs no better test. It needs the same poor test *twice* [@hopfield1974].

::: figure fig:rbs-second-chance {fig=b3-09-second-chance interactive=second-chance width=1}
Two tests with a payment between them. In each test half of the right partners fall off, and the nearly right ones fall off 100 times as fast. On the screen you go through it step by step, and you can change how patient the machine is.
:::

Follow @fig:rbs-second-chance. There are 10,000 of each kind at the start.

1. **First test.** Half of the right ones fall off, and 5000 are left. Of the nearly right ones 99 are left, because they fall off 100 times as fast.
2. **Payment.** Each one that is still there costs a GTP. The GTP is cut, and there is no way back. The machine is now in a new state.
3. **Second test.** The partner is still held by the same three pairs, and it can fall off once more. Of 5000 right ones 2500 are left. Of the 99 nearly right ones it is 1.

The first test gave about 1 error in 50. Both together give 1 in 2550. The two shares are multiplied, as in the law of @sec:rpl-product. With more patience it would be 1 in 100 and 1 in 10,000.

::: definition def:rbs-kinetic-proofreading (Kinetic proofreading) {lean="none: a definition, with nothing to prove"}
**Kinetic proofreading** is a way to use one difference in energy more than once. Between two tests lies a step that costs energy and does not run back. After it, a wrong partner gets a new chance to fall off.
:::

Jacques Ninio found the same idea by himself and wrote about it in 1975. He put the weight on the delay: a step that takes time makes the difference larger [@ninio1975].

::: law law:rbs-two-chances (Two chances multiply) {lean="none: a statement about rates, derived below from two assumptions"}
Let a wrong partner be held less well than the right one by $\Delta\Delta G$, and let nothing else differ. One test lets at best the share $\mathrm{e}^{-\Delta\Delta G/RT}$ of the errors pass. Two tests with a step between them that does not run back let at best the square of it pass:
$$ f = \mathrm{e}^{-2\,\Delta\Delta G / RT} . $$ {#eq:rbs-two-tests}
This gain has to be paid, because a step that does not run back uses energy.
:::

::: derivation der:rbs-two-chances (Why the square) {lean="none: a quotient of rates and its limit, too short for a formal proof"}
Let a right partner fall off with the rate $k$ and a wrong one with $D\,k$, where $D = \mathrm{e}^{\Delta\Delta G/RT}$. Both go on with the rate $m$.

*One test.* The share that goes on before it falls off is
$$ p = \frac{m}{m + k} \quad \text{for the right one,} \qquad q = \frac{m}{m + D k} \quad \text{for the wrong one.} $$
If both come equally often, the share of errors is
$$ \frac{q}{p} = \frac{m + k}{m + D k} . $$
For a patient machine $m$ is much smaller than $k$, and what is left is $1/D$.

*Two tests.* Those that enter the second test have passed the first one, and none of them can go back. So $p^2$ of the right ones and $q^2$ of the wrong ones pass both. The share of errors is $(q/p)^2$, and for a patient machine it is $1/D^2$.

*What was assumed.* Nobody enters the second room except through the first one. If this fails, the square fails too. We look at it now.
:::

::: example ex:rbs-one-test-two-tests (One test and two)
A nearly right partner is held less well by 12 kJ/mol. What is the best share of errors at 37 °C, with one test and with two? Here $RT = 2.579\ \text{kJ/mol}$, so
$$ f_1 = \mathrm{e}^{-12/\qty{2.579}{}} = \qty{0.0095}{} = \qty{0.95}{}\ \% . $$

With two tests it is the square:
$$ f_2 = \qty{0.0095}{}^2 = \qty{9.1}{} \times 10^{-5} = \qty{0.009}{}\ \% . $$

*Back.* One in 105 and one in 11,000. For the second number one test would need 24 kJ/mol. The machine gets it without a single new hydrogen bond.
:::

## What the GTP buys {#sec:rbs-what-gtp-buys}

Why does one have to pay? Could one not build two tests in a row and save the GTP? Try to build it.

::: figure fig:rbs-without-paying {fig=b3-09-without-paying width=1}
The same two rooms, with a payment and without one. The numbers are the share of nearly right partners, for a patient machine and $D = 100$.
:::

A door between molecules has no attendant. If one can go out by it, one can also come in. In the right half of @fig:rbs-without-paying nobody pays, so all doors go both ways. Wrong partners now come into room 2 by the back door, without any first test. When all is at rest, the share in room 2 depends only on how well a partner is held *there*. It is 1 in 100 again. The first room was for nothing.

The GTP changes this. With it a partner is brought into room 2 so that the way back is as good as shut. The energy does not go into the bond, and it does not tell right from wrong. Every partner pays the same. *It buys a direction.* And only with a direction is the second test a new test.

You have seen this before. The enzyme that loads isoleucine looks twice, and it pays with ATP (@sec:cdn-two-looks). The enzyme that copies DNA steps back and cuts a letter off, and that costs a letter that was paid for (@sec:rpl-product). It is one idea in three machines.

What is the right price? A patient machine makes few errors. But it also loses many right partners after they have paid.

::: figure fig:rbs-errors-against-price {fig=b3-09-errors-against-price width=1}
Errors against the price, for $D = 100$. Here the first test has all the time that it needs, and only the later ones are in a hurry. At the dot half of the right partners fall off in the second test.
:::

In @fig:rbs-errors-against-price each curve falls steeply and then goes flat. The first bit of care is cheap. The last bit costs more and more, and a wall stands at $1/D^2$. For a tiny share of errors a third test is better than more patience with two.

## Is this how the ribosome does it? {#sec:rbs-is-it-so}

An idea on paper is no proof. Does a ribosome indeed throw away partners that have paid? In 1977 Robert Thompson and Peter Stone looked. They gave ribosomes a message of nothing but U and tested loaded transfer RNAs of several kinds. With most wrong kinds nothing was paid: they left before the GTP was cut. But transfer RNAs for leucine and isoleucine, which fit at two letters, did something odd. *GTP was cut, and yet the transfer RNA did not stay* [@thompson1977]. That is a partner that passes the first test and fails at the second one.

Later the single steps were timed, and the picture became richer. In a study of 2004 the two tests gave about equal shares. But the first one did not work as in our model. A nearly right partner was held 350 times less well, and the ribosome made no use of it. It had no time for this, because with the right partner it cut the GTP so fast. It used something else: with the right partner the GTP was cut 650 times faster [@gromadski2004]. The right one is not only held better. It is also sent on faster.

So take our model for what it is. It shows why two tests with a payment beat one, and this part was found. The rates in our figures were invented, and the real ribosome has one more trick.

::: note {for=teachers}
A class can act this out. Two doors, a helper at each door with a die, and a pile of paper coins between the doors. The paper lab at the end of this chapter has the rules and the numbers.
:::

::: check chk:rbs-gtp
::: figure fig:rbs-check-gtp {fig=b3-09-check-take-gtp-away width=1}
Three changed machines. The grey balls are the chain.
:::

1. In A of @fig:rbs-check-gtp the GTP cannot be cut. What happens to the protein?
2. In B nobody can leave room 2. How many errors do you expect, compared with the unchanged machine?
3. In C a partner goes from room 2 into the chain in no time. This machine is faster. What is lost?
:::
