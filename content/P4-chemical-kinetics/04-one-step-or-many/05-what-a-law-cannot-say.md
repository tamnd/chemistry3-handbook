---
title: What a law cannot say
---

For many years hydrogen and iodine were the model of a reaction in one step. The equation $\ce{H2 + I2 -> 2HI}$ has two molecules on the left. The measured law has the order one for each of them. Forward and back fit together. What more could you ask for?

You could ask whether another list gives the same law.

## One law, two stories {#sec:ste-two-stories}

Iodine molecules open. At 700 K only a few of them are open at any moment, but they open and close all the time. Suppose that $\ce{H2}$ does nothing with $\ce{I2}$, and reacts with two iodine *atoms*:
$$ \ce{I2 <=> 2I}, \qquad \ce{H2 + 2I -> 2HI}. $$

::: derivation der:ste-atoms-same-law (The atoms give the same law) {lean="none: the argument of der:fas-fast-equilibrium once more"}
Say that the opening and closing of iodine is much faster than the second step. Then it stays at its balance, with $K_\mathrm{d} = [\ce{I}]^2/[\ce{I2}]$. The second step has the rate
$$ r = k_3\,[\ce{H2}]\,[\ce{I}]^2 = k_3 K_\mathrm{d}\,[\ce{H2}]\,[\ce{I2}]. $$ {#eq:ste-atoms-same-law}
The atoms have gone from the formula. What is left is the law of the one step, with $k_3 K_\mathrm{d}$ in the place of $k_1$.
:::

::: figure fig:ste-two-stories {fig=p4-04-one-law-two-stories width=1}
Two lists for one equation. On the left the molecules meet. On the right iodine opens first, and hydrogen meets two atoms. Under both stands the same rate law.
:::

The second step has three partners. If you do not like that, let $\ce{H2}$ and one I form a loose pair first and let the second I come later. The law is the same again. So there are three lists at least, and every bulb of Bodenstein agrees with all of them. He could have filled a thousand more. The pressure and the amounts do not help, because in the dark $[\ce{I}]^2$ is tied to $[\ce{I2}]$.

Do the energies help? Try it.

::: example ex:ste-hot-atoms (Do the atoms fit the constants of 1899?)
From other experiments, the constant of the step $\ce{H2 + 2I -> 2HI}$ is known: $k_3 = 6.66 \times 10^7\,\mathrm{e}^{-5310/RT}$ in L²/(mol² s), with 5310 cal/mol in the exponent [@sullivan1967]. That is 22.2 kJ/mol. The splitting of $\ce{I2}$ takes 151 kJ/mol at 25 °C and 153 near 700 K, from the tables [@wagman1968]. What does the list with atoms say about the size of the constant, and about its slope?

*The size.* At 700 K, $k_3 = 1.46 \times 10^6$ L²/(mol² s). The tables give $K_\mathrm{d} = 1.94 \times 10^{-8}$ mol/L. The product is 0.0284 L/(mol s). Bodenstein's constant for the written equation is 0.0321 (@ex:ste-iodide-forward-back). The atoms come out 12 percent lower.

*The slope.* With concentrations, the splitting counts with $153.0 - 5.5 = 147.5$ kJ/mol, because the heat of the gas that expands, $RT$, is not in it. Add 22.2, and the slope of $k_3K_\mathrm{d}$ should be 169.7 kJ/mol. The constants of 1899 have $165.5 \pm 2.2$. The difference is about two uncertainties.

So the list with atoms passes, nearly. It would be a mistake to say more. We read only the abstract of the paper of 1967, and it does not say if the rate counts turns of the equation or HI. That is a factor of two. And the list with one step passes too, because nobody has told us what its slope should be.
:::

A test that both stories pass is not a test between them.

## A lamp that asks the right question {#sec:ste-lamp}

The two lists differ in one place. In the first one the atoms do nothing. In the second one they do everything. So change the number of atoms and leave the $\ce{I2}$ as it is.

In the dark you cannot. With light you can. John Sullivan shone light on a warm mixture of hydrogen and iodine at 418, 481 and 520 K, where in the dark the reaction is slow. Light opens iodine molecules, and there are many more atoms than the balance allows. The mixture made HI. The constant for hydrogen and two iodine atoms fell on one line with the constants from hot, dark mixtures between 633 and 738 K. His abstract says without a doubt that the bimolecular reaction $\ce{H2 + I2 -> 2HI}$ "does not occur" [@sullivan1967].

::: figure fig:ste-light-tells {fig=p4-04-light-tells width=1}
The idea of the test. With a lamp the number of iodine atoms goes up, and the $\ce{I2}$ stays nearly the same. If molecules meet, the rate stays. If atoms do it, the rate grows with the square of their number. Drawn for the idea, not from data.
:::

Is the case closed? For some years it seemed so. In 1974 James Anderson computed how the atoms move. He put a question mark in his title, behind the word "bimolecular", and wrote that the old textbooks may have been correct: the pairs of iodine that react can be a little below the energy at which they part, or a little above it [@anderson1974]. In 1994, with a better calculation, he found a way that is open to both, to iodine that is still bound and to iodine that is free [@anderson1994]. We read the abstracts of these papers and not the full texts.

Think of what that means. An $\ce{I2}$ with nearly enough energy to open, and two iodine atoms that are close to each other, are nearly the same thing. The question "molecule or atoms?" may have no sharp answer here. The law of 1899 could not even ask it.

## What a law can do {#sec:ste-what-a-law-can-do}

A rate law is a sieve. It holds back each list that gives another law. All others fall through, the right one and many wrong ones.

::: figure fig:ste-laws-kill {fig=p4-04-laws-kill width=1}
Three sieves, one below the other. The sum holds back lists that do not add up. The measured law holds back lists with another law. A hidden substance that you look for and do not find holds back one more. What is left is alive, and it is not certain.
:::

How do you use the sieve? For each list work out the law, and compare. A list with one slow first step is easy: the rate is the rate of this step, whatever comes later. A list with a fast balance in front gives a product as in @eq:ste-atoms-same-law. Chapter 6 has the general way. Then ask what each list that is left says about something else: another temperature, more of a product at the start, a lamp, a hidden substance. Do the experiment in which the lists disagree.

::: pitfall pit:ste-agrees (Agrees with, and not proves)
Papers and books write "the kinetics prove the mechanism" now and then. Read it as "the rate law agrees with this mechanism". Then ask at once which others it agrees with, and what was done to tell them apart.
:::

::: check chk:what-a-law-cannot-say
1. The measured law of $\ce{A + B -> P}$ is $r = k\,[\mathrm{A}]^2$. Which of the three lists in @fig:ste-check-dead are dead?
2. In the dark, $\ce{I2}$ is made four times as concentrated at 700 K. By which factor does the number of iodine atoms change? By which factor does the rate of $\ce{H2 + 2I -> 2HI}$ change?
3. Why did more bulbs in the dark not help?
4. What would you have seen under the lamp if the reaction went only by $\ce{H2 + I2}$ in one step?
:::

::: figure fig:ste-check-dead {fig=p4-04-check-which-one-is-dead width=1}
For the check question 1. Three lists, and one measured law.
:::

You have now seen the whole tool: frames, sums, tables, balance, and a sieve with wide holes. The next two pages are for your own hands. First you play a mechanism with paper counters, and then you open the notebook of 1899.
