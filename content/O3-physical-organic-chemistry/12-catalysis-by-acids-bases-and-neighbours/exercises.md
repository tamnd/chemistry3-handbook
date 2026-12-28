---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from a table. Three stars can take an evening, and each of them has a hint in the solutions. Unless something else is said, the temperature is 25 °C and $K_\mathrm{w} = 1.0 \times 10^{-14}$. Constants without a source are invented. No problem asks you to buy, open, mix or use a substance.

## First steps

::: exercise exr:nbr-three-constants {level=1 kind=computation}
A model reaction in water has $k_0 = 1.0 \times 10^{-6}$ per second, $k_{\mathrm{H}^+} = 2.0 \times 10^{-3}$ and $k_{\mathrm{OH}^-} = 5.0$ L/(mol s).

1. Compute $k_\mathrm{obs}$ at pH 3, at pH 7 and at pH 9.
2. Which road does most of the work at each of the three?
3. What is the half-life at pH 7, in days?
:::

::: exercise exr:nbr-slowest {level=1 kind=computation}
A reaction has $k_{\mathrm{H}^+} = 1.0 \times 10^{-3}$ and $k_{\mathrm{OH}^-} = 10$ L/(mol s). Its water road is too slow to be seen.

1. At which pH is it slowest?
2. What is the rate constant there?
3. By what factor is it faster two units of pH to the left? And two units to the right?
4. Now somebody finds a water road with $1 \times 10^{-7}$ per second. Which of your three answers change?
:::

::: exercise exr:nbr-from-alpha {level=1 kind=computation}
In one family of acids $\alpha$ is 0.60. An acid with p$K_\mathrm{a}$ 5.0 has $k_\mathrm{HA} = 0.010$ L/(mol s).

1. What does an acid of the family with p$K_\mathrm{a}$ 3.5 have?
2. What would it have with $\alpha = 0$, and what with $\alpha = 1$?
3. Which p$K_\mathrm{a}$ must an acid have to be a hundred times as good as the first one?
:::

::: exercise exr:nbr-em-units {level=1 kind=computation}
Two groups react in one molecule with $3.0 \times 10^{-3}$ per second. In two molecules the same step has $6.0 \times 10^{-6}$ L/(mol s).

1. Compute the effective molarity with its unit.
2. By what factor is the tied pair faster than a free pair with 0.10 mol/L of the partner? And with 1.0 mol/L?
3. A friend has the second constant in L/(mol *min*) and divides without looking. By what factor is his answer wrong, and in which direction?
:::

## Two ideas at once

::: exercise exr:nbr-curve-with-bend {level=2 kind=data}
**Before you look.** An ester has an acid group with p$K_\mathrm{a}$ 4.0 beside it, and the group helps only when its proton is gone. H⁺ and OH⁻ help too, as with every ester. Do not look at the figure yet. Draw lg $k$ against pH from 1 to 11 as you expect it, and mark each place where the curve bends up or down. Then look at @fig:nbr-problem-ph.

1. Where was your curve different, and which term did you forget?
2. Which parts have the slopes −1, +1 and 0? Name a carrier for each.
3. Read the p$K_\mathrm{a}$ of the group from the curve.
4. The second curve is the same ester without the group. How many times does the neighbour help at pH 6?
:::

::: figure fig:nbr-problem-ph {fig=o3-12-problem-ph-curve width=1}
For @exr:nbr-curve-with-bend. Both curves are a model.
:::

::: exercise exr:nbr-three-buffers {level=2 kind=data}
A reaction ran in one buffer at three pH values. The buffer has p$K_\mathrm{a}$ 5.0. In @fig:nbr-problem-buffers the axis to the right is the *whole* buffer, acid and base together. The numbers are a model.

1. Read the slope of each line.
2. What part of the buffer is base at pH 4.0, 5.0 and 6.0?
3. Draw the slopes against this part. Which half of the buffer helps, and what is its constant?
4. The three lines do not start at the same place. Which road can explain this?
:::

::: figure fig:nbr-problem-buffers {fig=o3-12-problem-three-buffers width=1}
For @exr:nbr-three-buffers.
:::

::: exercise exr:nbr-one-off {level=2 kind=context views=true}
**What does it not say?** Six acids help a model reaction. Five of them lie on a line, and the sixth does not.

| p$K_\mathrm{a}$ | 2.0 | 3.0 | 4.0 | 5.0 | 6.0 | 3.0 |
| --- | --- | --- | --- | --- | --- | --- |
| $k_\mathrm{HA}$, L/(mol s) | 10 | 3.2 | 1.0 | 0.32 | 0.10 | 0.30 |

The sixth acid has two large groups close to its OH.

1. Compute $\alpha$ from the first five acids. By what factor does the sixth acid miss the line?
2. A text says: "With the sixth acid the proton is only half as far over at the pass." What in the data could show this, and what is missing?
3. Draw the points once as $\lg k_\mathrm{HA}$ against p$K_\mathrm{a}$, and write once a table with $k_\mathrm{HA}$ and the ratio to the line. Which of the two shows the odd acid better, and which one shows $\alpha$ better?
4. Name two reasons for the gap that have nothing to do with strength. How would you tell them apart?
:::

::: exercise exr:nbr-aspirin-two {level=2 kind=context}
Two solutions contain a little aspirin. One has pH 2.0, the other pH 7.0. The acid group of aspirin has p$K_\mathrm{a}$ 3.5 [@pubchem2026]. Aspirin is harmful when it is swallowed in a larger amount, and this problem is about water only.

1. What part of the molecules has lost the proton of the acid group in each solution?
2. In which of the two can the neighbour help as in @fig:nbr-aspirin?
3. At pH 7.0 the measured constant is about $5 \times 10^{-6}$ per second. Take this as the constant of the form without the proton. What does this road give at pH 2.0?
4. The real rate at pH 2.0 is larger than your number. Which road have you left out?
:::

