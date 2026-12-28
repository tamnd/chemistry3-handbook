---
title: How good is good enough?
---

You now know how the ribosome makes few errors, and that care costs GTP and time. How few errors does it make? And why does a cell stop there, and not pay for more?

## How often is it wrong? {#sec:rbs-how-often-wrong}

Most measurements lie between one wrong amino acid in 1000 ($10^{-3}$) and one in 10,000 ($10^{-4}$) for each word [@kramer2007]. These are means. The words differ from one another a great deal, and the data lab of this chapter is about that.

Is this good or bad? Compare it with the other steps on the way from the gene to the protein.

::: figure fig:rbs-ladder {fig=b3-09-ladder-of-errors width=1}
Shares of errors on a scale of powers of ten. Copying and making the message are counted for one letter, loading and the ribosome for one word. The first one is for *E. coli* [@niccum2018], the third one for several bacteria [@traverse2016]. The others are round numbers from collections [@kramer2007; @bionumberserrors2026].
:::

The ladder of @fig:rbs-ladder has a plain order. The copy of the gene is by far the best, with one error in about 5 billion letters. The message is worse by a factor of more than 100,000. The ribosome is the worst of all.

One mark needs a word of care. Loading stands at one in a million, but this is a round number for all kinds together. The hardest case, valine in the place of isoleucine, passes about once in 10,000 times (@sec:cdn-two-looks).

## Chains without a fault {#sec:rbs-faultless}

What does an error of one in 1000 do to a whole chain? Let $f$ be the share of errors for one word. A word is read rightly with the chance $1 - f$. For a chain without a fault all $n$ words must be right, one after the other:
$$ \text{share without a fault} = (1 - f)^n . $$ {#eq:rbs-faultless}

::: example ex:rbs-faultless (Short and long chains)
Take $f = 10^{-3}$. For the chain of 110 amino acids that gives insulin, and for one with 300, the shares are
$$ \qty{0.999}{}^{110} = \qty{0.896}{}, \qquad \qty{0.999}{}^{300} = \qty{0.741}{} . $$

With $f = 10^{-4}$ they are 0.989 and 0.970.

*Back.* For a small $f$ the share is about $\mathrm{e}^{-nf}$. For 300 words that is $\mathrm{e}^{-0.3} = 0.741$. In 1000 chains of this kind there are 300 errors, and they sit in 259 chains. Some chains have two.
:::

Here is the answer to the prediction at the start: 74 %. Did you say 99 %? Then you thought of one word. Did you say 30 %? Then you may have subtracted too much: 300 errors in 1000 chains are not 700 chains with a fault.

::: figure fig:rbs-faultless {fig=b3-09-faultless-chains width=1}
Chains without a fault against the length, for three shares of errors for each word. The dashed lines are at 110 and at 300 amino acids.
:::

Look at the lowest curve of @fig:rbs-faultless. With one error in 100 words nearly all long chains would have a fault. This is what a single test with 12 kJ/mol can do. *So the second test is no luxury.* Without it there could be no long proteins. The longer the proteins of a living thing are, the better its ribosomes must be.

## Why not better? {#sec:rbs-why-not-better}

Then why not one error in a million? Three reasons come together.

**A wrong protein is one of many, and it does not last.** Many changes of one amino acid do little to a protein. If one copy is bad, hundreds of others do the work. After some time the cell takes it apart. An error in the gene is another matter. It gives bad copies as long as the cell lives, and it is handed down. So the care stands where the errors stay. *A cell is most careful with the original and least careful with the throwaway copy.*

**Care costs right ones.** You saw it in @fig:rbs-errors-against-price. A machine that waits longer throws out more right partners after they have paid.

**Care costs time.** In 2012 this was measured for ribosomes of *E. coli* in a tube. The more accurate they were made, the slower they took the right transfer RNA, and the two numbers lay on a straight line [@johansson2012]. In 2019 the wrong amino acids in the proteins of whole cells were found by their mass. They lay more often at places where the ribosome runs fast [@mordret2019].

Now think of a bacterium in a pot of food. The one that divides first wins the pot. If its ribosomes were ten times more careful and half as fast, it would lose against a careless neighbour. If they were careless, too many of its proteins would be useless. Between the two lies a best place, and it is not zero errors. One of the problems lets you compute it for a simple model.

## The machine in one breath {#sec:rbs-one-breath}

Look back at what you have. A machine of RNA holds two ends side by side, and this is enough to join them. It lets every loaded transfer RNA try, and it tests only whether three pairs have the right form. The test is weak. So it is done twice, and a GTP between the two makes the second one count. The bond itself is paid for by the loading. Four phosphate bonds go for each amino acid, and nine out of ten short chains have no fault at $10^{-3}$.

Nobody in this machine knows what a protein is. No part of it can tell alanine from glycine. *And still the text of a gene becomes a protein with the right order, 20 words in a second.*

Many medicines against bacteria act on their ribosomes, because these are built a little differently from ours [@wikipediaribosome2026]. Which substances do this, and how they sit in the machine, is a matter for Volume B25.
