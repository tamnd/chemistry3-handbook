---
title: Problems
---

All cells, samples and enzymes without a source are invented for this page. Take 4.64 million pairs for *E. coli*, 1000 letters in a second for a fork, and 10.5 pairs for a turn.

## First steps

::: exercise exr:rpl-five-doublings {level=1 kind=computation}
Cells with heavy DNA grow in light food. All of them divide in step.

1. What share of the DNA is in the middle band after five doublings?
2. After how many doublings is this share below one percent for the first time?
3. How many heavy strands are there after ten doublings, if there were 1000 heavy helices at the start?
4. A sample has 12.5 percent in the middle band. How old is it?
:::

::: exercise exr:rpl-wrong-fork {level=1 kind=context views=true}
::: figure fig:rpl-problem-fork {fig=b3-04-problem-wrong-fork width=1}
A fork that moves to the right, from a poster. One thing is wrong.
:::

1. Which new strand in @fig:rpl-problem-fork cannot exist like this? Say it with the words "3′ end".
2. Draw the lower lane as it should be, with two pieces, their primers and all ends.
3. What would an enzyme have to do to make the strand as the poster has it?
:::

::: exercise exr:rpl-seams {level=1 kind=computation}
1. One copy of *E. coli* is made with pieces of 1500 letters. How many seams does it have?
2. Human chromosome 11 has about 135 million pairs [@wikipediachromosome112026]. How many seams are there with pieces of 150 letters?
3. One seam in a million stays open. How many copies of chromosome 11 have an open seam?
4. Why does the leading strand have hardly any seams?
:::

::: exercise exr:rpl-after-two-tests {level=1 kind=computation}
Take $10^{-5}$ for the pocket, $10^{-2}$ for the second look and $10^{-3}$ for the mismatch repair.

1. What share of errors is left after the first two tests?
2. A human cell copies 6.2 billion pairs. How many wrong letters are there after each of the three tests?
3. The gene of insulin has 1431 pairs. In how many copies of this gene do you expect one error at the end?
4. Which test would you keep if you could have only one? Why is the answer easy with these numbers?
:::

## Two ideas at once

::: exercise exr:rpl-if-mixed {level=2 kind=context views=true}
Suppose that the plan *mixed* were true, and that old and new pieces were always spread evenly.

1. Where does the band stand after 1, 2, 3 and 4 doublings? Give it as a part of the way from light to heavy.
2. Draw the five tubes, from 0 to 4 doublings, beside those of the plan *half*.
3. After how many doublings do the two plans begin to differ?
4. Somebody heats the DNA after one doubling so that its strands part, and spins the single strands. What does each plan foretell now? Why is this test stronger than the first one?
:::

::: exercise exr:rpl-heavy-carbon {level=2 kind=computation}
Somebody plans the experiment again, with ¹³C *and* ¹⁵N in the food. A pair of A and T has 20 carbon atoms and a pair of G and C has 19. Each ¹³C is heavier by 1.003 g/mol. Take 51 percent of G and C and 882 g/mol for a pair with its caesium.

1. How many carbon atoms does a pair have in the mean?
2. How much heavier is a pair now, in g/mol and in percent?
3. By how much does the density change, if light DNA has $\qty{1.71}{g/cm^3}$?
4. How many times farther apart are the bands than with nitrogen only? What is the price of this?
:::

::: exercise exr:rpl-wide-pocket {level=2 kind=context}
By a change in its gene a polymerase has a pocket that is a little too wide.

1. Why does it now make more mistakes, although no hydrogen bond has changed?
2. Does it become slower or faster? Give a reason for each.
3. Some enzymes of the cell do have such wide pockets. They copy a template with a damaged letter, where the usual enzyme stands still [@fijalkowska2012]. Why is it a good plan that they add only a few letters and then leave?
4. A letter without hydrogen bonds, but with the shape of T, is given to both enzymes. Which one makes better use of the shape?
:::

::: exercise exr:rpl-why-rna {level=2 kind=context}
The primers in a cell are RNA, and all of them are taken out again. That looks like a detour.

1. The first letter of a primer has no neighbour at its 5′ side that holds it in place. What does this mean for its errors?
2. How does it help that the first letters are of another kind than the rest?
3. Name the atom by which an enzyme can tell a letter of RNA from one of DNA (@sec:dna-rna-breaks).
4. In a long chromosome that is not a ring, the last primer sits right at the tip of a strand. What is the trouble when it is taken out?
:::

::: exercise exr:rpl-poor-food {level=2 kind=data}
A group measured the new mutations in *E. coli* for one pair and one copying, in units of $10^{-8}$ [@niccum2018].