::: exercise exr:nbr-string-lengths {level=2 kind=data}
Use @fig:nbr-chain-length and its power −1.46. All values are parts of the one at 20 links.

1. How much is left at 60 links?
2. At how many links is a tenth left?
3. A chain that wanders without a plan would have the power −1.5. By how much does your answer to 2 change?
4. A chain with many equal charges had powers down to −2.1. How much is left after a step from 20 to 40 links? Why should charges make the loss larger?
:::

::: exercise exr:nbr-cleaning-bottle {level=2 kind=context}
You only read a label here. Do not open, smell, mix or pour anything from a cleaning bottle.

A label of an invented product says: "With active catalyst! Contains 5 percent of citric acid. Removes lime." Citric acid irritates the eyes badly [@pubchem2026]. The lime is calcium carbonate, and it reacts by $\ce{CaCO3 + 2 H+ -> Ca^2+ + CO2 + H2O}$.

1. Is the acid a catalyst for this reaction? Look at the equation before you answer.
2. What would you have to see in the bottle, so that you could call it a catalyst?
3. Later the same acid helps to take an ester apart in a spot of fat, and it is still there at the end. Is it a catalyst now?
4. Write a sentence for the label that is true.
:::

## An evening

::: exercise exr:nbr-lowest-again {level=3 kind=derivation}
In @der:nbr-lowest-ph you found the lowest point. Now find how *wide* the valley is.

1. Let $x$ be the distance from the slowest pH, in units of pH. Show that
$$ k_\mathrm{obs} = k_0 + m \cosh(\qty{2.303}{}\,x), \qquad m = 2\sqrt{k_{\mathrm{H}^+}k_{\mathrm{OH}^-}K_\mathrm{w}}. $$
2. What does this say about the shape to the left and to the right?
3. Take Hudson's constants for glucose with his $K_\mathrm{w} = 1.4 \times 10^{-14}$. How far may the pH go to each side before the rate has grown by 1 percent?
4. Do it for the reaction of @exr:nbr-slowest without a water road. Compare the two widths, and say in one sentence what makes a valley wide.
:::

::: exercise exr:nbr-slope-one {level=3 kind=derivation}
Show that a Brønsted line with the slope 1 looks like specific catalysis.

1. Let $k_\mathrm{HA} = G\,K_\mathrm{a}^{\alpha}$ hold for each acid, also for $\ce{H3O+}$ with its $K_\mathrm{a} = 55$. Write the ratio of the road over HA and the road over $\ce{H3O+}$.
2. A buffer has pH 5.0, p$K_\mathrm{a}$ 5.0 and 0.10 mol/L of HA. Compute the ratio for $\alpha$ = 0, 0.5 and 1.
3. Your clock sees a change of 5 percent. Which of the three catalyses do you call general?
4. For which $\alpha$ do both roads carry the same share?
5. Why does the pH drop out for $\alpha = 1$, if you write the ratio with $[\mathrm{A}^-]$?
:::

::: exercise exr:nbr-balls-in-a-box {level=3 kind=estimation}
Estimate the effective molarity in @lab:nbr-box-and-string without a program. The box is 30 cm by 18 cm. The balls are 4.0 cm wide and hold when the gap is less than 0.3 cm.

1. On which area can the middle of a ball lie?
2. One ball lies somewhere in the middle of the box. On which area must the middle of the other one lie, so that they hold? What is the chance for one throw?
3. Now a string of the free length $s$ ties them. On which area can the second ball lie? Compute the chance for $s$ = 2, 5 and 10 cm.
4. Compute the effective molarity in balls per box for each $s$. What does your answer for 10 cm mean?
5. The program found 7.7, 2.8 and 1.4. What have you left out, and why does it matter most for the longest string?
:::

::: exercise exr:nbr-twins {level=3 kind=context views=true}
**The next experiment.** A buffer test gives a rising line with $k_\mathrm{HA} = 0.020$ L/(mol s) for an acid with p$K_\mathrm{a}$ 5.0. Two mechanisms are left:

> A. The acid HA gives its proton in the slow step.
> B. First the molecule S takes a proton from the water, fast and to a small part. Then the base A⁻ takes another proton away in the slow step, with the constant $k'$.

1. Show that both have the same rate law, and that in B $k_\mathrm{HA} = k' K_\mathrm{a}/K_\mathrm{SH}$. Here $K_\mathrm{SH}$ is the acid constant of S with its extra proton.
2. Suppose p$K_\mathrm{SH}$ is −4. How large must $k'$ be? Is it possible?
3. Suppose p$K_\mathrm{SH}$ is −8. What now? Which of the two is ruled out, and by what?
4. Draw both mechanisms as two hills each, and write both as an equation for the rate. In which of the two views do you *see* that they are twins, and in which do you see that they are different?
5. You may do one more experiment for the case of question 2. Choose one from this chapter or from Chapter 8, and say what each mechanism foretells for it.
:::

::: exercise exr:nbr-entropy-back {level=3 kind=computation}
1. A neighbour has an effective molarity of $1.0 \times 10^5$ mol/L. If it is entropy only, how many J/(mol K) are saved, and how many kJ/mol of barrier at 298 K?
2. What part is this of the limit of $10^8$ mol/L, counted in kJ/mol and counted as a factor?
3. Another neighbour has $1.0 \times 10^{11}$ mol/L. How many kJ/mol need another reason?
4. Somebody uses mmol/L as his standard state. What happens to his effective molarities, to his entropies of activation for two molecules, and to those for one molecule?
5. Two neighbours in one molecule each have an effective molarity of $10^4$ mol/L for a step that needs both. May you multiply? Say when, and when not.
:::
