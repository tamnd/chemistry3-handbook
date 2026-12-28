---
title: Twenty Laboratories, One String
---

A ruler is worth something if two people who use it find the same length. For our ruler this was tested in a large way. Twenty laboratories took part, and the paper came out in 2018 [@hellenkamp2018].

## Tubes in the post {#sec:rul-blind-test}

::: figure fig:rul-twenty {fig=p9-07-twenty-laboratories width=1}
The test. One laboratory made the strings and knew the places of the dyes. It sent the same tubes to all the others, and each of them sent back shares. A drawing.
:::

The samples were strings of DNA with two strands, with a giver on one strand and a taker on the other. One laboratory designed them, and tubes went to all the others. Only this one knew where on the strings the dyes sat. Such a test is called *blind*. It keeps you from finding what you expect.

Why DNA? Because its shape is known. Two strands make a stiff rod, and each base pair adds about 0.34 nm to its length. So one can choose a distance by counting.

::: figure fig:rul-strings {fig=p9-07-three-strings width=1}
Three strings with 23, 15 and 11 base pairs between the dyes. The pairs are drawn to scale with 0.34 nm for each. The dyes hang on short arms at the sides, so their distance is not just the length of the piece between them. The numbers on the right are the distances of the paper's model of the string, where we could read them [@hellenkamp2017preprint].
:::

The count of base pairs does not give the distance at once. The dyes hang on arms of a few atoms, and the arms wobble. The strands wind round the rod, so that a dye may sit in front or behind. The authors therefore built a model of the string with its arms and computed the mean distance from it. This is the number against which the ruler was tested. It is not the truth either, but it comes from another direction.

## Share by share {#sec:rul-shares-agree}

Most laboratories looked at single strings, one after another. For each string they counted photons in two colours. Then came the hard work: taking away the light of the background, the giver's light in the taker's window, and the light that the taker had caught by itself.

::: figure fig:rul-spread {fig=p9-07-spread-of-a-share width=1}
The published result for eight strings: four pairs of dyes, each at 23 and at 15 base pairs. The band is the spread between the values of the laboratories, one standard deviation to each side. The number of values stands at the right. From the tables of the earlier form of the paper [@hellenkamp2017preprint].
:::

For the first pair of dyes the shares were 0.15 ± 0.02 with 23 base pairs and 0.56 ± 0.03 with 15. The number after the sign is the *spread*: how far the laboratories lie from their common mean. Nineteen values from sixteen laboratories stand behind it. For the best-measured strings the spread stayed below 0.05 [@hellenkamp2018]. This is a good result. The instruments were built in different countries by different people, in more than one way.

Try it yourself with the first string. The pair has $R_0$ = 6.26 nm. A share of 0.56 gives

$$ r = \qty{6.26}{}\ \mathrm{nm} \times \left(\frac{1}{\qty{0.56}{}} - 1\right)^{1/6} = \qty{6.0}{}\ \mathrm{nm} . $$

The paper has 6.03 ± 0.13 nm, and the model of the string says 5.87 ± 0.13 nm. For 23 base pairs we get 8.4 nm. The paper has 8.34 ± 0.25 nm and the model 8.35 ± 0.23 nm. Three roads lead to the same place, within a few tenths of a nanometre.

## What "within 0.6 nanometres" means {#sec:rul-within}

The authors say how far one may trust the ruler. Between about 0.6 and 1.6 times the Förster distance the distance is right within ±0.6 nm [@hellenkamp2018]. For the first pair they give the range from 3.5 to 8 nm. (Compute it, and you find 3.8 to 10 nm. We take the narrower one of the two at the far end.)

Take the sentence apart. It has three parts, and each of them says something.

- *Between 0.6 and 1.6.* Outside of this range the ruler is blind, as you know. The range is written with the ratio and not in nanometres. So it holds for other pairs too.
- *Within ±0.6 nm.* This is not the spread between the laboratories. The spread is smaller, 0.13 and 0.25 nm. In the 0.6 nm there is also the doubt of the mark, $R_0$. All laboratories used the same value for it. If it is wrong, all are wrong together, and no spread will show it.
- *Right.* The 0.6 nm are computed from all the doubts together. The model of the string is a second test. For the first pair the measured distances lie within 0.2 nm of the model, and for the second pair within about 0.4 nm [@hellenkamp2017preprint].

Where does the doubt of $R_0$ come from? The authors give each of the four things under the sixth root its part.

| What | Part of the doubt of $R_0$ |
| --- | ---: |
| the directions, $\kappa^2$ | 5 percent |
| the refractive index, $n$ | less than 4 percent |
| the overlap, $J_\mathrm{ov}$ | 2.5 percent |
| the yield of the giver, $\Phi_\mathrm{f}$ | 1 percent |
| together, with the squares added | 7 percent |

Table: The doubt of the Förster distance in the test of 2018 [@hellenkamp2018].

Add them yourself: $\sqrt{25 + 16 + 6.25 + 1} = 6.9$. The largest part belongs to the arrows, which nobody can see. And the authors warn that dyes change with their surroundings. So these four should be measured again for each new sample, and values from another paper may be far worse.

There is a lesson in this that reaches beyond the chapter. *That many people agree shows that they do the same thing well. It does not show that their common mark is right.* You saw it in Chapter 5 with a counter of light that was wrong for fifty years. Here people knew it, and they wrote the doubt of the mark into the result.

::: figure fig:rul-check-one-laboratory {fig=p9-07-check-one-laboratory-alone width=1}
For @chk:rul-one-laboratory. Four statements about one string. Invented numbers.
:::

::: check chk:rul-one-laboratory
@fig:rul-check-one-laboratory shows four statements about the same string with $R_0$ = 6.0 nm.

1. Which statement has a doubt that is too small, and what was forgotten?
2. Laboratories A and B differ by 0.04 in the share. Do they contradict each other?
3. A better value for $R_0$ is found, 3 percent larger. Which of the four statements change?
:::
