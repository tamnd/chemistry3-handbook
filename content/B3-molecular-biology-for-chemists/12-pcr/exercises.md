---
title: Problems
---

All glasses without a source are invented for this page. When nothing else is said, take a yield of 1.

## First steps

::: exercise exr:pcr-twenty-cycles {level=1 kind=computation}
A glass has 50 double strands with the right text.

1. How many are there after 20 cycles?
2. How many with a yield of 0.9? And with 0.8?
3. What part of the best result do you get with 0.9?
4. How many more cycles would the glass with 0.9 need to catch up?
:::

::: exercise exr:pcr-eight-cycles {level=1 kind=computation}
You begin with one double strand.

1. How many double strands are there after eight cycles, and how many of them have two set ends?
2. How many long single strands with one set end are there?
3. In which cycle are more than nine tenths of the double strands short ones for the first time?
4. You begin with 1000 double strands and not with one. Does the answer to part 3 change?
:::

::: exercise exr:pcr-which-end {level=1 kind=context views=true}
Here is a piece of the gene of insulin with the place of the right primer, and some letters around it.

5′-AGCCGCAGCCTTTGTGAACCAACACCTGTG-3′

1. Write the other strand under it, with its ends.
2. The right primer is AGCCTTTGTGAACCAACACC. On which of the two strands does it sit? Draw it there as an arrow.
3. Which letter does the enzyme add first?
4. A student orders the primer as CCACAACCAAGTGTTTCCGA, "because the lower strand is read from the other side". What did the student write? Does this word have a place in the piece?
:::

::: exercise exr:pcr-five-cycles {level=1 kind=computation}
Two glasses with the same mixture cross the line at 19.3 and at 24.3.

1. Which one had more?
2. How many times more, with a yield of 1, of 0.9 and of 0.8?
3. You do not know the yield. What can you say with a good conscience?
:::

## Two ideas at once

::: exercise exr:pcr-word-in-e-coli {level=2 kind=computation}
The genome of *E. coli* has 4.64 million pairs.

1. How often do you expect a given word of 18 letters in it by chance? Count both strands.
2. What is the least length at which you expect less than one match?
3. For the human genome the least length was 17. Why do you need only a few letters more for a text that is 660 times as long?
4. Name one reason why a real genome does not follow this count.
:::

::: exercise exr:pcr-two-bands {level=2 kind=data views=true}
::: figure fig:pcr-problem-bands {fig=b3-12-problem-two-bands width=1}
Copies from three glasses, sorted by length. Short ones run farther down. Invented for this page.
:::

All three glasses in @fig:pcr-problem-bands had the two primers of our gene.

1. What was in glass 1, and what in glass 2?
2. Glass 3 shows both lengths. Give two explanations.
3. In glass 3 both bands shine with the same strength. The dye counts pairs. Which copies are more in number, and by how much?
4. Both began with the same number of molecules. Give one reason why the short copies may win over the long ones.
:::

::: exercise exr:pcr-yield-from-a-ladder {level=2 kind=data}
A ladder in one run gives these crossing points.

| Copies | 1000 | 10,000 | 100,000 | 1,000,000 |
| --- | ---: | ---: | ---: | ---: |
| $C_\mathrm{q}$ | 25.4 | 21.8 | 18.2 | 14.6 |

1. What is the slope, and what is the yield?
2. An unknown glass crosses at 20.0. How many copies did it have?
3. Another unknown glass crosses at 31. Why should you be careful with it?
4. Real points do not lie on a line so well. Which of your two answers suffers more from this?
:::

::: exercise exr:pcr-wrong-primer {level=2 kind=context views=true}
Look again at the bad primer GCATTGTTCCACAATGCCAC in @fig:pcr-folds.

1. Draw the strand folded. Which letters pair, and which are free?
2. At 57 °C its fold is worth about nothing: $+0.2$ kJ/mol. Which share of the strands is folded?
3. At 37 °C the fold holds with 12.7 kJ/mol. One strand in how many is open?
4. The 3′ end of the primer stays free in this fold. Why does this not save it?
5. The good left primer folds too. Why does nobody mind?
:::

::: exercise exr:pcr-long-copies-with-faults {level=2 kind=computation}
The copies of our gene have 1024 letters. An enzyme makes one error in 9000 letters.

