---
title: One Line for Every Mixture
---

Many textbooks have a page of formulas for the pH: one for a weak acid, one for its salt, one for a buffer, one for a middle form, one for two acids together. Each has its own conditions, in small print. People learn them for an examination and lose them in a week.

You need one line. It is the balance of charge, with everything in it written as a function of the pH.

## The line {#sec:spc-line}

Put the results of the last section together. The minus charge of an acid is $\bar{z}\,c_\mathrm{T}$, and $\ce{OH-}$ is $K_\mathrm{w}/h$. For citric acid with sodium in the water,
$$ [\ce{Na+}] + h = \bar{z}(h)\,c_\mathrm{T} + \frac{K_\mathrm{w}}{h} . $$ {#eq:spc-line}

More acids? Each brings its own $\bar{z}\,c_\mathrm{T}$ to the right side. Chloride? It stands on the right as well, with its own concentration. An acid whose full form has a charge, like $\ce{NH4+}$? Then its share of the charge is $(1 - \bar{z})\,c_\mathrm{T}$, on the left. You write down what is in the glass, each thing with its charge, and there is one unknown left: $h$. Volume F1 did it for lemon juice (@der:num-charge-balance). Here it becomes a tool for every mixture of acids, bases and salts.

::: check chk:spc-write-lines
Write the line for each of these solutions. Do not solve it.

1. Ethanoic acid with 0.10 mol/L.
2. Sodium ethanoate with 0.10 mol/L.
3. Ammonium chloride with 0.10 mol/L.
4. Ethanoic acid and citric acid, with 0.10 and 0.010 mol/L.
:::

## Exactly one answer {#sec:spc-one-answer}

The line for the lemonade, multiplied out, is an equation of the fifth degree in $h$. It could have five solutions. How do you know that the glass has only one?

Bring everything to one side and call it the *surplus*, the plus charge minus the minus charge:
$$ S(h) = [\ce{Na+}] + h - \bar{z}(h)\,c_\mathrm{T} - \frac{K_\mathrm{w}}{h} . $$ {#eq:spc-surplus}
Now walk from pH 0 to pH 14 and watch the pieces. The sodium stays as it is. The oxonium $h$ falls. The hydroxide rises. And the mean charge? On the ladder of @fig:spc-ladder each rung is $K/h$. When $h$ falls, every rung grows, so at every rung the crowd moves on to the form that has lost one proton more. No molecule has a reason to go back. So $\bar{z}$ rises (@der:spc-one-ph).

All changes push the surplus the same way: down. A line that only falls can pass through zero once. And it does pass. At pH 0 the surplus is large and positive. At pH 14 it is negative, unless there is a great deal of sodium, and then it passes a little later (@fig:spc-one-crossing).

::: figure fig:spc-one-crossing {fig=a1-04-only-one-crossing width=1}
The surplus of plus charge in 0.050 mol/L of citric acid, with no sodium, with 0.020 and with 0.100 mol/L. Each curve falls all the way and crosses zero once. The crossing is the pH.
:::

::: derivation der:spc-one-ph (The surplus only falls)
*The mean charge.* Let $h$ fall to $h/r$, with $r > 1$. The form that has lost $i$ protons has $h^i$ below the line in @eq:spc-terms, so its term $t_i$ is multiplied by $r^i$.

Before the change the mean is $\bar{z}$. The distances from a mean, each multiplied by its term, add up to zero:
$$ \sum_i (i - \bar{z})\,t_i = 0 . $$
After the change the terms are $r^i t_i$. Divide all of them by $r^{\bar{z}}$. This changes no share, and each term now has the factor $r^{\,i - \bar{z}}$. For a form above the old mean this factor is larger than 1, and for a form below it is smaller than 1. So the positive distances count for more than before and the negative ones for less. Their sum is now larger than zero, and this means that the new mean lies above $\bar{z}$.

*The surplus.* When $h$ falls, $-\bar{z}\,c_\mathrm{T}$ falls, and so does $-K_\mathrm{w}/h$. The sodium stays. So $S$ falls at every step, and it is zero at one pH at most. For a large $h$ the surplus is positive. For a small $h$ the term $-K_\mathrm{w}/h$ makes it negative. Between them $S$ makes no jump, so there is exactly one such pH.
:::

::: lean der:spc-one-ph
**A computer checked this.** Lean checked it for any number of acids in one glass, each with any number of protons, and for any amount of sodium or chloride. For each such mixture exactly one positive $h$ closes the account. The constants went in as they are, as positive numbers. How large they are in your lemonade, only a measurement can say.
:::

This is more than a comfort for people who like proofs. It tells you how to search. If the surplus at your guess is positive, the pH is higher. If it is negative, the pH is lower. You never have to ask in which direction to go, and you cannot get lost.

## Ten halvings {#sec:spc-halving}

You know the way of searching from @sec:num-halving. Take an interval that surely holds the answer, try its middle, and throw away the half where the answer is not.

::: example ex:spc-lemonade (The pH of a lemonade)
A lemonade has 0.050 mol/L of citric acid and no soda. The line is $h = 0.050\,\bar{z} + K_\mathrm{w}/h$. Start with the interval from 0 to 14.

| Try | pH | plus | minus | the pH is |
| --: | --: | --: | --: | --- |
| 1 | 7.000 | 0.0000001 | 0.1399 | lower |
| 2 | 3.500 | 0.000316 | 0.0375 | lower |
| 3 | 1.750 | 0.01778 | 0.00201 | higher |
| 4 | 2.625 | 0.00237 | 0.01210 | lower |
| 5 | 2.188 | 0.00649 | 0.00517 | higher |
| 6 | 2.406 | 0.00392 | 0.00804 | lower |
| 7 | 2.297 | 0.00505 | 0.00647 | lower |
| 8 | 2.242 | 0.00573 | 0.00579 | lower |
| 9 | 2.215 | 0.00610 | 0.00547 | higher |
| 10 | 2.229 | 0.00591 | 0.00563 | higher |

After ten tries the answer lies between 2.229 and 2.242. The middle is 2.235, and it is wrong by at most 0.007. The pH is 2.24, and one more digit would need three or four tries more.

*Is it sensible?* At this pH, $\bar{z} = 0.115$: about one molecule in nine has given a proton. So $0.115 \times 0.050 = 0.0058$, and $-\log_{10} 0.0058 = 2.24$. It fits.
:::

Each try costs one evaluation of the mean charge, that is, one row of a table. Each try halves the doubt, so ten tries make it $2^{10} = 1024$ times smaller: 14 units become 0.014 (@fig:spc-halving). A better first interval saves tries. You know that a lemonade is sour, so 2 to 4 would have done, and three tries fewer.

::: figure fig:spc-halving {fig=a1-04-halving width=1}
The search for the pH of the lemonade. Each bar is the interval that is still possible, and the mark is the next try.
:::

And now the sodium. Add it on the left side, search again, and write down the result:

| $[\ce{Na+}]$ in mol/L | 0 | 0.010 | 0.020 | 0.050 | 0.100 | 0.150 |
| --- | --: | --: | --: | --: | --: | --: |
| pH | 2.24 | 2.63 | 2.97 | 3.95 | 5.58 | 9.55 |

The line stayed the same, and only one number in it changed. But the page of formulas would call these six glasses a weak acid, two buffers, two middle forms and a salt. If you draw these pairs with many more points between them, you have a titration curve, and this is how Chapter 5 begins.

## When the short formula fails {#sec:spc-short-fails}

Volume P2 had a short formula for a weak acid with one proton, $\mathrm{pH} \approx \tfrac{1}{2}(\mathrm{p}K_\mathrm{a} - \log_{10} c)$, and it said that the formula lies when the acid is thin (@sec:pro-short). Now you have a judge.

::: example ex:spc-short-formula (Ethanoic acid, thinner and thinner)
Ethanoic acid has $\mathrm{p}K_\mathrm{a} = 4.757$ [@harveyacpka2026]. Solve the line $h = \bar{z}\,c_\mathrm{T} + K_\mathrm{w}/h$ by halving, and compare.

| $c_\mathrm{T}$ in mol/L | short formula | whole line | part that is split |
| --- | --: | --: | --: |
| 0.1 | 2.88 | 2.88 | 1.3 % |
| $10^{-3}$ | 3.88 | 3.91 | 12 % |
| $10^{-5}$ | 4.88 | 5.15 | 71 % |
| $10^{-7}$ | 5.88 | 6.79 | 99 % |

The short formula assumes that nearly all molecules are whole. At 0.1 mol/L this is right. At $10^{-5}$ most of them are split, and the formula promises more oxonium ions than there are molecules (@fig:spc-short-fails).
:::

::: figure fig:spc-short-fails {fig=a1-04-short-formula-fails width=1}
The pH of ethanoic acid when it gets thinner, to the right. The dashed line is the short formula. It goes on through 7 and would make a base out of a thin acid.
:::

Look at the end of the dashed line in @fig:spc-short-fails. At $10^{-10}$ mol/L the short formula gives pH 7.4. An acid cannot do that. However thin it is, it adds a few protons to the water and takes none away. The real curve comes near 7 and never passes it.

::: misconception mis:spc-acid-above-seven (A thin acid can have a pH of 8)
"Hydrochloric acid with $10^{-8}$ mol/L has pH 8." The minus logarithm of $10^{-8}$ is 8, and no step of the sum is wrong. But the sum counts only the protons of the acid, and pure water already has ten times as many. The line of @sec:spc-line counts both: $h = 10^{-8} + K_\mathrm{w}/h$, and the pH is 6.98. We found no study that says how common this answer is, and we do not claim that it is common. @fig:spc-thinner shows the thinning step by step.
:::

::: figure fig:spc-thinner {fig=a1-04-thinner-and-thinner interactive=thinner-and-thinner width=1}
A strong acid and a weak acid, thinned again and again. In print you see four steps. In the web edition you move the concentration and choose the weak acid. Both end at 7, from the sour side.
:::

There are two ways to fail, and @fig:spc-error-map has both on one sheet. If the acid is thin or its constant is large, too many molecules are split, and the true pH is higher than the short one. If the acid is thin and its constant is tiny, the water gives more protons than the acid, and the true pH is lower.

::: figure fig:spc-error-map {fig=a1-04-error-map width=1}
Where can you trust the short formula for an acid with one proton? In the green field its pH is within 0.05 of the whole line. The dots are the four rows of the example.
:::

The two borders of the green field are easy to keep in mind. The short formula is good to 0.05 if

- there is at least 20 times more acid than its constant says, $c_\mathrm{T} > 20\,K_\mathrm{a}$, and
- the acid does more than the water, $K_\mathrm{a}\,c_\mathrm{T} > 4\,K_\mathrm{w}$.

For most bottles in a kitchen or a school both are true. Then use the short formula, it is a good friend. When one of them fails, or when there is a second acid, or a salt, or a second proton that leaves, take the line. It costs ten rows of a table, and it does not have any small print, except for one line that Chapter 6 will add.

::: check chk:spc-which-formula
@fig:spc-check-formula has four solutions as points on the map.

1. For which of them may you use the short formula?
2. For the others, is the true pH higher or lower than the short one?
3. Point B gets ten times more water. Where does it go on the map?
:::

::: figure fig:spc-check-formula {fig=a1-04-check-which-formula width=1}
For the check. Four solutions on the map of the constant and the concentration.
:::

The line gives a number, and it is a good number. But it does not give a feeling. Which of the terms counts at this pH, and which is asleep? For this there is an older way, with a pencil and a strip of paper, and it shows in one look what the ten rows hide.
