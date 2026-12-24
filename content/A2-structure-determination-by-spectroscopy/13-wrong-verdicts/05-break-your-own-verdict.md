---
title: Break Your Own Verdict
---

Now it is your turn. You have a file, a structure and a good feeling. What do you do with the good feeling?

## The suspect whom nobody asked {#sec:wrg-outside}

Back to the friend who asked how sure you are. The program said 99 % for A among A, B and C. What has it done? It gave shares to *three names*, and it made the shares add to 100. If the right structure is D, and nobody typed D into the list, the program cannot say so. It will still print three shares that add to 100.

::: figure fig:wrg-fourth-suspect {fig=a2-13-the-suspect-who-was-not-asked width=1}
Three suspects share 100 %, because the program was told that there are three. The fourth one stands outside the frame. Which share would he need, and who can give it to him?
:::

::: example ex:wrg-outside (What is left of 99 %)
You ask yourself: how sure am I that the right structure is on my list at all? Say 80 %, because you found the three suspects in one afternoon. Then the chance that it is A is at most
$$ \qty{0.80}{} \times \qty{0.99}{} = \qty{0.79}{} . $$
From 99 to 79. Not one line was measured again. The answer to the prediction in the opening is B.
:::

In general, let $T$ be your trust that the right one is on the list, and $p$ the share that the program gives. Then
$$ P = T \times p . $$ {#eq:wrg-trust}
The program computes $p$. Nobody computes $T$ for you. Move it in @fig:wrg-list-slider.

::: figure fig:wrg-list-slider {fig=a2-13-list-slider width=1 interactive=trust-in-the-list}
Your trust in the list goes across, and the chance for suspect A goes up, for three programs that say 99, 90 and 60 %. On a screen you move the trust. Where do you have to stand to reach 95 %? Computed with @eq:wrg-trust.
:::

But the list can give you a hint about $T$. Three suspects have the sums of squares 400, 420 and 440 for eight lines. With $\sigma = 2$ ppm, @eq:wrg-odds gives the first one 92 %. A clear winner! But a sum of 400 over eight lines means a typical miss of 7 ppm, and the tests with known substances said 2. The winner of this race is a bad suspect, and the two others are worse. When the *best* one on your list fits badly, your trust in the list must fall. Look at the fit first, and at the share second.

The real case of hexacyclinol was of this kind. The paper of 2002 does not name the structure of today, not even to reject it [@schlegel2002]. It was not on the list.

## Five tests {#sec:wrg-five-tests}

Nobody can check all structures of a formula. But you can attack your own verdict where verdicts break. @fig:wrg-five-tests has five attacks, and each of them would have helped in a case of this chapter.

::: figure fig:wrg-five-tests {fig=a2-13-five-tests width=1}
Five tests for your own verdict, each with the case that it would have caught. Start with the one that you like least.
:::

1. **Ask for the suspect outside the list.** Write down two more structures with the same formula. Move an oxygen atom. Let two atoms of a ring change places. Some 60 other structures were drawn for aquatolide, and one of them was right.
2. **Look for the line that nothing explains.** Go through the file from the other side. Do not ask "does my structure fit?" Ask of each line, spot and coupling: "Which atom makes you?" In the old structure of aquatolide the protons at C9 and C10 were neighbours without a visible coupling. The first paper offered no explanation for it [@pauli2016].
3. **Foretell a new experiment.** Before you measure, write down what your structure must give, and what a rival would give. An experiment for which both write the same is no test.
4. **Compute with a wider error.** Double the $\sigma$. If your verdict lives only at 2 ppm, say so.
5. **Let somebody else read it.** Give the data to a person who does not know your answer. Not "Do you agree with me?" but "What do you see?" This costs the most courage and the least money.

Why is test 3 stronger than an explanation afterwards? With enough good will you can explain nearly any line after you have seen it. A forecast is written down first, and it can fail in front of everybody. The computed carbon list of 2006 was a forecast of this kind: 23 numbers from a drawing, and the measured list was waiting.

## A verdict with its doubt {#sec:wrg-doubt}

How do you write it down? Compare the four forms in @fig:wrg-forms. The first one is short and says more than you know. The last one is longer, and a reader who comes in ten years knows from it where to begin.

::: figure fig:wrg-forms {fig=a2-13-verdict-with-doubt width=1}
One result in four forms. Go down, and in each row look for what was added.
:::

A verdict with its doubt has four parts:

- **what fits:** the structure, and the witnesses that it explains;
- **what is excluded:** the suspects that you struck out, each with its clue;
- **what is open:** the lines that nothing explains, the hand, the suspects that you did not test;
- **what would change it:** the one experiment that could still break it.

It is no shame to fill the third line. Of eight corrected or completed structures from 2020 to 2025 that one review looked at, six were wrong or open only in the *arrangement in space* [@alhamoud2026]. The authors who write "the hand at C7 was not determined" cannot be wrong there. And they give the next person a start.

One thing the four parts do not contain is a guess about people. A revised structure is no crime. The group of 1989 and the group of 2002 printed their data, and only because of that could somebody read them again. That is the best that you can do for your own verdict, too: *leave the data beside it*.

::: check chk:wrg-doubt
1. A program gives 90 % for a structure. You trust the list with 70 %. What is the chance?
2. "The structure was unambiguously proved by NMR." Write a better sentence.
3. Your structure explains 14 of 15 carbon lines. A friend says that the 15th is dirt. What do you do next?
:::
