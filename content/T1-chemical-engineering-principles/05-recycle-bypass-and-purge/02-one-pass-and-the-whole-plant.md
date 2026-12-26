---
title: One pass and the whole plant
---

Follow one molecule of nitrogen. It comes through the gate, goes through the mixing point and enters the reactor. There it has a chance of one in five to react. It has bad luck. So it leaves the reactor, passes the place where the ammonia is taken out, and comes round again. Now what is its chance?

It is one in five, as before. The molecule does not remember that it was here. There is no queue in which it moves up.

## Five rounds and ten {#sec:rec-five-rounds}

::: figure fig:rec-rounds-add-up {fig=t1-05-rounds-add-up width=1 interactive=rec-follow-one-through-the-loop}
The share of the gas that has reacted after each round, with one fifth in each pass. The moving version sends a hundred molecules round, and you watch a marked one.
:::

::: example ex:rec-follow-one (How much is used after five rounds?)
*The question.* In each pass 20 percent of the gas that enters the reactor reacts. All that has not reacted comes back. What share of a portion of fresh gas is used after 5 rounds, and after 10?

*Do not count what reacts. Count what is left.* After one round 0.80 of the portion is left. After two rounds it is 0.80 of this: $0.80 \times 0.80 = 0.64$. After five rounds
$$ \qty{0.80}{}^5 = \qty{0.328}{} $$
is left, so 67.2 percent are used. After ten rounds $0.80^{10} = 0.107$ is left, and 89.3 percent are used.

*Check with the parts.* What reacts in the rounds 1 to 5 is 20, 16, 12.8, 10.24 and 8.192 percent of the portion. The sum is 67.2 percent. It agrees, and we have not used it before.
:::

Did you expect 100 percent after five rounds, because five times 20 is 100? In the first round 20 percent react. In the second round it is 20 percent *of what came back*, and this is less. @fig:rec-rounds-add-up shows how the steps shrink. The curve comes as close to 100 percent as you like, and it takes more and more rounds for it.

::: figure fig:rec-thousand-molecules {fig=t1-05-thousand-molecules width=1}
A thousand molecules enter together. The bars show how many of them react in each round.
:::

How many rounds does a molecule need? @fig:rec-thousand-molecules has a thousand of them. Two hundred react in their first round. About nine of them react only in round 15, and some come later still. There is no fixed number, but there is a mean, and it is 5. That fits the chance of one in five: who throws a die waits six throws for a six, on the average.

## Two shares for one plant {#sec:rec-two-shares}

Now you can see why two people in one plant can quarrel about a number. One says: "We use a fifth." The other says: "We use nine tenths." Both are right. They have drawn different lines.

::: figure fig:rec-two-conversions {fig=t1-05-two-conversions width=1}
Two lines for the same plant. The small one goes round the reactor, the large one round everything. Each of them has its own share.
:::

::: definition def:rec-single-pass-conversion (Single-pass conversion) {lean="none: a definition of a ratio, with nothing to prove"}
The **single-pass conversion** is the conversion for a line round the reactor: what is used up in the reactor, divided by what enters the reactor. The *overall conversion* is the one for the line round the whole plant: what is used up in the plant, divided by what comes in with the fresh feed.
:::

What is used up is the same amount in both of them (@fig:rec-two-conversions). It happens in the reactor and nowhere else. What differs is the number below it. In our plant 90 mol are used. Before the reactor there are 450 mol of nitrogen and hydrogen, and $90/450 = 0.20$. In the fresh gas there are 99 mol, and $90/99 = 0.91$.

From now on $X$ is the share of one pass, unless we say another word beside it. Whenever somebody gives you a conversion without saying of what, ask.

An article in Wikipedia gives about 15 percent for a pass in ammonia plants, and about 97 percent for the whole [@wikipediahaberprocess2026]. Our 20 percent is a round number of the same kind.

## When a little gets lost {#sec:rec-little-lost}

So far everything came back. Let a part leave the loop in each round. Of the gas that has not reacted, the share $r$ comes back, and the rest is gone. For example $r = 0.975$ means that 1 part of 40 leaves.

::: theorem thm:rec-rounds (What the whole plant uses)
A plant is steady. In each pass the share $X$ of what enters the reactor reacts, with $0 < X \leq 1$, and the share $r$ of the rest comes back, with $0 \leq r \leq 1$. Then the plant uses
$$ X_\mathrm{plant} = \frac{X}{1 - (1 - X)\,r} $$ {#eq:rec-rounds}
of its fresh feed.
:::

::: lean thm:rec-rounds
**A computer checked this.** Lean checked that the steady loop has exactly one stream into the reactor, and that the plant then uses the share of @eq:rec-rounds. The sum of what reacts in all the rounds, one after the other, gives the same number. That the shares $X$ and $r$ are the same in each round went in as it is.
:::

Where does it come from? Let one mole of fresh feed come in, and call $n$ what enters the reactor. This is the fresh mole and what comes back: $n = 1 + r\,(1 - X)\,n$. So $n = 1/(1 - (1 - X)\,r)$. In the reactor $Xn$ is used, and that is @eq:rec-rounds.

Try the two ends. With $r = 0$ nothing comes back, and the plant uses $X$, the share of one pass. With $r = 1$ all comes back, and the plant uses everything, however small $X$ is. A bad reactor in a tight loop uses all of its gas. What does it pay for that? The stream $n$ gets large. With $X = 0.2$ it is 5 times the feed, and with $X = 0.02$ it would be 50 times the feed. All pipes, pumps and heaters of the loop must be built for it.

With $X = 0.2$ and $r = 0.975$ the plant uses
$$ \frac{\qty{0.2}{}}{1 - \qty{0.8}{} \times \qty{0.975}{}} = \frac{\qty{0.2}{}}{\qty{0.22}{}} = \qty{0.909}{} , $$
nine tenths. Here are the two numbers of the opening question.

## Why not more in one pass? {#sec:rec-why-not-more}

::: figure fig:rec-why-not-more-in-one-pass {fig=t1-05-why-not-more-in-one-pass width=1}
What this chapter takes as given, and where the reasons are.
:::

You may ask why nobody builds a reactor that uses all the gas at once. It is a good question, and it does not belong to a balance. A balance tells you what follows from a share of 20 percent. It does not tell you where the 20 percent come from (@fig:rec-why-not-more-in-one-pass). Some reactions stop on their way, because the product turns back as fast as it forms. Volume P2 has this in its Chapter 5. How the real plant is built is told in Volume T4.

::: figure fig:rec-check-two-conversions {fig=t1-05-check-two-conversions width=1}
Check question. Four sentences about plants. Which line does each of them mean, the small one or the large one?
:::

::: check chk:rec-one-pass
1. Answer the question of @fig:rec-check-two-conversions.
2. In each pass half of the gas reacts, and all the rest comes back. What share is used after three rounds?
3. A molecule has gone round nine times and has not reacted. What is its chance in round ten, with $X = 0.20$?
4. A plant has $X = 0.10$, and nothing gets lost. What share of the feed does it use, and how many times the feed enters the reactor?
:::
