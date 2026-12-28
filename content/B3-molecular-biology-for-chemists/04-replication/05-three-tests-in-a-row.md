---
title: Three tests in a row
---

Now we have two testers. The pocket lets one wrong letter in 100,000 pass, and the second look lets one in 100 of these pass. Neither is anywhere near one in ten billion. And there is only one more to come.

## Multiply {#sec:rpl-product}

::: law law:rpl-product-of-errors (Tests in a row multiply) {lean="none: a rule of chance for tests that do not depend on each other"}
Let the first test let the share $e_1$ of the errors pass, the second one the share $e_2$, and so on. If no test depends on what the others did, the share that passes all of them is the product
$$ e = e_1 \cdot e_2 \cdot e_3 \cdots $$ {#eq:rpl-product}
:::

Go back to your prediction. Three testers with one in a hundred each let $0.01^3$, one in a million, pass. Of a million wrong parts *one* gets out. And three friends who always overlook the same things? They are one tester who is paid three times. Ten thousand parts get out. All depends on the little word "if" in the law. Keep it in mind.

::: figure fig:rpl-three-tests {fig=b3-04-three-tests interactive=three-tests width=1}
A hundred million letters pass three gates. Behind the first one about 1000 wrong letters are left, behind the second one 10, and behind the third one a hundredth of a letter: one in a hundred such batches. On the screen you go from gate to gate.
:::

::: example ex:rpl-three-tests (How many errors in one copy?)
A review gives these shares for *E. coli* [@fijalkowska2012]: the pocket $10^{-5}$, the second look $10^{-2}$, and the third test, which comes in a moment, $10^{-3}$. The product is $10^{-10}$.

One copy has $2 \times 4.64 = 9.28$ million new letters. So
$$ \qty{9.28}{} \times 10^6 \times 10^{-5} = 93 $$
wrong letters go in. After the second look 0.93 are left. After the third test it is 0.00093: one error in about 1100 copies.

*Say it for people.* Eleven hundred bacteria divide, and in one of them one letter is wrong.
:::

## The third test comes later {#sec:rpl-mismatch-repair}

The fork has moved on, and a wrong pair sits in the finished helix. There it makes a small bump, for its outline is not that of a right pair. A protein slides along, finds the bump and calls others. They cut the *new* strand, take out a long piece of it with the wrong letter, and a polymerase fills the gap.

But wait. Look at a wrong pair, say G opposite T. Which of the two is the mistake? *The pair itself does not tell you.* If you repair the wrong one, you have made the mistake for good. In half of all cases you would do harm.

::: figure fig:rpl-which-strand {fig=b3-04-which-strand-is-new width=1}
A wrong pair and two strands. The old one carries small marks, the new one has none yet. So the repair cuts the strand without marks.
:::

*E. coli* has a simple answer. Wherever its DNA has the word GATC, an enzyme puts a methyl group on the A. This takes a while. So for some minutes the old strand has its marks, and the new strand has none yet [@fijalkowska2012]. The repair cuts the strand *without* marks. When both strands have their marks, the chance is over. In most other living things there are no such marks. There the repair seems to find the new strand by its open ends, those of the pieces on the lagging strand for example [@wikipediamismatchrepair2026].

::: definition def:rpl-mismatch-repair (Mismatch repair) {lean="none: a definition of a word, with nothing to prove"}
**Mismatch repair** finds a wrong pair in a finished helix soon after the copying, cuts out a piece of the *new* strand around it, and has it written again.
:::

A wrong letter that also passes this test is copied in the next round, now as a right pair. From then on no machine can find it. It has become a [[mutation>]], and Chapter 5 begins there.

## Take one test away {#sec:rpl-take-away}

Where do the three numbers come from? One does not see a test at work. But one can look at cells in which it is missing. In 2018 a group did this for *E. coli*, and read the whole DNA of many lines of cells after thousands of generations [@niccum2018]. Let $\mu$ be the number of new mutations for one pair and one copying.

| Cells | $\mu$ | Times more | In one copy |
| --- | ---: | ---: | ---: |
| all three tests | $2.1 \times 10^{-10}$ | 1 | 0.001 |
| no mismatch repair | $2.4 \times 10^{-8}$ | 120 | 0.11 |
| no second look | $8.4 \times 10^{-7}$ | 4000 | 3.9 |
| neither of the two | $1.25 \times 10^{-6}$ | 6000 | 5.8 |

::: figure fig:rpl-one-test-away {fig=b3-04-one-test-taken-away width=1}
The four rates of the table, on an axis where each step is a factor of ten. The pale bar is what the law of the product would give when both tests are missing.
:::

::: example ex:rpl-one-test-less (Is the law right?)
Read the table with the law in your hand. Without mismatch repair the rate goes up 120 times, so this test lets one in 120 pass. Without the second look it goes up 4000 times, so that one lets one in 4000 pass. If the two do not depend on each other, cells without both should have
$$ 120 \times 4000 = \qty{480000}{} $$
times as many errors. They have 6000 times as many. *The law fails, by a factor of 80.*

Why? Look at the third row. Without the second look so many wrong pairs come out of the fork that the repair cannot follow. It is flooded, and most errors go past it. So this row has lost not one test but nearly two.
:::

This is a good lesson in the word "if". The product in @ex:rpl-three-tests holds for a cell in which each tester has little to do. Take one away, and the others do not stay as they were. In the paper itself a second hint of this stands: on poor food, where the cells grow slowly, the cells without the second look have far fewer errors [@niccum2018].

And you should know that the sources do not agree on the first number. The review says $10^{-5}$ for the pocket. The cells that have lost both other tests make 1.25 errors in a million, eight times fewer. Perhaps the pocket is better than in the glass. Perhaps something still helps in these cells. A careful sentence is this one: *all three together give about $10^{-10}$, and each part is known to a factor of ten.*

::: check chk:rpl-two-tests
::: figure fig:rpl-check-two-tests {fig=b3-04-check-two-tests width=1}
Four imaginary kinds of cells, with and without two tests P and Q. The bars show the errors in a billion letters.
:::

1. How many times better does test P make the copy in @fig:rpl-check-two-tests, when Q is there? And when Q is missing?
2. Do P and Q depend on each other?
3. Suppose that Q is flooded as soon as P is missing. Which bar changes, and does it go up or down?
:::