1. What is the chance that one new strand has no new fault?
2. Which share of the strands is without a fault after 30 cycles?
3. How many faults does a strand have in the mean?
4. Which share is it with an enzyme that errs once in 100,000 letters?
5. You read the whole crowd of copies at one letter. How large is the share that is wrong there with the first enzyme?
:::

::: exercise exr:pcr-mean-of-one {level=2 kind=computation}
When a great number of molecules is dealt to a great number of glasses, with $m$ molecules for each glass in the mean, a share $\mathrm{e}^{-m}$ of the glasses stays empty.

1. There is one molecule for each glass in the mean. Which share of the glasses has none?
2. How large must the mean be, so that a glass is empty in less than one case in twenty?
3. A sample is dealt to 20,000 small drops, and 14,000 of them stay dark. How many molecules were there?
4. Only 6000 drops shine. Why is the number of molecules larger than this?
:::

::: exercise exr:pcr-odd-curve {level=2 kind=data}
::: figure fig:pcr-problem-odd {fig=b3-12-problem-odd-curve width=1}
Two glasses on a log scale. Both cross the line at cycle 25. Invented for this page.
:::

1. By which factor does each of the two glasses in @fig:pcr-problem-odd grow in a cycle?
2. Both have the same crossing point. Did they begin with the same number of copies?
3. How many times more did the slow glass have at the beginning?
4. A program takes both glasses as equal, for it looks only at the crossing point. Which picture would you want to see from every paper that reports such numbers?
:::

::: exercise exr:pcr-tell-a-friend {level=2 kind=context}
A friend reads: "The laboratory found DNA of a trout in the water of the lake with PCR."

1. Write *one* sentence that says what the laboratory saw in the glass.
2. Your friend concludes that a trout lives in the lake. Give two other ways in which the text could have come there.
3. The next lake says "no". Give two reasons other than "no trout".
4. Now tell the whole matter in two sentences that your friend can keep.
:::

## A long evening

::: exercise exr:pcr-derive-the-count {level=3 kind=derivation}
Derive @law:pcr-short-ones.

1. How many single strands are there after $n$ cycles, if each one is copied in each cycle?
2. Show that the number of long strands with one set end is $2n$.
3. How many short strands follow from this?
4. Each short strand was written on a long pattern or on a short one. Show that the double strands with two short partners number $2^n - 2n$.
5. The first such pairs come in cycle three. Which line of your derivation says this?
:::

::: exercise exr:pcr-derive-the-ladder {level=3 kind=derivation}
1. Begin with @eq:pcr-at-the-line and derive the straight line of @eq:pcr-ladder. What is $a$?
2. Show that the slope does not depend on where the line for the light is drawn, as long as the yield is constant.
3. In the real ladder the slope does change: $-3.44$, $-3.50$ and $-3.58$ when the line stands at 0.05, 0.1 and 0.2. Which assumption is not fulfilled?
4. Every step of a ladder was $s$-fold, and somebody thinks that it was tenfold. Show that the false yield is $(1 + y)^{\ln 10/\ln s} - 1$. What does somebody find when $y = 0.9$ and $s = 9$?
:::

::: exercise exr:pcr-until-they-run-out {level=3 kind=estimation}
A glass has $10^{13}$ primers of each kind.

1. It begins with 1000 patterns. After how many perfect cycles are the primers gone?
2. And with a yield of 0.9?
3. It begins with one single pattern. How many perfect cycles is it now?
4. Growth begins to slow down when the copies are one percent of the primers. In which cycle is this in part 1?
5. The laboratory next door says: "We ran 60 cycles, to be safe." What would you ask?
:::

::: exercise exr:pcr-hard-idea-lucky-find {level=3 kind=context}
Read the history in the notes of this chapter first.

1. Which parts of the method were known before 1983? List them.
2. Kary Mullis said that there was not a single unknown in the scheme. Then what was new?
3. Which part would you call a lucky find, and why?
4. The first trial ran without cycles and showed nothing. Which hope was behind it, and where did it fail?
5. A colleague says: "With all parts known, it was not worth a prize." Argue for and against, with three sentences each.
:::
