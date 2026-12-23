---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. A pencil and a calculator are enough. All of them are sums and plans on paper, and nobody has to take a sample.

## First steps

::: exercise exr:qst-three-lines {level=1 kind=context}
Three lines from a newspaper, all invented:

- "Too much lead in the paint of old toys."
- "Our honey is pure."
- "The air at the station is bad at eight in the morning."

Write each as a question for a laboratory, with the analyte, the thing it is in, a limit with a unit (you may invent the number) and the decision. For one of the three, no single analyte is enough. Which one, and why?
:::

::: exercise exr:qst-ten-percent {level=1 kind=computation}
A mixture has two dark beans in ten. How many beans must a sample have so that the share scatters by 10 percent? And how many if only two beans in a hundred are dark?
:::

::: exercise exr:qst-three-and-four {level=1 kind=computation}
The sampling scatters by 4 mg/kg and the method by 3 mg/kg.

1. What is the total?
2. You can halve one of the two for the same money. Which one, and what is the total then?
3. By how much is the result better than with the other choice?
:::

::: exercise exr:qst-salt-views {level=1 kind=data views=true}
A bag of table salt says "with iodine". The iodine comes as potassium iodate, $\ce{KIO3}$, and there are 30 mg of iodine in one kilogram of salt. (The number is invented, but near to real ones.)

1. What could you see of it in a spoon of salt?
2. Compute how many units of $\ce{NaCl}$ there are for each unit of $\ce{KIO3}$, and describe the picture of the particles. The molar masses are 58.44 g/mol for $\ce{NaCl}$ and 126.90 g/mol for iodine.
3. Which substance is the analyte, and which is the matrix? Write both as symbols.
:::

## Two ideas at once

::: exercise exr:qst-pool-or-repeat {level=2 kind=computation}
The sampling scatters by 4 percent and the method by 2 percent. A laboratory can do three things:

- take one sample and analyse it four times;
- take four samples, grind them together and analyse once;
- take four samples and analyse each once.

Compute the total scatter of the mean for the three plans. One sample costs 10, one analysis costs 40, in the money of the country. Which plan would you buy?
:::

