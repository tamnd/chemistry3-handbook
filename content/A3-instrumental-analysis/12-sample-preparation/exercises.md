---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture. Three stars can take an evening, and each of them has a hint in the solutions. You need a pencil, squared paper and a calculator. All of them are work on paper. The numbers are invented. X is a guest and B is a second liquid, as in the text.

Guess the size of each answer before you compute it.

## First steps

::: exercise exr:pre-two-portions {level=1 kind=computation}
40 mL of water hold X, and $D = 6.0$.

1. What is left in the water after one portion of 20 mL of B?
2. What is left after two portions of 10 mL?
3. Where is the floor for 20 mL?
4. How many portions of 10 mL each does it take until less than 1 percent is left?
:::

::: exercise exr:pre-four-steps {level=1 kind=computation}
A method has four steps with the recoveries 0.98, 0.85, 0.95 and 0.97.

1. Compute the recovery of the chain.
2. The instrument says 3.1 µg/L, and nobody has corrected it. How much was in the sample?
3. Which step would you repair, and how large could the recovery of the chain become by it?
4. A step with a recovery of 0.98 is used five times one after the other. Is this better or worse than the step with 0.85?
:::

::: exercise exr:pre-rule-the-step {level=1 kind=computation views=true}
In a laboratory the sampling scatters by 3 percent, the preparation by 4 percent and the instrument by 1 percent.

1. Draw the three errors as squares, as in @fig:pre-errors.
2. Compute the error of the result.
3. The laboratory can halve one of the three. Compute the result for each choice.
4. Say in one sentence for a person who hates formulas what the laboratory should do.
:::

::: exercise exr:pre-wet-bottle {level=1 kind=computation}
A bottle held a solution with 200 µg/L of copper. It was poured out, and 5 mL stayed in it.

1. You rinse it with 45 mL of pure water. How strong is what stays behind now?
2. How strong is it after three such rinses?
3. After the third rinse you fill the bottle with 500 mL of a sample without copper. The 5 mL are still in it. What will the instrument find?
4. The instrument sees copper from 5.4 µg/L on. How many rinses would have been enough?
:::

## Two ideas at once

::: exercise exr:pre-lake-bottle {level=2 kind=context}
*If it were not there.* Students want to know how much iron is in the water of a lake. @fig:pre-lake shows the way of their bottle. At home they opened a second bottle, filled it with pure water beside the instrument and used it as the blank.

1. Find at least five places where iron can come in, or where it can get lost.
2. What does their blank know of these places?
3. Plan a blank that answers the question: "What would the instrument show if the lake had no iron?"
4. Which of your places can this blank *not* find? Which witness finds them?
:::

::: figure fig:pre-lake {fig=a3-12-problem-lake-bottle width=1}
For @exr:pre-lake-bottle. The way of a bottle from the lake to the bench. A drawing.
:::

::: exercise exr:pre-two-labs {level=2 kind=data}
Two laboratories got the same tea, with 25.0 mg of caffeine in each gram. Only the maker of the test knows this number. @fig:pre-two-labs shows what was left of the caffeine after each step in both laboratories.

1. Read off the recovery of each of the three steps in both laboratories.
2. What did each of them report, if neither corrected its number?
3. The two reports differ by only 6 percent, and somebody says: "They agree, so the method is good." What do you answer?
4. Each laboratory may repair one step. Which one?
:::

::: figure fig:pre-two-labs {fig=a3-12-problem-two-labs width=1}
For @exr:pre-two-labs. What was left of the caffeine after each step. A model.
:::

::: exercise exr:pre-instrument-or-mill {level=2 kind=computation}
*What would you pay for?* A stone has light and dark grains, and one grain in fifty is dark. Each grain weighs 1 mg. A spoon takes 2 g of the grains, and an instrument reads it with an error of 1 percent.

1. How large is the error of the spoon? How large is the error of the result?
2. A new instrument has an error of 0.5 percent. What is the error of the result now?
3. A mill makes the grains ten times narrower. What is the error of the result with the *old* instrument?
4. What would you ask the seller of the mill before you pay?
:::

::: exercise exr:pre-growing-blank {level=2 kind=data}
*Which box?* A laboratory looks for sodium that does not belong in its samples. It sends blanks along that join the way at different steps. Each blank was made three times. All numbers are in µg/L.

| How far the blank went | First | Second | Third |
| --- | ---: | ---: | ---: |
| pure water, straight into the instrument | 1.1 | 0.9 | 1.0 |
| and a week in the bottle | 1.5 | 1.4 | 1.6 |
| and through the filter | 7.4 | 7.6 | 7.5 |
| and into a vial that was opened by hand | 9.5 | 14.0 | 8.0 |

