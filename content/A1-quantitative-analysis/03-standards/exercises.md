---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. A pencil and a calculator are enough. All of them are sums and plans on paper, and nobody has to touch a substance. The numbers are invented unless a source stands beside them.

Molar masses in g/mol: potassium hydrogen phthalate 204.22; $\ce{Na2CO3}$ 105.99; $\ce{Na2CO3 * H2O}$ 124.00; $\ce{KIO3}$ 214.00; $\ce{KH(IO3)2}$ 389.91.

## First steps

::: exercise exr:std-phthalate-again {level=1 kind=computation}
A portion of 0.4086 g of potassium hydrogen phthalate needs 20.02 mL of a base. Compute the concentration, without the air and with a purity of 1. The bottle says "0.1000 mol/L". By how many percent is it wrong?
:::

::: exercise exr:std-soda-for-acid {level=1 kind=computation}
You want to standardise an acid with about 0.1 mol/L of protons against dry sodium carbonate, and the burette shall show about 25 mL.

1. How much sodium carbonate do you weigh? One carbonate takes two protons.
2. The balance has a doubt of 0.15 mg. How many percent is this?
3. Compare it with the phthalate in @fig:std-heavy.
:::

::: exercise exr:std-iodine-wishes {level=1 kind=context}
Iodine lies in a dish as dark, shining crystals. PubChem says that it "readily sublimes at room temperature, forming violet corrosive vapor" [@pubchem2026]. Which of the six wishes does it fail? Which other two things on this page would suffer from the vapour, if somebody weighed iodine in an open dish on a good balance?
:::

## Two ideas at once

::: exercise exr:std-drop-and-tenth {level=2 kind=computation}
One drop from a burette has 0.05 mL, and one step of a balance is 0.1 mg.

1. How many percent is one drop too many, if the titration takes 25 mL? If it takes 5 mL?
2. How many percent is one step of the balance for 511 mg of phthalate? For 100 mg?
3. To save salt and base, a laboratory makes everything five times smaller. What happens to each of the four lines of the table in @sec:std-budget? Which one becomes the largest?
:::

::: exercise exr:std-find-the-lie {level=2 kind=data}
@fig:std-lie is a page from a notebook about an acid. The person has standardised it with sodium carbonate. The maker of the acid gives 0.1000 mol/L, and people have always trusted this maker.

1. Follow the calculation of the page. Is the arithmetic right?
2. By which factor do the page and the maker disagree?
3. Find the one line that explains it, and give the right concentration.
:::

::: figure fig:std-lie {fig=a1-03-problem-lie-three width=1}
For @exr:std-find-the-lie. A page from a notebook. The results are invented.
:::

::: exercise exr:std-old-iodine {level=2 kind=data}
A solution of iodine is standardised once a week. In five weeks it falls, as @fig:std-old-iodine shows.

| Week | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Concentration, mmol/L | 50.12 | 49.96 | 49.83 | 49.62 | 49.49 | 49.30 |

1. Draw a straight line by eye, or compute it. How much does the solution lose in a week, in percent?
2. The laboratory uses the number of week 0 for all its results. After how many weeks is it wrong by 1 percent?
3. Write the rule for the label: until when may the solution be used with the first number, and what is to be done then?
4. Name one way in which iodine can leave the bottle.
:::

::: figure fig:std-old-iodine {fig=a1-03-problem-old-iodine width=1}
For @exr:std-old-iodine. A solution of iodine that was standardised once a week. The numbers are invented.
:::

::: exercise exr:std-five-links {level=2 kind=context views=true}
A student measures the acid in a vinegar. The chain has five links: vinegar, base, phthalate, certificate, units. The base was standardised by a friend, who says: "about 0.1".

1. Draw the chain as in @fig:std-breaks and mark the weak link.
2. What does the student *see* at the end point? Does the flask look different when the base is wrong?
3. What do the *particles* do at the end point, and why is this not touched by the mistake?
4. Which *symbol* in $n = cV$ carries the mistake?
:::

::: exercise exr:std-good-enough {level=2 kind=context}
A base has $0.1003 \pm 0.0008$ mol/L. Say for each of these three jobs if it is good enough, and why.

- Somebody checks if a vinegar has its 5 percent. The rule allows 0.25 percent of acid up or down, so 5.25 is still good.
- Somebody checks a tablet whose limit is 5 percent up or down.
- Somebody certifies a jar of phthalate for other laboratories.
:::

::: exercise exr:std-heavy-twin {level=2 kind=computation}
Two white salts can both carry iodate into a flask: $\ce{KIO3}$ and $\ce{KH(IO3)2}$. The second one has the larger molar mass. Harvey's list has the first one [@harveyac21].

