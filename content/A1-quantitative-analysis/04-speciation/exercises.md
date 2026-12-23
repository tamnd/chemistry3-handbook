---
title: Problems
---

One star is a first step, and two stars need two ideas. Three stars can take an evening, and each of these problems has a hint in the solutions. All you need is a pencil, a table of constants and a calculator. The constants are in @sec:spc-ladder, or they stand in the problem.

## First steps

::: exercise exr:spc-carbonic-blood {level=1 kind=computation}
Carbon dioxide in water has the constants p$K_\mathrm{a}$ 6.35 and 10.33. Blood has pH 7.4.

(a) Find the shares of $\ce{CO2}$, $\ce{HCO3-}$ and $\ce{CO3^2-}$.

(b) A friend leaves out the third form, because it is so rare. By how much do his two other shares change?
:::

::: exercise exr:spc-salt-and-vinegar {level=1 kind=context views=true}
Table salt, $\ce{NaCl}$, is dissolved in thin vinegar.

(a) Draw what you would see if you could look into the water: every *kind* of particle once, with its charge.

(b) Write the balance of charge.

(c) Which two terms are equal, so that they cancel? What does this say about the pH?
:::

::: exercise exr:spc-phosphate-cola {level=1 kind=context}
A cola has pH 2.37 [@reddy2016], and its label says "phosphoric acid". The first two constants of this acid are 2.15 and 7.20.

(a) Which form is the most common in the cola, and what is its share?

(b) A test kit for fish tanks reports "phosphate, 0.5 mg/L" in water of pH 7.5. Which two forms does it mean?

(c) Is there any $\ce{PO4^3-}$ in the two waters?
:::

## Two ideas at once

::: exercise exr:spc-phthalate {level=2 kind=computation}
Potassium hydrogen phthalate is a salt that laboratories weigh to test a pH meter and a base. In water it gives $\ce{K+}$ and the middle form of phthalic acid, which has the constants 2.95 and 5.41. The concentration is 0.010 mol/L.

(a) Write the balance of charge with the mean charge $\bar{z}$.

(b) Show with a table that the pH lies between 4.1 and 4.3. Then find it to 0.05.

(c) Half way between the two constants is 4.18. Why is the result so close to this, and what is the small difference made of?
:::

::: exercise exr:spc-find-the-lie {level=2 kind=data}
@fig:spc-problem-lie is a table from a report on phosphoric acid. The constants are 2.15, 7.20 and 12.35. In each row the shares add to 100, up to the rounding, and still one row is false.

(a) Find it without computing a single share.

(b) Write the right row.

(c) Why did the check with the sum not find the mistake? Name another check that takes ten seconds.
:::

::: figure fig:spc-problem-lie {fig=a1-04-problem-lie-four width=1}
For @exr:spc-find-the-lie. Shares of the forms of phosphoric acid in percent. One row is false on purpose.
:::

::: exercise exr:spc-three-unknown {level=2 kind=data}
Each diagram of @fig:spc-problem-three belongs to one of these five substances.

| Substance | p$K_\mathrm{a}$ |
| --- | --- |
| ethanoic acid | 4.76 |
| the ammonium ion | 9.25 |
| tartaric acid | 3.04 and 4.37 |
| malic acid | 3.46 and 5.10 |
| carbon dioxide in water | 6.35 and 10.33 |

(a) Name the substance of A, B and C, and give your reason.

(b) In B the middle form reaches nearly 100 percent, and in A it does not. Why?

(c) Which of the three would you take to hold a solution at pH 4?
:::

::: figure fig:spc-problem-three {fig=a1-04-problem-three-unknown width=1}
For @exr:spc-three-unknown. The share in percent against the pH, for three substances without a name.
:::

::: exercise exr:spc-two-acids {level=2 kind=computation}
A solution holds 0.10 mol/L of ethanoic acid and 0.010 mol/L of citric acid.

(a) Write the balance of charge.

(b) Find the pH to 0.05 by halving.

(c) There are ten times more ethanoic acid molecules than citric acid molecules. Which of the two gives more of the minus charge?

(d) Citric acid in this concentration would have pH 2.62 by itself. Why does ten times as much of the other acid change so little?
:::

::: exercise exr:spc-crowd-to-ph {level=2 kind=computation views=true}
@fig:spc-problem-crowd shows all the phosphate in a small box of water. The box is so small that nobody could see it.

(a) Find the pH from the crowd.

(b) The water is pushed to pH 7.80. How many dots of each kind do you expect now?

(c) A second box shows 50 dots of $\ce{H2PO4-}$ and none of $\ce{HPO4^2-}$. What can you say about its pH, and what can you not say?
:::

::: figure fig:spc-problem-crowd {fig=a1-04-problem-crowd-to-ph width=1}
For @exr:spc-crowd-to-ph. A box with 50 phosphate ions. The digit says how many protons are gone.
:::