1. Compute the mean and the standard deviation of each row.
2. How much sodium does each step bring?
3. The laboratory can repair the filter *or* the vial. Which repair lowers the detection limit?
4. How large is the detection limit before and after, with 3.29 times the scatter?
:::

## Three stars

::: exercise exr:pre-limit-again {level=3 kind=derivation}
The text found the floor with the interest of a bank. Do it with logarithms.

1. Write the logarithm of what is left after $n$ portions, with $x = D V_2/V_1$.
2. For each $u > 0$ the number $\ln(1 + u)$ lies between $u/(1 + u)$ and $u$. Show with a drawing of the curve $1/t$ why.
3. Show that what is left always lies above $e^{-x}$, and that it comes as near as you like.
4. For $x = 1.5$: how many portions are needed to come within 10 percent of the floor? Use your bound first, and then the exact formula.
:::

::: exercise exr:pre-grains-to-mass {level=3 kind=derivation}
A share $p$ of the grains of a powder is dark, and all grains have the same mass $m_1$.

1. Show that a portion with $N$ grains has the relative error $\sqrt{(1 - p)/(Np)}$. Start from the scatter of the number of dark grains, $\sqrt{Np(1 - p)}$.
2. Which mass do you have to take for a relative error $s$?
3. How does this mass change when the grains get $k$ times narrower?
4. Compute it for $p = 0.01$ and $s = 0.01$, for cubes of 1 mm and of 0.1 mm. Take a density of 1.5 g/cm³.
:::

::: exercise exr:pre-teaspoon {level=3 kind=estimation}
How many grains are in a teaspoon of rice, and how many in a teaspoon of flour?

1. Estimate both. Say what you assume.
2. Suppose that one grain in a hundred is different. How large is the error of a teaspoon in both cases?
3. A teaspoon of flour from a sack may still speak badly for the sack. Why?
:::

::: exercise exr:pre-best-split {level=3 kind=derivation}
A cup keeps 2 mL. You have 30 mL of clean water for three rinses.

1. What is left after portions of 10, 10 and 10 mL, of 5, 5 and 20 mL, and of 1, 1 and 28 mL?
2. Take two rinses with together the volume $V$. Show that equal portions are the best.
3. Why does this prove it for three rinses as well?
4. Does it matter whether the large portion comes first or last?
:::

::: exercise exr:pre-whose-carbon {level=3 kind=data}
Four bottles in a cupboard have lost their labels. In them are caffeine $\ce{C8H10N4O2}$, quinine $\ce{C20H24N2O2}$, sugar $\ce{C12H22O11}$ and benzoic acid $\ce{C7H6O2}$, and all four are white. A laboratory burns 3.00 mg from each bottle, as in @fig:pre-burn-weigh. The traps get heavier by these masses, in milligrams:

| Bottle | Carbon dioxide | Water |
| --- | ---: | ---: |
| 1 | 7.57 | 1.33 |
| 2 | 4.63 | 1.74 |
| 3 | 5.03 | 1.56 |
| 4 | 8.14 | 2.00 |

1. Compute the share of carbon and of hydrogen in each bottle.
2. Which bottle is which? One of them fits none of the four formulas.
3. What may have happened to this one? Test your idea with the numbers.
4. Why can the machine not tell you this by itself?
:::

::: exercise exr:pre-rinse-with-sample {level=3 kind=context views=true}
A rule for taking water from a stream says: rinse the bottle three times with the water of the stream itself, and then fill it.

1. Why with the sample, and not with pure water? Draw what is in the bottle after each rinse in both ways.
2. A bottle of 500 mL keeps 5 mL of pure water. By how much is the result wrong, if nobody rinses it with the sample?
3. Think of a substance that sits on the wall of the bottle. What does the rule do to it?
4. Think of a stream with sand in it. When is the rule a bad one?
:::

::: exercise exr:pre-nut-in-muesli {level=3 kind=estimation}
A factory fills bags with 500 g of muesli. A piece of a nut that weighs 20 mg has fallen into one bag, and nobody has seen it. Somebody takes one spoon of 5 g out of this bag and tests it.

1. How likely is it that the piece is in the spoon?
2. How many spoons would have to be tested for a chance of 95 percent?
3. The whole bag is ground to a fine powder and mixed. How much nut is now in each spoon of 5 g? What does the test have to be able to see?
4. "We tested it and found nothing." Write a better sentence.
5. Why can no test with a spoon at home protect somebody who has an allergy?
:::