1. You need 0.400 mmol of iodate. How much do you weigh of each?
2. The balance has a doubt of 0.15 mg. Which salt is better, and why is it not the one with the larger molar mass?
3. The second salt can do one more job, for which the first one is useless. Which one? How much of it do you weigh for 2.5 mmol?
:::

## An evening each

::: exercise exr:std-derive-carbon {level=3 kind=derivation}
A base has the amount $n_0$ of hydroxide. It takes up the amount $x$ of carbon dioxide, with $2x < n_0$. It is standardised with an indicator that turns at pH 8.3 (call it P) or with one that turns at pH 4 (call it M). Afterwards it is used to measure an acid, again with P or with M.

1. Show that the base counts as $n_0 - x$ with P and as $n_0$ with M.
2. The amount of the acid is calculated from the standardised concentration. Derive the relative error of the acid for the four pairs PP, PM, MP and MM. The first letter is the standardisation, the second one the analysis.
3. Put in $n_0 = 25$ mmol and $x = 0.5$ mmol.
4. What changes if the carbon dioxide gets in *between* the standardisation and the analysis?
:::

::: exercise exr:std-saucer-of-base {level=3 kind=estimation}
How long may a base stand open? Estimate it on paper. A flat dish 10 cm wide holds 100 mL of a base with 0.10 mol/L. In the air there are 425 ppm of carbon dioxide, and this is 0.0174 mol/m³. Directly over the liquid the air stands still in a thin layer. We guess that it is 3 mm thick. Carbon dioxide crosses it by diffusion, and its diffusion coefficient in air is 16 mm²/s [@wikipediadiffusivity2026]. The flow through each square metre is the coefficient times the concentration, divided by the thickness.

1. How many millimoles come through in one hour, if the base takes up everything that arrives?
2. After how many minutes has the base lost 1 percent for an indicator at pH 8.3?
3. Your number is the fastest case. Name two reasons why a real dish may be slower and one why it may be faster.
4. Compare with the bottle in @fig:std-age. Where does the large factor come from?
:::

::: exercise exr:std-warm-flask {level=3 kind=computation}
In a hot room somebody makes a standard solution of sodium chloride. The volumetric flask of 250 mL is filled to the ring at 27 °C. The flask is made for 20 °C. The density of water is 0.9965 g/mL at 27 °C and 0.9982 g/mL at 20 °C [@nistfluid2026]. The volume of the glass grows by 0.001 percent for each degree. Treat the solution like water.

1. Which volume does the solution have when it has cooled to 20 °C?
2. By how many percent is its concentration too high at 20 °C?
3. Compare it with the maker's allowance for such a flask, which is 0.12 mL [@grima2003].
4. Which of the two numbers would you correct, and which one would you put into the budget?
5. What if the solution is used at 27 °C as well?
:::

::: exercise exr:std-last-figure {level=3 kind=data}
A laboratory buys SRM 84L and would like to use all of its quality. Its paper is in @sec:std-papers-question.

1. The weighing shall add no more uncertainty than the salt itself. Which standard uncertainty may the mass of a portion of 0.300 g have? To which digit must the balance show, and be right?
2. The laboratory has a balance with a doubt of 0.15 mg. How much salt must it take?
3. Beside this weighing, how large is the correction for the air, in milligrams for 0.300 g? What happens to somebody who forgets it?
4. Is it reasonable to do this for a titration with a burette? Use the table of @sec:std-budget.
:::

::: exercise exr:std-by-mass {level=3 kind=context views=true}
A standard solution can be made by volume, with a flask, or by mass, on a balance.

1. *What you see.* Describe both ways at the moment when the last water goes in. How do you know that it is enough?
2. *What the particles do.* The room warms up by 10 degrees afterwards. What happens to the number of particles in the bottle, and to the number in each millilitre? Draw it.
3. *What the symbols say.* Write both concentrations as a fraction. Which quantity in the two fractions depends on the temperature?
4. A chemist has a solution by mass, 0.10036 mol/kg, and needs it per litre. Which number is missing? Compute the result with a density of 1.0021 g/mL.
:::

::: exercise exr:std-no-certificate {level=3 kind=context}
A new medicine is found. No institute has a certified jar of it, and still somebody has to say how much of it is in a tablet. The laboratory has 10 g of the pure substance, as pure as it could make it.

Write a plan of half a page. How can the laboratory find the purity of its own jar, without another jar to compare with? Use at least two ways that lean on different things. Say what each way cannot see, and what the label of the jar should say at the end.
:::