::: exercise exr:spc-good-enough {level=2 kind=context}
A formula can be good enough for one person and too bad for another.

(a) A lemonade has 0.050 mol/L of citric acid. The short formula with the first constant gives pH 2.21, and the whole line gives 2.24. Is this good enough for a cook?

(b) The normal range of blood goes from pH 7.35 to 7.45 [@tucker2025]. Is an error of 0.03 good enough for a clinic? And one of 0.05?

(c) Write one sentence that says what "good enough" depends on.

(d) Your meter shows the pH to 0.1. Does it make sense to compute with the whole line and give 2.2397?
:::

## An evening each

::: exercise exr:spc-one-answer-only {level=3 kind=derivation}
In @sec:spc-one-answer you read that the surplus falls all the way. Here you prove the difficult part.

(a) Take an acid with one proton. Show that its share $\alpha_1 = K_\mathrm{a}/(h + K_\mathrm{a})$ grows whenever $h$ gets smaller.

(b) Now take any acid. The share of the form that has lost $i$ protons is $\alpha_i = T_i/S$, where $T_i = \beta_i/h^i$ with a fixed number $\beta_i$, and $S$ is the sum of all $T_i$. Show that
$$ -h\,\frac{\mathrm{d}\bar{z}}{\mathrm{d}h} = \sum_i i^2 \alpha_i - \bar{z}^2 . $$

(c) Why can the right side never be below zero?

(d) Put everything together: why has each mixture one pH and not two?
:::

::: exercise exr:spc-middle-share {level=3 kind=derivation}
An acid with two protons has the constants p$K_1$ and p$K_2$, and $\Delta = \mathrm{p}K_2 - \mathrm{p}K_1$ is the distance between them.

(a) Show that the middle form has its largest share half way between the constants, and that this share is
$$ \alpha_{\max} = \frac{1}{1 + 2 \times 10^{-\Delta/2}} . $$

(b) How far apart must the constants be so that the middle form can reach 99 percent?

(c) Compute the largest share for the first middle form of citric acid ($\Delta = 1.63$) and of phosphoric acid ($\Delta = 5.05$). Which of the two could you sell as a clean salt with one form in the water?

(d) Can the two constants be so close that the middle form is never the most common one?
:::

::: exercise exr:spc-drop {level=3 kind=estimation}
One drop of water is about 0.05 mL.

(a) How many $\ce{H3O+}$ ions are in a drop of pure water? Guess first, and write the guess down.

(b) How many are in a drop of a lemonade with pH 2.24? How many water molecules are there for each one?

(c) How many $\ce{OH-}$ ions are in the drop of lemonade? Is it right to say "there is no hydroxide in an acid"?

(d) Make the drop smaller and smaller. At which size does a drop of pure water have one $\ce{H3O+}$ on average? Is it larger or smaller than a bacterium, which is about 1 µm wide?
:::

::: exercise exr:spc-glycine {level=3 kind=computation views=true}
Glycine is the smallest amino acid. It has a group that can give a proton and a group that can take one (@fig:spc-problem-glycine). Its constants are 2.35 and 9.78 [@harveyacpka2026].

(a) Sketch the three shares against the pH from 0 to 14, before you compute anything.

(b) Compute the shares at pH 1.5, 7.4 and 11.

(c) At which pH is the mean charge zero? What is the share of the middle form there?

(d) Draw ten molecules at this pH. How many of them have no charge anywhere? Is "the mean charge is zero" the same as "the molecules have no charges"?
:::

::: figure fig:spc-problem-glycine {fig=a1-04-problem-amino-acid width=1}
For @exr:spc-glycine. The three forms of glycine in water.
:::

::: exercise exr:spc-ten-to-minus-seven {level=3 kind=computation}
Hydrochloric acid gives all its protons away. This is a sum on paper: a solution has $10^{-7}$ mol/L of it.

(a) A quick answer is "pH 7". Say in one sentence why this cannot be right.

(b) Write the balance of charge, and solve it for $h$.

(c) How large is the share of the $\ce{H3O+}$ that comes from the acid?

(d) From which concentration on is the quick answer good to 0.01?
:::

::: exercise exr:spc-stomach {level=3 kind=context}
Aspirin has one proton to give, and its constant is 3.5 [@pubchem2026]. In E1 you saw that the form with no charge slips best through the skin of a cell (E1, @sec:pil-wall).

(a) Find the share of the whole molecule at pH 1.5 and at pH 6.5.

(b) A friend draws the conclusion: "So aspirin gets into the body in the stomach and never in the gut." Which step of this is not in the diagram?

(c) Write down three things about a tablet in a body that a diagram of shares cannot tell you.
:::