::: exercise exr:qst-find-the-lie {level=2 kind=data}
@fig:qst-lie is a page from a notebook about the ash of a breakfast cereal. For this powder the sampling constant is 6.0 g. (It comes from five portions of about one gram in Section 7.2 of Harvey's book [@harveyac21], and @exr:qst-drug-in-feed computes it.)

1. How much should the five results scatter with the portion that the page gives?
2. How much do they scatter?
3. The page has one mistake, and it is probably a small one. Which? What would you ask the person who wrote it?
:::

::: figure fig:qst-lie {fig=a1-01-problem-lie-one width=1}
For @exr:qst-find-the-lie. A page from a notebook. The results are invented.
:::

::: exercise exr:qst-tablet-line {level=2 kind=data}
A machine presses tablets for eight hours. Each should have 500 mg of the active substance, and the law of the house allows 5 percent up or down. @fig:qst-tablets shows what is really in them.

1. Ten tablets are taken in the last minutes of the shift. What will the report say, and what will it say about the scatter?
2. What is the mean of the whole shift, roughly? Which part of the sampling error is the difference?
3. Draw a better plan with ten tablets. What would it see?
4. What did the machine do after four hours?
:::

::: figure fig:qst-tablets {fig=a1-01-problem-tablet-line width=1}
For @exr:qst-tablet-line. The content of the tablets during one shift, and the ten that were taken. The numbers are invented.
:::

::: exercise exr:qst-good-enough {level=2 kind=context}
A method gives 48 ± 4 mg/L, with one standard uncertainty. The limit is 50 mg/L.

1. The limit protects babies. What do you tell the person who asks?
2. The number is for a gardener who wants to know if the water saves him some fertilizer. What do you tell him?
3. How small would the uncertainty have to be, at the same result, to say "below the limit" by the rule of @sec:qst-limit?
:::

::: exercise exr:qst-grind {level=2 kind=computation}
A powder with grains 0.10 mm wide has $K_s = 10.5$ g. Your vessel takes 0.50 g and not more, and you want a scatter of the sampling of 1.0 percent.

1. How large may the sampling constant be?
2. How fine must the powder be?
3. A colleague says: "I take five portions of 0.50 g and use the mean." What does he reach without a mill?
:::

::: exercise exr:qst-drug-in-feed {level=2 kind=data}
Two powders from Section 7.2 of Harvey's book [@harveyac21]. Each was analysed with five portions.

| Powder | Mean mass | Mean result | $s$ of the five |
| -------------------- | ------- | ----------- | ---------- |
| ash in a breakfast cereal | 1.0007 g | 1.298 % | 0.0319 % |
| a drug in the feed of animals | 0.9579 g | 23.14 mg/kg | 2.20 mg/kg |

1. Compute $R$ in percent and $K_s$ for both.
2. How large must a portion be for a scatter of 5 percent?
3. Why is one constant 14 times the other? Think of grains.
4. What did you suppose about the method itself?
:::

## An evening each

::: exercise exr:qst-three-times {level=3 kind=derivation}
A share $p$ of the kernels is bad, and $p$ is small.

1. Derive the number $N$ of kernels that you need to find at least one bad kernel with the probability $P$.
2. Show that for $P = 95$ percent this is nearly $3/p$. Where does the three come from?
3. What is the number instead of three for 99 percent, and for 50 percent?
4. You looked at $N$ kernels and found none. What may you write about $p$?
:::

::: exercise exr:qst-sand-truck {level=3 kind=estimation}
A truck brings 15 tonnes of sand.

1. Estimate the number of grains in the truck, in a shovel of 1 kg and in a spoon of 10 g. Suppose balls 0.5 mm wide with a density of 2.65 g/cm³.
2. One grain in a million is of a rare heavy mineral. How many do you expect in the shovel, and by how many percent does this number scatter?
3. How often does a spoon have none?
4. The truck drove over a bad road for an hour. Which of your three answers is still good?
:::

::: exercise exr:qst-best-split {level=3 kind=derivation}
You take $n$ samples and analyse each $r$ times. A sample costs $c_s$ and an analysis costs $c_a$. The scatter of the sampling is $s_\text{samp}$, that of the method $s_\text{meth}$.

1. Write down the square of the scatter of the mean, and the total cost.
2. Show that for a wanted scatter the cost is lowest at
$$ r = \frac{s_\text{meth}}{s_\text{samp}} \sqrt{\frac{c_s}{c_a}} . $$
3. Compute $r$, $n$ and the cost for $s_\text{samp} = 2$ percent, $s_\text{meth} = 3$ percent, $c_s = 80$, $c_a = 20$ and a wanted scatter of 1 percent. Compare with $r = 1$ and with $r = 6$.
4. For which laboratories does the formula say "analyse each sample once"?
:::

::: exercise exr:qst-nine-in-a-lake {level=3 kind=data views=true}
@fig:qst-lake is the map of a small lake. A brook comes in from the fields, and there is a beach, a deep hole and a bay with reeds. Two people have questions.

- The biologist: "How much phosphate is in the lake as a whole?"
- The mayor: "May children swim at the beach on Sunday?"

1. You have nine bottles for the biologist. Mark nine places on a copy of the map and give a reason for each. In summer the warm water lies on the cold one, and the two do not mix.
2. Which error can your plan not see?
3. Why are the nine bottles nearly useless for the mayor? What does he need?
4. Describe the lake in three views: what you see from the shore, what the particles in one drop are, and how the biologist writes his analyte.
:::

::: figure fig:qst-lake {fig=a1-01-problem-plans width=1}
For @exr:qst-nine-in-a-lake. The lake from above, and a cut from the brook to the reeds. It is invented.
:::

::: exercise exr:qst-old-paint {level=3 kind=context}
A school from 1950 will be painted new. Old paint often has lead in it, and dust from such paint is a poison for children. This is a plan on paper. Nobody of the school scratches, sands or collects anything: a trained person takes the samples, with protection, while no child is in the house.

Write the plan that the town needs before this person comes, on one page. What is the question? Which walls and which layers count as one kind? How many places in each kind, and how are they chosen? What goes in one pot, and what must not? Who gets the result, and what will be done if it is above the limit?
:::

::: exercise exr:qst-no-plan {level=3 kind=context}
Think of five questions that no plan for sampling can answer, however many samples you take. For each say what is missing. One example: "Is there not a single bad kernel in the ship?" Try to find five different reasons, and not one reason five times.
:::