| Cells | Food | $\mu / 10^{-8}$ |
| --- | --- | ---: |
| all tests | rich | 0.021 |
| no mismatch repair | rich | 2.4 |
| no second look | rich | 84 |
| no second look | poor | 15 |

1. How many times more mutations are there without the second look, on rich food?
2. How many errors are there in one copy of 4.64 million pairs for each line?
3. On poor food the cells grow slowly. How many times fewer errors do the cells of the last line have than those above it?
4. Which of the three tests could do its work better in a slow cell? Give one reason, and one measurement that would test it.
:::

::: exercise exr:rpl-turning {level=2 kind=computation}
1. How many turns in a minute does the helix make in front of a fork? Compare it with the engine of a car, which makes about 3000.
2. How many turns are taken out of the whole ring in one copy?
3. If no enzyme took the twist away and all of it stayed in the DNA in front of the fork, what would happen after some thousand pairs?
4. Why does this trouble not come up with a zip in a jacket?
:::

::: exercise exr:rpl-cut-by-water {level=2 kind=context views=true}
In the second place of the enzyme, water cuts off the last letter.

1. Draw the last bond of the strand: carbon 3′ of the last but one letter, its oxygen, the phosphorus, and the oxygen that leads to carbon 5′ of the last letter.
2. Draw water and the two arrows. Which bond must break, so that a 3′ OH group is left?
3. What leaves: a letter with one phosphate, or one with three?
4. Compare your drawing with @fig:rpl-two-magnesiums. Which of the two reactions is the other one backwards? (Careful!)
:::

## A long evening

::: exercise exr:rpl-gain-formula {level=3 kind=derivation}
A right end goes on with the rate $k$ and is cut with the rate $k_\mathrm{r}$. A wrong end goes on with the rate $k/s$, where $s$ is larger than 1, and is cut with the rate $k_\mathrm{w}$.

1. Write the share $L$ of the right ends that are cut, and the share $P$ of the wrong ends that stay.
2. Take $k_\mathrm{r} = k_\mathrm{w} = c$, so that the cutting place makes no difference at all between right and wrong. Show that
$$ P = \frac{1 - L}{1 - L + sL} . $$
3. With $s = 1000$, how small is $P$ when you accept a loss of 5 percent? And 50 percent?
4. What does it tell you that this works although the cutting place treats right and wrong ends alike?
:::

::: exercise exr:rpl-price-in-atp {level=3 kind=estimation}
The enzyme cuts out one right letter in twenty. To load a letter with one phosphate up to three again, a cell pays two ATP.

1. How many right letters are cut for nothing in one copy of *E. coli*?
2. How many ATP does this cost?
3. The letters of the copy itself must be loaded, too, with two ATP each. What part of this is the cost of the second look?
4. Without the second look a copy has about four errors, and with it 0.001. Many of the errors do no harm, some do. Is the price high or low? Argue with a number.
:::

::: exercise exr:rpl-seventy {level=3 kind=estimation}
In 1548 children, 108,778 changes were found that neither parent had [@jonsson2017].

1. How many are there in one child?
2. A child gets 6.2 billion pairs from its parents. Take 100 copyings in a row between one generation and the next, for both parents. This number is invented. How many errors for one pair and one copying do you get?
3. Compare with *E. coli*.
4. Give two reasons why "the rate for one copying" is not one number for a human being.
:::

::: exercise exr:rpl-no-goal {level=3 kind=context}
A text of $N$ letters is copied, and each letter is wrong with the chance $e$. For a small $e$ the share of copies without any mistake is about $2.718^{-eN}$.

1. Compute this share for $N = 100$ and $e = 0.01$.
2. Do the same for $N = 9.28 \times 10^6$, with $e = 10^{-5}$ and with $10^{-10}$.
3. How small must $e$ be for a text of 6 billion letters, so that a third of the copies are perfect?
4. The first living things had no enzymes of today. What can you say about the length of their texts?
5. Would $e = 0$ be best? Think of what Chapter 5 calls a mutation, and of a world that changes.
:::

::: exercise exr:rpl-one-in-ten {level=3 kind=derivation}
In each round of a culture one helix in ten is not copied, by chance, and the other nine are. At the start there is one unit of heavy helices. Then the food is light.

1. Show that the amount of DNA after $n$ rounds is $1.9^n$ units.
2. Show that the heavy helices are $0.1^n$ units.
3. Count the heavy *strands*, and show that the middle band has $2(1 - 0.1^n)$ units.
4. Compute the three shares after one and after two rounds.
5. After the first round the heavy band has not fully gone. Does this speak for the plan *whole*? What else would you have to see?
:::
